# gcp-run: 収録しなかった主なガイド群（収録範囲の外）

SKILL.md から分けた節。原文のまま置いている。

## 収録しなかった主なガイド群

公式ドキュメントのガイドは主要ページに絞って収録した。次は未収録。必要なときは URL を確認する（いずれも https://docs.cloud.google.com/ 配下）。

- 他言語・フレームワークのクイックスタート（Go / Java / .NET / PHP / Ruby / FastAPI / Next.js ほか）— `run/docs/quickstarts`
- 継続的デプロイ — `run/docs/quickstarts/deploy-continuously`
- ボリュームマウント（Cloud Storage / NFS / in-memory）— `run/docs/configuring/services/cloud-storage-volume-mounts`
- ベースイメージ・自動更新・ビルド設定 — `run/docs/configuring/services/runtime-base-images`
- HTTP/2・セッションアフィニティ・Webhook — `run/docs/configuring/http2`、`run/docs/configuring/session-affinity`
- jobs / worker pools の GPU・Worker pool の外部メトリクスによる自動スケーリング（CREMA。旧 Kafka autoscaler のページはここへ転送） — `run/docs/configuring/jobs/gpu`、`run/docs/configuring/workerpools/crema-autoscaling`
- 高度なセキュリティ（IAP・CMEK・VPC Service Controls・Binary Authorization・Cloud Armor・custom audiences）— `run/docs/securing/identity-aware-proxy-cloud-run`、`run/docs/securing/using-cmek`、`run/docs/securing/using-vpc-service-controls`
- Direct VPC への移行・Shared VPC host / service project・Cloud Service Mesh — `run/docs/configuring/migrate-direct-vpc`、`run/docs/configuring/shared-vpc-host-project`
- マルチリージョン・CDN — `run/docs/multiple-regions`、`run/docs/set-up-cdn`
- ジョブの言語別クイックスタート・リトライとチェックポイント — `run/docs/jobs-retries`
- Cloud Run functions の retries・best practices・依存関係・ビルド — `run/docs/tips/function-retries`、`run/docs/tips/functions-best-practices`、`run/docs/runtimes/nodejs-dependencies`
- AI エージェント・MCP サーバー・A2A のホスティング — `run/docs/ai-agents`、`run/docs/host-mcp-servers`、`run/docs/deploy-a2a-agents`
- 他プラットフォームからの移行（AWS Lambda / Heroku / Cloud Foundry / Kubernetes）— `run/docs/migrate/from-aws-lambda`、`run/docs/migrate/from-kubernetes`
- 開発のヒント・既知の問題・チュートリアル・コードサンプル・リリースノート — `run/docs/tips/general`、`run/docs/known-issues`、`run/docs/tutorials/codelabs`、`run/docs/samples`、`run/docs/release-notes`
- Cloud Functions 1st gen のチュートリアル・セキュリティ / IAM・Terraform・リリースノート — `functions/1stgendocs/tutorials/http-1st-gen`、`functions/docs/securing/managing-access-iam`、`functions/docs/release-notes`
- App Engine のレガシーランタイムとバンドルサービス（約 1,800 ページ）・第 2 世代バンドルサービス・言語別設定・トラフィック分割・移行センター・非推奨 — `appengine/docs/legacy/standard/python/an-overview-of-app-engine`、`appengine/docs/standard/python3/services/access`、`appengine/docs/standard/splitting-traffic`、`appengine/migration-center`、`appengine/docs/standard/deprecations`
- App Engine flexible のクォータ（standard 版とほぼ同文で、Compute Engine のクォータを消費する旨のみ異なる）— `appengine/docs/flexible/quotas`
- Cloud Scheduler の Console / Terraform 版クイックスタート・チュートリアル・VPC Service Controls・ログ — `scheduler/docs/schedule-run-cron-job`、`scheduler/docs/tut-gcf-pub-sub`、`scheduler/docs/secure-with-vpcsc`、`scheduler/docs/viewing-logs`
- Cloud Tasks の App Engine タスク・`queue.yaml`・Task Queues からの移行・認証詳細・CMEK・Pub/Sub / Cloud Scheduler との比較 — `tasks/docs/creating-appengine-tasks`、`tasks/docs/queue-yaml`、`tasks/docs/authentication`、`tasks/docs/comp-pub-sub`、`tasks/docs/comp-tasks-sched`、`tasks/docs/common-pitfalls`
- Cloud Workstations のローカル IDE・SSH 接続・プリセット IDE・マシンタイプ・GPU・セキュリティのベストプラクティス・CMEK・Shared VPC・Terraform — `workstations/docs/ssh-support`、`workstations/docs/preconfigured-ides`、`workstations/docs/available-machine-types`、`workstations/docs/available-gpus`、`workstations/docs/set-up-security-best-practices`、`workstations/docs/encrypt-workstation-resources-using-cmek`、`workstations/docs/terraform-support-for-cloud-workstations`
- Serverless Integrations（`runapps.`）・App Development Experience（`appdevelopmentexperience.`）・App Engine flexible（`appengineflex.`）はガイドが無く、IAM ロールのみ。`references/iam/` の `runapps.md` / `appdevelopmentexperience.md` / `appengineflex.md` を引く
