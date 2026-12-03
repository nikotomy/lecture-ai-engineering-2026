# lambda/index.py
import json
import os
import urllib.error
import urllib.request
import boto3
import re  # 正規表現モジュールをインポート


# Lambda コンテキストからリージョンを抽出する関数
def extract_region_from_arn(arn):
    # ARN 形式: arn:aws:lambda:region:account-id:function:function-name
    match = re.search('arn:aws:lambda:([^:]+):', arn)
    if match:
        return match.group(1)
    return "us-east-1"  # デフォルト値

# モデルID
MODEL_ID = os.environ.get("MODEL_ID", "gemini-3.5-flash-lite")

# Gemini APIのAPIキーを保存したSecrets ManagerのシークレットのARN
GEMINI_SECRET_ARN = os.environ.get("GEMINI_SECRET_ARN", "")
GEMINI_ENDPOINT = "https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent"
GEMINI_TIMEOUT_SECONDS = 25

# グローバル変数（Lambda が動いている間は使い回す）
gemini_api_key = None

def get_gemini_api_key():
    # APIキーはSecrets Managerから1回だけ読み出し、グローバル変数に入れておく
    global gemini_api_key
    if gemini_api_key is None:
        region = extract_region_from_arn(GEMINI_SECRET_ARN)
        secrets_client = boto3.client("secretsmanager", region_name=region)
        gemini_api_key = secrets_client.get_secret_value(SecretId=GEMINI_SECRET_ARN)["SecretString"]
    return gemini_api_key

def invoke_gemini(payload):
    # Gemini APIのgenerateContentを呼び出し、レスポンスのJSON（dict）を返す
    request = urllib.request.Request(
        GEMINI_ENDPOINT.format(model=MODEL_ID),
        data=json.dumps(payload).encode("utf-8"),
        headers={
            "Content-Type": "application/json",
            "x-goog-api-key": get_gemini_api_key(),
        },
        method="POST",
    )
    try:
        with urllib.request.urlopen(request, timeout=GEMINI_TIMEOUT_SECONDS) as response:
            return json.loads(response.read())
    except urllib.error.HTTPError as error:
        # 400・401・403・429 などの原因は、レスポンスの本文に書かれている（キーは含まれない）
        print("Gemini API error:", error.code, error.read().decode("utf-8", errors="replace"))
        raise

# 1 回のリクエストで受け付ける量の上限（API の利用量が増えすぎないようにする）
MAX_MESSAGE_CHARS = 4000     # 1 つのメッセージの文字数
MAX_HISTORY_MESSAGES = 20    # モデルに送る会話の履歴の数（古いものから捨てる）

# 画面に返す HTTP ヘッダー（CORS）
RESPONSE_HEADERS = {
    "Content-Type": "application/json",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type,X-Amz-Date,Authorization,X-Api-Key,X-Amz-Security-Token",
    "Access-Control-Allow-Methods": "OPTIONS,POST"
}


# リクエストの内容に誤りがあるときに使う例外（400 を返す）
class BadRequest(Exception):
    pass


def make_response(status_code, body):
    return {
        "statusCode": status_code,
        "headers": RESPONSE_HEADERS,
        "body": json.dumps(body)
    }


# リクエストボディを確かめ、メッセージと会話履歴を取り出す
def parse_request(event):
    try:
        body = json.loads(event.get('body') or '')
    except json.JSONDecodeError:
        raise BadRequest("request body must be JSON")
    if not isinstance(body, dict):
        raise BadRequest("request body must be a JSON object")

    message = body.get('message')
    if not isinstance(message, str) or not message.strip():
        raise BadRequest("message must be a non-empty string")
    if len(message) > MAX_MESSAGE_CHARS:
        raise BadRequest(f"message must be at most {MAX_MESSAGE_CHARS} characters")

    conversation_history = body.get('conversationHistory', [])
    if not isinstance(conversation_history, list):
        raise BadRequest("conversationHistory must be a list")
    for msg in conversation_history:
        if (not isinstance(msg, dict)
                or msg.get("role") not in ("user", "assistant")
                or not isinstance(msg.get("content"), str)
                or len(msg["content"]) > MAX_MESSAGE_CHARS):
            raise BadRequest("conversationHistory has an invalid message")

    # 新しいほうから MAX_HISTORY_MESSAGES 件だけ使う。
    # 会話はユーザーの発言から始める必要があるので、先頭の assistant は捨てる
    history = conversation_history[-MAX_HISTORY_MESSAGES:]
    while history and history[0]["role"] != "user":
        history = history[1:]

    return message, history


def lambda_handler(event, context):
    try:
        # event には、ログインのトークン（Authorization ヘッダー）やメールアドレスが
        # 含まれるため、ログにはそのまま書かない

        # リクエストボディの解析
        message, conversation_history = parse_request(event)

        print("Processing message:", message)
        print("Using model:", MODEL_ID)

        # 会話履歴を使用
        messages = conversation_history.copy()

        # ユーザーメッセージを追加
        messages.append({
            "role": "user",
            "content": message
        })

        # Gemini用のリクエストペイロードを構築（会話履歴を含める）
        # 役割はuser・model。画面とやりとりする履歴のassistantは、ここだけmodelに変える
        gemini_contents = []
        for msg in messages:
            gemini_contents.append({
                "role": "model" if msg["role"] == "assistant" else "user",
                "parts": [{"text": msg["content"]}]
            })

        request_payload = {
            "contents": gemini_contents,
            "generationConfig": {
                "maxOutputTokens": 512,
                "temperature": 0.7,
                "topP": 0.9
            }
        }

        # ensure_ascii=False：日本語を \uXXXX ではなく、読める文字のままログに書く
        print("Calling Gemini generateContent API with payload:", json.dumps(request_payload, ensure_ascii=False))

        response_body = invoke_gemini(request_payload)
        print("Gemini response:", json.dumps(response_body, default=str, ensure_ascii=False))

        # 応答の検証（安全性フィルターなどで候補が空になることがある）
        candidates = response_body.get('candidates')
        if not candidates or not candidates[0].get('content', {}).get('parts'):
            raise Exception("No response content from the model")

        # アシスタントの応答を取得
        assistant_response = candidates[0]['content']['parts'][0]['text']

        # アシスタントの応答を会話履歴に追加
        messages.append({
            "role": "assistant",
            "content": assistant_response
        })

        # 成功レスポンスの返却
        return make_response(200, {
            "success": True,
            "response": assistant_response,
            "conversationHistory": messages
        })

    except BadRequest as error:
        print("Bad request:", str(error))
        return make_response(400, {
            "success": False,
            "error": str(error)
        })

    except Exception as error:
        # 詳しい内容はログにだけ書く（ロールの ARN などを画面に返さない）
        print("Error:", str(error))
        return make_response(500, {
            "success": False,
            "error": "Internal server error"
        })
