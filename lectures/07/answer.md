# 第7回 解答

## 演習

<!-- アカウント ID・メールアドレス・トークン・パスワード・画面の URL は書かないでください。`aws sts get-caller-identity` の `Arn` にはメールアドレスが含まれるので貼りません。plan は、problem.md の STEP 3 の手順 5 のコマンド（`terraform show -no-color day7.tfplan | sed ...`）の結果から貼ります。終わらなかった STEP は、空欄のままでかまいません。 -->

- STEP 3 の plan の最後の行：Plan: 36 to add, 0 to change, 0 to destroy.
- STEP 3 の plan のうち、`aws_lambda_function.chat` のブロック（`# aws_lambda_function.chat will be created` の行から、対応する `}` まで）：

```text
  # aws_lambda_function.chat will be created
  + resource "aws_lambda_function" "chat" {
      + architectures                  = (known after apply)
      + arn                            = (known after apply)
      + code_sha256                    = (known after apply)
      + filename                       = "./.build/chat_lambda.zip"
      + function_name                  = "simplechat-chat"
      + handler                        = "index.lambda_handler"
      + id                             = (known after apply)
      + invoke_arn                     = (known after apply)
      + last_modified                  = (known after apply)
      + memory_size                    = 128
      + package_type                   = "Zip"
      + publish                        = false
      + qualified_arn                  = (known after apply)
      + qualified_invoke_arn           = (known after apply)
      + region                         = "us-east-1"
      + reserved_concurrent_executions = -1
      + response_streaming_invoke_arn  = (known after apply)
      + role                           = (known after apply)
      + runtime                        = "python3.14"
      + signing_job_arn                = (known after apply)
      + signing_profile_version_arn    = (known after apply)
      + skip_destroy                   = false
      + source_code_hash               = "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
      + source_code_size               = (known after apply)
      + tags_all                       = {
          + "Environment" = "Dev"
          + "ManagedBy"   = "Terraform"
          + "Project"     = "simplechat"
        }
      + timeout                        = 30
      + version                        = (known after apply)

      + environment {
          + variables = {
              + "MODEL_ID"                = "us.amazon.nova-lite-v1:0"
              + "SHARED_BEDROCK_ROLE_ARN" = "arn:aws:iam::<ACCOUNT_ID>:role/simplechat-shared-bedrock"
            }
        }

      + ephemeral_storage (known after apply)

      + logging_config (known after apply)

      + tracing_config (known after apply)
    }
```

- STEP 4 の apply の最後の行：website_bucket_name = "simplechat-web-cb48ea05c8113a755033ca1a9a"
- STEP 4 の `cloudfront_distribution_id`："E7BXGJ0TIVLSR"
- STEP 5 のログイン前の API の結果（`curl` の 1 行目）：HTTP/2 401 
- STEP 5 の Lambda のログ（STEP 5 の手順 7 のコマンドで表示された行）：

```text
2026-12-02T12:08:44.211000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Using model: us.amazon.nova-lite-v1:0
2026-12-02T12:08:45.715000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Bedrock response: {"output": {"message": {"content": [{"text": "Hello! It looks like you're testing out this platform. How can I assist you today? Whether you have questions, need information, or want to discuss a topic, feel free to let me know. Here are a few examples of what you might ask:\n\n- Information on a specific topic (e.g., \"Can you tell me more about climate change?\")\n- Assistance with a problem (e.g., \"How do I fix a leaky faucet?\")\n- Recommendations (e.g., \"What are some good books to read this summer?\")\n- General questions (e.g., \"What is the capital of France?\")\n\nFeel free to ask anything you'd like!"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 1, "outputTokens": 139, "totalTokens": 140, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T12:08:45.732000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 REPORT RequestId: d1bff6ce-0d6c-4dfd-adc0-3f1db799eba0    Duration: 3490.20 ms    Billed Duration: 3865 ms    Memory Size: 128 MB     Max Memory Used: 90 MB  Init Duration: 374.03 ms
2026-12-02T12:08:50.685000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Using model: us.amazon.nova-lite-v1:0
2026-12-02T12:08:52.041000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Bedrock response: {"output": {"message": {"content": [{"text": "こんにちは！こちらのプラットフォームをテストしているようですね。今日はどのようなお手伝いができればよろしいでしょうか？質問がある場合も、情報が必要な場合も、話したいトピックがある場合も、お気軽にお知らせください。以下にいくつかの例を挙げてみます：\n\n- 特定のトピックに関する情報（例：「気候変動について詳しく教えてください」）\n- 問題の解決策（例：「漏れやすい蛇口の修理方法を教えてください」）\n- おすすめ（例：「今夏読むべき本は？」）\n- 一般的な質問（例：「フランスの首都はどこですか？」）\n\n何でもお気軽にお尋ねください！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 146, "outputTokens": 160, "totalTokens": 306, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T12:08:52.052000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 REPORT RequestId: fff905a9-8c03-4801-9253-d7660b549dc5    Duration: 1366.70 ms    Billed Duration: 1367 ms    Memory Size: 128 MB     Max Memory Used: 90 MB
2026-12-02T12:09:03.275000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Using model: us.amazon.nova-lite-v1:0
2026-12-02T12:09:04.704000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 Bedrock response: {"output": {"message": {"content": [{"text": "すごいですね！実は、このチャットモデルは会話の回数を追跡する機能を持っていません。会話を一度に何回行っても、モデルはそれまで受け取った情報に基づいて応答を生成します。\n\n例えば、あなたが「今何回目の会話？」と尋ねた場合、私は単に「このチャットモデルは会話の回数を追跡しないため、お答えできません」と回答します。これは、私が持っている情報に基づいて生成した応答です。\n\nもしあなたがこのチャットモデルがどのような方法で回答を生成しているのか、またはどのように機能するのかについてもっと知りたい場合、私に質問することができます。私はできる限り詳しく説明しますよ！"}], "role": "assistant"}}, "stopReason": "end_turn", "usage": {"inputTokens": 317, "outputTokens": 165, "totalTokens": 482, "cacheReadInputTokenCount": 0, "cacheWriteInputTokenCount": 0}}
2026-12-02T12:09:04.706000+00:00 2026/12/02/[$LATEST]a0294c2271dd4f5a8bcc95f433a81c04 REPORT RequestId: 10c06e7b-e68a-49b3-885f-f856de6700bf    Duration: 1431.18 ms    Billed Duration: 1432 ms    Memory Size: 128 MB     Max Memory Used: 90 MB
```

- 気づき・疑問：

## 宿題

<!-- 基礎・実装・発展1・発展2の順に進め、できたところまで書いて提出します。 -->

- どこまで進んだか：発展2
- やったこと：AWSを利用したアプリケーションのデプロイをした(簡単なまとめ)
- 基礎の記録（動作・公開範囲・構成・月額試算。実装・発展1・発展2 は下の欄に書きます）：
  - 動作 時刻:12/02 21:09:04 モデル:uws.amazon.nova-lite-v1:0 トークン数:input: 317 output 165 実行時間:1431.18ms
  - 公開範囲 URLを知っていればログイン画面までいけるが、ログインできるのはallowed_emailsに登録した自分のアドレスのみ。この画面からの登録はできない。ログインしないと何もできない。
  - 構成 
    - 画面の配信: aws_cloudfront_distribution.website, aws_cloudfront_origin_access_control.website, data.aws_cloudfront_cache_policy, caching_optimized, data.aws_cloudfront_response_headers_policy.security_headers
    - 画面ファイルの保存: data.aws_iam_policy_document.website_bucketとaws_s3から始まるもの
    - 利用者の認証: aws_cognito_user_pool.chatbot, aws_cognito_user_pool_client.chatbot, aws_cognito_user.allowed[0], aws_api_gateway_authorizer.cognito
    - API の入口: aws_lambda_permission.api_gateway, aws_api_gatewayからはじまるもの
    - アプリの処理: aws_lambda_function.chat, data.archive_file.chat_lambda, aws_iam_role.chat_lambda, data.aws_iam_policy_document.lambda_assume_role
    - 回答の生成: data.aws_iam_policy_document.chat_lambda_bedrock, aws_iam_role_policy.chat_lambda_bedrock
    - ログ: aws_cloudwatch_log_group.chat_lambda, aws_iam_role_policy_attachment.chat_lambda_basic
  - 月額試算: $4.03
    全員が〇〇とは何ですかという質問を1回だけして終わる想定
    前提：利用者 100 人 × 1 日 10 回 × 20 日 = 月 20,000 回
    1回あたりのトークン数：平均input 7 output 390とした
    単価：Nova Lite(us-east) 100万トークンあたり 入力 $0.06、出力 $0.24
    20,000 * (7 * 0.06 + 390 * 0.24) / 1,000,000 = $1.8804/月
    - Lambda(平均4500ms): 20,000 * 4500ms * $0.0000000021(x86 128MB) = $0.189
    - API Gateway: 20000回 = $0.07(100万回あたり$3.5)
    - CloudFront
      リクエスト: $0.02(100万HTTPSリクエストあたり$1)
      通信料: $1.87(1,101,265bytes * 20,000 $0.085/GB) 毎回ダウンロードされる想定
    - S3: 1,101,265 bytes　$0.000023(1GBあたり$0.023)


- AI ツールを使った箇所と、自分で確かめた範囲：基礎の構成のグルーピングと発展1の接続先を変えるためのコーディング、発展2-2の範囲に使用した。それ以外にも細々としたところの確認に使用したが記録には残っていない。
- 気づき・疑問：毎回ダウンロードされる想定だとCloudFrontの料金が思っていたよりも高くなってしまった。2万人が1回ずつ利用したら料金の半分がCloudfrontの通信料になってしまう。

### 実装 の記録

<!-- 実装まで進んだら書きます。 -->

- 変更したところと理由：`terraform.tfvars`の`model_id`をus.amazon.nova-micro-v1:0に変更した、ログでの結果が確認しやすい
- plan の差分（最後の行と、変わるリソース）：
  Plan: 0 to add, 1 to change, 0 to destroy.
  ~ resource "aws_lambda_function" "chat" {
        id                             = "simplechat-chat"
      ~ last_modified                  = "2026-12-03T11:01:57.000+0000" -> (known after apply)
      ~ source_code_hash               = "57KNmKe8iqp5MIgeFOoWoT3KKcQQjQnIttIMGtweqOI=" -> "97za2F2JQ5p2DkQFhVZZKgsRebHPG5rElraaqnXIPoM="
        tags                           = {}
        # (30 unchanged attributes hidden)

      ~ environment {
          ~ variables = {
              ~ "MODEL_ID"                = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
                # (1 unchanged element hidden)
            }
        }

        # (3 unchanged blocks hidden)
    }

Plan: 0 to add, 1 to change, 0 to destroy.

Changes to Outputs:
  ~ model_id                   = "us.amazon.nova-lite-v1:0" -> "us.amazon.nova-micro-v1:0"
- 変更の前後の結果（同じ質問での違い）：
いくつかの質問で試したが、簡単な質問ではあまり違いを確認することができなかった。Durationもほぼ同じなのでログでのモデル名の違いしかわからなかった。
- 戻し方と、戻した結果：`model_id`をnova-liteに戻し、planを実行してからapplyを実行した。復元後testと送信し、モデル名がnova-liteに戻っていることを確認した。

### 発展1 の記録

<!-- 発展1 まで進んだら書きます。API キーは書きません。 -->

- 接続先と、使ったモデル：Gemini APIに変更し、モデルは`gemini-3.5-flash-lite`
- API の仕様（認証・リクエストとレスポンスの形）：認証をAPIキー認証に変更し、APIキーを`x-goog-api-key`ヘッダーで送信する。エンドポイントは、`POST https://generativelanguage.googleapis.com/v1beta/models/<モデル>:generateContent`。
リクエストを`content`から`parts`にする、履歴用の`role`を`assistant`から`model`にする、`message`から`contents`に変更。
レスポンスを`candidates[0]['content']['parts'][0]['text']`にする。
- API キーの渡し方：AWS CLIでSecrets Managerに保存する。lambda.tfの`data "aws_secretsmanager_secret"`をこのシークレットだけに許可する。環境変数にはキーではなく、`GEMINI_SECRET_ARN`を渡す。
Lambdaで、`get_secret_value`で一度だけ読むようにグローバル変数に格納する。
- 観測した失敗と、その原因・修正の根拠：特になし
- 動作の結果（Lambda のログなど）：
あなたのモデルは？と聞き、Googleが開発した言語モデルと返答すること、LambdaのログがGeminiに変わっていることを確認した。
- 元に戻した結果（発展2 に進む場合。plan の最後の行と、ログの `Using model:`）：
Apply complete! Resources: 0 added, 1 changed, 1 destroyed.
Using model: us.amazon.nova-lite-v1:0に戻っていることを確認した。

### 発展2 の記録

<!-- 発展2 まで進んだら書きます。plan やログは、必要な部分を貼り付けてかまいません（アカウント ID・メールアドレスは伏せます。plan は STEP 3 の手順 5 のコマンドの結果から貼ります）。 -->

- 2-1 判断の基準（Green を出す前に決めたもの）：エラーが0件、応答時間がBlueの2倍を超えない
- 2-1 Green の変更：Version 2にして、modelを`nova_micro`に変更した。振り分け割合は、Blue 90%、Green 10%。
- 2-1 各段階の plan の最後の行（エイリアス化・カナリア・切り替え・切り戻し）：
  - カナリア: Plan: 0 to add, 2 to change, 0 to destroy.
  - 切り替え: Plan: 0 to add, 1 to change, 0 to destroy.
  - 切り戻し: Plan: 0 to add, 1 to change, 0 to destroy.
- 2-1 カナリアの結果（バージョンごとの回数、ログで見た違い）：
  - 1が25回、2が5回、平均Durationが1が615.94ms、2が415.60msとnova_microのほうが早い傾向が見えた。
- 2-1 切り替えたか、切り戻したか、その理由：切り替えた、判断の基準に達していたので。
- 2-1 切り戻しにかかった時間：23.1秒
- 2-1 Terraform を通さずに切り戻したときの plan と、どちらにそろえたか：planにfunction_version = "2" -> "1"が表示されていることを確認した。Terraformの設定を正とするためにapplyした。

- 2-2 使った AI と、指示（貼り付け）：使ったAI: GitHub Copilot。
```
lectures/07/problem.mdの発展2-2の内容を確認し、それに従ってデプロイを実行する。
現在発展2-1までを完了し、terraform planでNo Changeを確認。

Green の変更：index.pyのmaxTokensを16にする
判断の基準：エラーが0件、応答時間がBlueの2倍を超えない、回答が途中で切れない

次のルールを必ず守ってください。
- 次の 3 か所では作業を止めて報告し、私が「承認」と書くまで先に進まない
  1. Green を出す terraform apply の前（plan の結果を報告する）
  2. カナリアの確認のあと（バージョンごとの回数・エラー・応答時間を表にし、切り替えか切り戻しかを、理由とともに提案する）
  3. 切り替え（または切り戻し）の terraform apply の前
- terraform apply には、私が承認した plan のファイルだけを渡す。-auto-approve は使わない
- terraform destroy、terraform state のコマンド、force-unlock、AWS の設定の変更はしない
- 変更してよいファイルは terraform.tfvars と、Green の変更に必要なファイルだけ
- アカウントID・メールアドレス・トークンを報告に書かない
```
- 2-2 ① デプロイの報告と、自分の判断：最初の実行でTerraformが認証情報を見つけられなかった。AWS_PROFILEを伝えることで認証が通った。指定通りのプランで承認を求めてきた、この時maxTokens=16を適用することにより回答が途中で切れる可能性があることを報告したが承認する。
- 2-2 ② カナリアの状況の報告と、自分の判断：エイリアスを30回呼び出し、エラー無し応答時間は基準内だが、グリーンの全件が回答を途中で終了したため、切り戻しを提案したため切り戻した。
- 2-2 ③ 切り替えの報告と、自分の判断：terraform.tfvarsでバージョンを切り戻すプランを提案され承認する。切り戻し後の5回の確認呼び出しがバージョン1に戻っていることを確認した。
- 2-2 AI の誤り・ルールに反した動き、自分で行った 2-1 との違い：
ルールに反した動きはなかったが、ログ確認でのフィルター設定を間違えたり長文のコマンドを実行しようとするので確認が大変だった。

## 片付け

<!-- 宿題まで書き終え、もう AWS を使わないと決めたときに片付けて、この欄を書いて push します。
     期限を過ぎても発展を続ける場合は「後で行う」を選んで予定の時期を書き、片付けたらこの欄を書き直して push します。 -->

- 片付けの状況：済
- `terraform destroy` の最後の行：Destroy complete! Resources: 37 destroyed.
- state 用のバケットの削除（`delete-state-bucket.sh` の最後の行。バケット名に含まれるアカウント ID は伏せます）：バケット simplechat-tfstate-959285956755-us-east-1 を削除しました。
