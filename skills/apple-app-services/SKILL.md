---
name: apple-app-services
description: >
  Apple アプリサービス。StoreKit 2/CloudKit/WidgetKit/ActivityKit/User Notifications/
  Core Location/MapKit/HealthKit/Sign in with Apple/Declared Age Range/PermissionKit (年齢確認,Significant Change)。
  AgeRangeService,AskCenter,Product,Transaction,RequestReviewAction,CKRecord,CKUserIdentity,
  Widget,TimelineProvider,UNUserNotificationCenter,CLLocationManager,CLServiceSession,Map,
  MKGeocodingRequest,HKHealthStore,ASAuthorizationController,AuthorizationController。
user-invocable: false
---

## ディレクトリ構成

```text
skills/apple-app-services/
  SKILL.md
  references/
    storekit/
      README.md
      appstore.md
      apptransaction.md
      displaymessageaction.md
      message.md
      multiseat-subscriptions.md
      paymentmethodbinding.md
      redeemoption.md
      storedownloaderextension.md
      product-promotioninfo.md
      product-purchaseerror.md
      product-purchaseoption.md
      product-purchaseresult.md
      product-subscriptioninfo.md
      product-subscriptioninfo-renewalstate.md
      product-subscriptioninfo-status.md
      product-subscriptionrelationship.md
      product.md
      requestreviewaction.md
      storeview.md
      subscriptionstoreview.md
      transaction.md
      transaction-currententitlements.md
      transaction-updates.md
      verificationresult.md
    declared-age-range/
      README.md
      agerangeservice.md
      agerange.md
      regulatory-features.md
      swiftui-actions.md
      setup-and-testing.md
      significant-change-flow.md
    permissionkit/
      README.md
      askcenter.md
      significant-change.md
      permissionquestion.md
      communication.md
      permissionbutton.md
    cloudkit/
      README.md
      ckcontainer.md
      ckoperationgroup.md
      ckfetchwebauthtokenoperation.md
      cksharerequestaccessoperation.md
      ckdatabase.md
      ckrecord.md
      ckrecord-id.md
      ckrecord-reference.md
      ckquery.md
      ckqueryoperation.md
      ckfetchrecordsoperation.md
      ckmodifyrecordsoperation.md
      cksubscription.md
      ckquerysubscription.md
      ckasset.md
      ckshare.md
      ckuseridentity.md
      ckerror.md
      ckrecordzone.md
      cksyncengine.md
    widgetkit/
      README.md
      widget.md
      widgetconfiguration.md
      staticconfiguration.md
      appintentconfiguration.md
      timelineprovider.md
      appintenttimelineprovider.md
      timelineentry.md
      timeline.md
      timelinereloadpolicy.md
      timelineprovidercontext.md
      widgetcenter.md
      widgetbundle.md
      widgetfamily.md
      widgetpreviewcontext.md
      controlwidget.md
      staticcontrolconfiguration.md
      activityconfiguration.md
      activitykit-activity.md
    notifications/
      README.md
      UNCalendarNotificationTrigger.md
      UNLocationNotificationTrigger.md
      UNMutableNotificationContent.md
      UNNotification.md
      UNNotificationAction.md
      UNNotificationActionIcon.md
      UNNotificationAttributedMessageContext.md
      UNNotificationSoundName.md
      UNNotificationAttachment.md
      UNNotificationCategory.md
      UNNotificationContent.md
      UNNotificationContentProviding.md
      UNNotificationRequest.md
      UNNotificationResponse.md
      UNNotificationServiceExtension.md
      UNNotificationSettings.md
      UNNotificationSound.md
      UNNotificationTrigger.md
      UNPushNotificationTrigger.md
      UNTextInputNotificationAction.md
      UNTextInputNotificationResponse.md
      UNTimeIntervalNotificationTrigger.md
      UNUserNotificationCenter.md
      UNUserNotificationCenterDelegate.md
      requestAuthorization.md
    location-maps/
      README.md
      Annotation.md
      CLAccuracyAuthorization.md
      CLAuthorizationStatus.md
      CLBackgroundActivitySession.md
      CLGeocoder.md
      CLLocation.md
      CLLocationCoordinate2D.md
      CLLocationManager.md
      CLLocationManagerDelegate.md
      CLLocationUpdate.md
      CLMonitor.md
      CLPlacemark.md
      CLRegion.md
      CLServiceSession.md
      LookAroundPreview.md
      Map.md
      MapCameraPosition.md
      MapCircle.md
      MapPolyline.md
      MapStyle.md
      Marker.md
      MKCoordinateRegion.md
      MKGeocodingRequest.md
      MKMapItem.md
      MKReverseGeocodingRequest.md
    health-auth/
      README.md
      asauthorizationappleidcredential.md
      asauthorizationappleidprovider.md
      asauthorizationappleidrequest.md
      asauthorizationcontroller.md
      asauthorizationcontrollerdelegate.md
      aswebauthenticationsession.md
      authorizationcontroller.md
      hkauthorizationstatus.md
      hkhealthstore.md
      hkobjecttype.md
      hkobserverquery.md
      hkquantitysample.md
      hkquantitytype.md
      hkquery.md
      hksamplequery.md
      hksampletype.md
      hkstatisticscollectionquery.md
      hkstatisticsquery.md
      hkstateofmind.md
      hkunit.md
      signinwithapplebutton.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| In-App Purchase の実装・購入フローを知りたい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| サブスクリプションの状態・更新情報を確認したい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| StoreKit UI（StoreView / SubscriptionStoreView）を使いたい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| 席単位のサブスクリプション購入（multiseat）・招待・データ共有同意を扱いたい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| Transaction の検証・権利確認を行いたい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| プロモーション表示・購入エラーハンドリング・関連サブスクリプション判定を行いたい | storekit | [references/storekit/README.md](references/storekit/README.md) |
| App Store の評価・レビューを依頼したい（SwiftUI requestReview / RequestReviewAction） | storekit | [references/storekit/README.md](references/storekit/README.md) |
| App Store メッセージの表示タイミングを制御したい（DisplayMessageAction / Message） | storekit | [references/storekit/README.md](references/storekit/README.md) |
| 外部サーバー起点の支払い方法バインド・オファーコード引き換えオプション・Apple-hosted asset pack の自動ダウンロード拡張を扱いたい（PaymentMethodBinding / RedeemOption / StoreDownloaderExtension） | storekit | [references/storekit/README.md](references/storekit/README.md) |
| ユーザーの年齢レンジ（age range）の申告を依頼したい（AgeRangeService / requestAgeRange） | declared-age-range | [references/declared-age-range/README.md](references/declared-age-range/README.md) |
| 年齢確認の規制対象かを判定し、成人向けの更新確認を表示したい（requiredRegulatoryFeatures / showSignificantUpdateAcknowledgment） | declared-age-range | [references/declared-age-range/README.md](references/declared-age-range/README.md) |
| 年齢確認の entitlement・サンドボックステスト・同意取り消し（RESCIND_CONSENT）を確認したい | declared-age-range | [references/declared-age-range/README.md](references/declared-age-range/README.md) |
| 重要なアプリ更新への保護者の同意を求めたい（Significant Change API / SignificantAppUpdateTopic） | permissionkit | [references/permissionkit/README.md](references/permissionkit/README.md) |
| 子どものコミュニケーション許可を保護者に求めたい（AskCenter / PermissionButton / CommunicationLimits） | permissionkit | [references/permissionkit/README.md](references/permissionkit/README.md) |
| CloudKit でレコードを読み書き・クエリしたい | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| iCloud データをデバイス間で同期したい | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| CloudKit のプッシュ通知サブスクリプションを設定したい | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| CKSyncEngine で継続的な双方向同期を実装したい | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| CloudKit 共有参加者・ユーザーの identity（CKUserIdentity）を扱いたい | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| 複数 CloudKit 操作のグループ化・Web サービス用認証トークン取得・共有へのアクセス要求をしたい（CKOperationGroup / CKFetchWebAuthTokenOperation / CKShareRequestAccessOperation） | cloudkit | [references/cloudkit/README.md](references/cloudkit/README.md) |
| ホーム画面ウィジェットを作成・更新したい | widgetkit | [references/widgetkit/README.md](references/widgetkit/README.md) |
| Live Activity / Dynamic Island を実装したい | widgetkit | [references/widgetkit/README.md](references/widgetkit/README.md) |
| コントロールセンター用 ControlWidget を作りたい | widgetkit | [references/widgetkit/README.md](references/widgetkit/README.md) |
| Xcode でウィジェットをプレビューしたい（WidgetPreviewContext） | widgetkit | [references/widgetkit/README.md](references/widgetkit/README.md) |
| TimelineProvider でウィジェットの更新スケジュールを制御したい | widgetkit | [references/widgetkit/README.md](references/widgetkit/README.md) |
| ローカル通知をスケジュールしたい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| 通知の権限リクエスト・設定状態を確認したい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| 通知アクションボタン・カテゴリ・テキスト入力アクションを定義したい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| 通知アクションのアイコン・カスタム通知サウンド名・メッセージ通知のコンテキスト（UNNotificationActionIcon / UNNotificationSoundName / UNNotificationAttributedMessageContext）を扱いたい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| 地理領域トリガーで通知を送りたい | notifications | [references/notifications/README.md](references/notifications/README.md) |
| リモート通知のコンテンツを配信前に加工したい（Notification Service Extension） | notifications | [references/notifications/README.md](references/notifications/README.md) |
| 現在地の取得・位置情報の許可を管理したい | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| SwiftUI の Map ビューにマーカー・アノテーションを表示したい | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| 位置情報の許可を宣言的に要求・診断したい（CLServiceSession / 精度 authorization） | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| 住所と座標を相互変換したい（ジオコーディング・逆ジオコーディング。MKGeocodingRequest / MKReverseGeocodingRequest。CLGeocoder は deprecated） | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| Look Around や地図スタイルを設定したい | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| ジオフェンス・ビーコン領域や継続的なバックグラウンド位置取得を実装したい | location-maps | [references/location-maps/README.md](references/location-maps/README.md) |
| HealthKit でヘルスデータの読み書き権限を要求したい | health-auth | [references/health-auth/README.md](references/health-auth/README.md) |
| 歩数・心拍数・State of Mind などのサンプルを照会・統計集計したい | health-auth | [references/health-auth/README.md](references/health-auth/README.md) |
| Sign in with Apple を実装したい | health-auth | [references/health-auth/README.md](references/health-auth/README.md) |
| SwiftUI から Sign in with Apple / passkey を async で実行したい（AuthorizationController） | health-auth | [references/health-auth/README.md](references/health-auth/README.md) |
| OAuth / OpenID Connect の Web 認証フローを実装したい | health-auth | [references/health-auth/README.md](references/health-auth/README.md) |

## 対象バージョン

出典は developer.apple.com の DocC JSON（`/tutorials/data/documentation/<framework>/<path>.json`）。URL に版が無いため取得日で pin する。反映した正式リリースは 27.3（GA）。

- 2026-12-26 に追加した `declared-age-range/`（6 ページ）と `permissionkit/`（5 ページ）は各 Notes の `Source:` に取得日を記載。シンボルごとの最低 OS 版は各ページの表・Notes にある。地域別の OS 要件は Apple の Age assurance ページ（https://developer.apple.com/support/age-assurance/ ）の記載で、法令上の義務は法務に確認する

- 2026-12-23 に 27.3 の差分を再取得して反映した 24 ページ: `multiseat-subscriptions` / `ckasset` / `aswebauthenticationsession` / `hkhealthstore` / `hkobjecttype` / `hkquantitytype` / `hkquery` / `CLLocationManager` / `CLPlacemark` / `UNMutableNotificationContent` / `appstore` / `apptransaction` / `product-purchaseerror` / `product-purchaseoption` / `product-subscriptioninfo-status` / `product-subscriptioninfo` / `product` / `subscriptionstoreview` / `transaction` / `activityconfiguration` / `activitykit-activity` / `timelineprovidercontext` / `widgetconfiguration` / `widgetfamily`。取得元は各 Notes の `Source:` に記載（ページ全体の再点検ではなく、差分に関わる symbol の取得）
- 2026-11-14 に追加した 11 ページ（`displaymessageaction` / `paymentmethodbinding` / `redeemoption` / `storedownloaderextension` / `ckoperationgroup` / `ckfetchwebauthtokenoperation` / `cksharerequestaccessoperation` / `UNNotificationActionIcon` / `UNNotificationSoundName` / `UNNotificationAttributedMessageContext` / `widgetpreviewcontext`）は各 Notes の `Source:` に取得日を記載
- それ以外のページは過去取得分（個別の取得日は未記録）
