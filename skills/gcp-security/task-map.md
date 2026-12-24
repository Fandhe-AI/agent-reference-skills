# gcp-security: タスク → カテゴリ マッピング（手書きガイド）

SKILL.md から分けた。「タスク → カテゴリ マッピング」表のうち、手書きガイド（概念・手順）のカテゴリの行。gcloud・IAM・REST の行は SKILL.md にある。

| タスク | カテゴリ | 参照 README |
| --- | --- | --- |
| Cloud KMS の概念（リソース階層・鍵の状態・保護レベル SOFTWARE / HSM / EXTERNAL・エンベロープ暗号化・ローテーション・アルゴリズム・署名・MAC・割り当て） | kms-concepts | [references/kms-concepts/README.md](references/kms-concepts/README.md) |
| key ring の作成・対称鍵の暗号化と復号・鍵バージョンの破棄と復元・破棄の制御 | kms-key-operations | [references/kms-key-operations/README.md](references/kms-key-operations/README.md) |
| Cloud HSM（Single-tenant / Bare Metal）・鍵の構成証明・Cloud EKM の接続とアーキテクチャ・鍵のインポート | kms-hsm-ekm-import | [references/kms-hsm-ekm-import/README.md](references/kms-hsm-ekm-import/README.md) |
| CMEK の仕組みと推奨事項・CMEK 対応サービス・Autokey の有効化とリソース作成 | kms-cmek-autokey | [references/kms-cmek-autokey/README.md](references/kms-cmek-autokey/README.md) |
| Secret Manager のシークレット作成とアクセス・レプリケーション・ローテーション・regional secrets・ロケーション・バックアップと復元（Preview） | secret-manager | [references/secret-manager/README.md](references/secret-manager/README.md) |
| Parameter Manager のパラメータ作成・テンプレート（シークレット参照の構文） | parameter-manager | [references/parameter-manager/README.md](references/parameter-manager/README.md) |
| Certificate Manager の証明書・証明書マップ・DNS 認証・trust config（mTLS）・Public CA・2nd gen | certificate-manager | [references/certificate-manager/README.md](references/certificate-manager/README.md) |
| Certificate Authority Service の CA プール・ルート CA・発行ポリシー・証明書のリクエスト | certificate-authority-service | [references/certificate-authority-service/README.md](references/certificate-authority-service/README.md) |
| IAP の概要・Compute Engine / Cloud Run / GKE / App Engine での有効化・アクセス管理・カスタム OAuth・Google 管理の OAuth クライアント | iap-overview-setup | [references/iap-overview-setup/README.md](references/iap-overview-setup/README.md) |
| IAP の署名付きヘッダー（`x-goog-iap-jwt-assertion`）検証・プログラムによる認証・セッション | iap-app-authentication | [references/iap-app-authentication/README.md](references/iap-app-authentication/README.md) |
| IAP の TCP 転送・オンプレミスアプリ・外部 ID（Identity Platform 連携）・Workforce Identity Federation との併用 | iap-tcp-external-identities | [references/iap-tcp-external-identities/README.md](references/iap-tcp-external-identities/README.md) |
| Chrome Enterprise Premium（旧 BeyondCorp Enterprise）・証明書ベースのアクセス（CBA）・Endpoint Verification・デバイスのアクセスレベル | chrome-enterprise-premium | [references/chrome-enterprise-premium/README.md](references/chrome-enterprise-premium/README.md) |
| Access Context Manager のアクセスレベル（基本 / カスタム）・アクセスポリシー・スコープ付きポリシー・アクセスバインディング・Workforce Identity Federation の拡張セッション（最長 90 日） | access-context-manager | [references/access-context-manager/README.md](references/access-context-manager/README.md) |
| VPC Service Controls のサービス境界・上り / 下りルール・restricted VIP・対応 ID（service agent の principalSet 含む）・アクセスレベルの設計・割り当て | vpc-service-controls-concepts | [references/vpc-service-controls-concepts/README.md](references/vpc-service-controls-concepts/README.md) |
| サービス境界の作成と管理・ドライランモード・限定公開接続・エラーのトラブルシューティング・境界ブリッジ | vpc-service-controls-perimeters | [references/vpc-service-controls-perimeters/README.md](references/vpc-service-controls-perimeters/README.md) |
| Cloud Armor のセキュリティポリシー・ルール言語（CEL）・階層型ポリシー・ネットワークエッジポリシー・ベストプラクティス | cloud-armor-security-policies | [references/cloud-armor-security-policies/README.md](references/cloud-armor-security-policies/README.md) |
| Cloud Armor の WAF ルール・レート制限・Adaptive Protection・bot 管理・高度なネットワーク DDoS 対策・Armor Enterprise・脅威インテリジェンス | cloud-armor-waf-ddos-bots | [references/cloud-armor-waf-ddos-bots/README.md](references/cloud-armor-waf-ddos-bots/README.md) |
| Binary Authorization のポリシー YAML・構成証明（attestation）・継続的検証（CV）・legacy CV の廃止 | binary-authorization | [references/binary-authorization/README.md](references/binary-authorization/README.md) |
| Artifact Analysis のコンテナスキャン・On-Demand Scanning・SBOM・脆弱性の調査・note / occurrence・VEX | artifact-analysis | [references/artifact-analysis/README.md](references/artifact-analysis/README.md) |
| Assured Open Source Software・Software Supply Chain Security（攻撃ベクトル・ビルド / デプロイ / ソースの保護） | software-supply-chain | [references/software-supply-chain/README.md](references/software-supply-chain/README.md) |
| Identity Platform の認証の概念・メールログイン・ブロッキング関数・OIDC・マルチテナンシー・Admin SDK | identity-platform | [references/identity-platform/README.md](references/identity-platform/README.md) |
| Web Risk の Lookup / Update / Evaluate / Submission API・URL ハッシュ・ローカル DB・ブランドフィッシング対策 | web-risk | [references/web-risk/README.md](references/web-risk/README.md) |
