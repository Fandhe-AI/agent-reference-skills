---
name: windows-platform-integration
description: >
  Windows アプリ開発 (Windows App SDK / WinRT) の OS 統合 API リファレンス。
  MXC サンドボックス, DeviceInformation, Windows People, センサー (Accelerometer, Gyrometer, Pedometer), Bluetooth LE, USB, Serial, HID,
  HttpClient, StreamSocket, WebSocket, BackgroundDownloader, PointerInput, KeyboardInput,
  ResourceLoader, PasswordVault, OAuth2Manager, WAM / MSAL, WebAuthenticationBroker,
  Clipboard, Launcher, JumpList, StartupTask。
user-invocable: false
---

# Windows Platform Integration リファレンス

Windows App SDK / WinRT が提供する OS 統合 API 群の公式ドキュメントを蒸留したリファレンス。
デバイス・センサー、ネットワーク通信、入力処理、地域化・多言語対応、セキュリティ・ID 管理、
シェル連携（クリップボード・共有・タスクバー・タイル等）、エージェントなどのワークロードを権限を絞って実行する
Microsoft Execution Containers (MXC) を扱う。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

## ディレクトリ構成

```text
skills/windows-platform-integration/
  SKILL.md
  references/
    devices-sensors/
      README.md
      device-information.md
      device-watcher.md
      accelerometer.md
      gyrometer.md
      compass.md
      inclinometer.md
      light-sensor.md
      orientation-sensor.md
      simple-orientation-sensor.md
      pedometer.md
      proximity-sensor.md
      activity-sensor.md
      altimeter.md
      barometer.md
      bluetooth-le-device.md
      gatt-device-service.md
      bluetooth-le-advertisement-watcher.md
      bluetooth-rfcomm.md
      device-pairing.md
      gatt-server.md
      usb-device.md
      serial-device.md
      hid-device.md
      battery.md
      power-manager.md
      printing.md
      image-scanner.md
      point-of-service.md
      wifi-and-radios.md
      lamp-array.md
      device-capabilities-manifest.md
    networking/
      README.md
      http-client.md
      http-request-message.md
      http-response-message.md
      http-base-protocol-filter.md
      http-cookie-manager.md
      windows-vs-dotnet-http.md
      stream-socket.md
      stream-socket-listener.md
      datagram-socket.md
      message-web-socket.md
      stream-web-socket.md
      background-downloader.md
      background-uploader.md
      background-network-communications.md
      networking-basics.md
      which-networking-technology.md
      download-operation.md
      network-information.md
      connection-profile.md
      proximity.md
      dnssd.md
      syndication.md
      network-capabilities.md
      loopback-exemption.md
    input/
      README.md
      pointer-input.md
      keyboard-input.md
      keyboard-accelerators.md
      access-keys.md
      focus-manager.md
      xy-focus.md
      tab-navigation.md
      gesture-recognizer.md
      haptic-feedback.md
      identify-input-devices.md
      input-activation-listener.md
      input-pointer-source.md
      input-keyboard-source.md
      input-pane.md
      pen-and-ink.md
      drag-and-drop.md
      text-input-ime.md
    globalization/
      README.md
      application-languages.md
      language.md
      calendar.md
      geographic-region.md
      clock-identifiers.md
      currency-identifiers.md
      decimal-formatter.md
      currency-formatter.md
      percent-formatter.md
      numeral-system.md
      date-time-formatter.md
      resource-loader-resw.md
      resource-qualifiers.md
      bidirectional-text.md
      package-manifest-languages.md
      multilingual-app-toolkit.md
    security-identity/
      README.md
      password-vault.md
      password-credential.md
      key-credential-manager.md
      key-credential.md
      user-consent-verifier.md
      user-consent-verification-result.md
      oauth2-manager.md
      web-authentication-broker.md
      web-authentication-core-manager.md
      web-account-manager.md
      web-account-provider.md
      cryptographic-buffer.md
      hash-algorithm-provider.md
      symmetric-key-algorithm-provider.md
      asymmetric-key-algorithm-provider.md
      data-protection-provider.md
      certificate.md
      certificate-enrollment-manager.md
      smart-cards.md
      windows-hello-passkeys.md
      fingerprint-biometrics.md
      share-certificates.md
      age-signals.md
      app-capabilities.md
      appcontainer.md
    windows-integration/
      README.md
      clipboard.md
      data-package.md
      data-package-view.md
      data-transfer-manager.md
      share-sheet-send.md
      share-sheet-receive.md
      share-sheet-contacts.md
      share-dataformat-reference.md
      default-apps-platform.md
      protocol-file-association.md
      protocol-activation.md
      launcher.md
      cross-device-people-api.md
      people-contribute-contacts.md
      people-rank-contacts.md
      people-communication-actions.md
      people-contact-activities.md
      cross-device-resume-overview.md
      cross-device-resume-promoted-install.md
      connected-experiences-overview.md
      phone-link-notifications.md
      smart-app-control.md
      jump-list.md
      taskbar-manager.md
      pin-to-taskbar.md
      secondary-tile.md
      start-screen-manager.md
      startup-task.md
      app-diagnostic-info.md
      app-actions-search.md
      context-menu-extensions.md
      recall.md
      search-providers.md
      cloud-search-integration.md
      widget-providers.md
      feed-providers.md
      microsoft-copilot-key-provider.md
    mxc/
      README.md
      overview.md
      architecture.md
      platform-support.md
      quickstart.md
      policy.md
      examples.md
      learning-mode.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| USB / Bluetooth LE / Serial / HID デバイスを列挙・接続したい | devices-sensors | [references/devices-sensors/README.md](references/devices-sensors/README.md) |
| Accelerometer / Gyrometer / Compass / OrientationSensor でセンサー値を取得したい | devices-sensors | [references/devices-sensors/README.md](references/devices-sensors/README.md) |
| Battery / PowerManager で電源状態を監視したい | devices-sensors | [references/devices-sensors/README.md](references/devices-sensors/README.md) |
| HttpClient / WebSocket で HTTP・双方向通信を実装したい | networking | [references/networking/README.md](references/networking/README.md) |
| StreamSocket / DatagramSocket で TCP/UDP 通信を実装したい | networking | [references/networking/README.md](references/networking/README.md) |
| BackgroundDownloader / BackgroundUploader でバックグラウンド転送を行いたい | networking | [references/networking/README.md](references/networking/README.md) |
| ネットワーク技術の選択・バックグラウンド通信 (デスクトップは直接の非同期 API、UWP は SocketActivityTrigger / ControlChannelTrigger) を設計したい | networking | [references/networking/README.md](references/networking/README.md) |
| NetworkInformation / ConnectionProfile で接続状態を判定したい | networking | [references/networking/README.md](references/networking/README.md) |
| ポインター・キーボード入力をハンドリングしたい | input | [references/input/README.md](references/input/README.md) |
| FocusManager / XYFocus / タブナビゲーションでフォーカス制御したい | input | [references/input/README.md](references/input/README.md) |
| ペン入力・ドラッグアンドドロップ・IME 入力を扱いたい | input | [references/input/README.md](references/input/README.md) |
| 日付・通貨・数値を地域設定に合わせてフォーマットしたい | globalization | [references/globalization/README.md](references/globalization/README.md) |
| .resw リソースで多言語化・アプリの表示言語を切り替えたい | globalization | [references/globalization/README.md](references/globalization/README.md) |
| 右書き言語・双方向テキストに対応したい | globalization | [references/globalization/README.md](references/globalization/README.md) |
| PasswordVault / 資格情報を安全に保存したい | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| Windows Hello / Passkeys / WebAuthenticationBroker で認証したい | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| CryptographicBuffer / 証明書で暗号化・署名を行いたい | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| サードパーティ IdP へ OAuth 2.0 (PKCE) で認可したい (OAuth2Manager) | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| Microsoft アカウント / Entra ID で WAM・MSAL サインインしたい | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| ユーザーの年齢層・年齢確認状態を取得したい (Age signals) | security-identity | [references/security-identity/README.md](references/security-identity/README.md) |
| クリップボード・共有 (DataTransferManager) を実装したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| JumpList / TaskbarManager / SecondaryTile / スタート画面連携をしたい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| プロトコルアクティベーション・StartupTask で起動制御をしたい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Share Sheet の送信・受信・連絡先候補への表示を実装したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Windows People への連絡先登録・順位付け・通信アクション・連絡先アクティビティを実装したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Widgets Board のウィジェット・Dashboard フィードを提供したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Recall 連携・Windows Search 提供元・Copilot キー・taskbar ピン留めを実装したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Connected Experiences (People / Resume / Share) 全体像を把握したい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Smart App Control に対応した署名・動作確認をしたい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| Phone Link 通知からデスクトップアプリを起動・インストールさせたい | windows-integration | [references/windows-integration/README.md](references/windows-integration/README.md) |
| エージェントやスクリプトをファイル・ネットワーク・UI の権限を絞って実行したい (Microsoft Execution Containers / MXC) | mxc | [references/mxc/README.md](references/mxc/README.md) |
| MXC のポリシー作成・Learning Mode・対応プラットフォームを確認したい | mxc | [references/mxc/README.md](references/mxc/README.md) |

このスキルは Windows App SDK / WinRT の OS 統合 API（デバイス・ネットワーク・入力・地域化・セキュリティ・シェル連携）と、公式が Windows の Security and identity に置く MXC（Windows / Linux / macOS 対応の SDK。Windows App SDK / WinRT の API ではない）を扱う。
コントロール・レイアウト・XAML UI は windows-winui-controls / windows-winui-ui / windows-design、グラフィックス・メディア描画は windows-graphics-media、パッケージング・配布は windows-packaging-publish が担当する。
Smart App Control の署名手順も windows-packaging-publish が担当し、本スキルは動作・挙動の確認のみを扱う。
リファレンス本文は learn.microsoft.com en-us を 2026-10-16 に取得した内容に準拠する。
次のページ群は、後から取得または再取得した（取得日は各ページの Notes）。

- 2026-11-14: `windows-integration/widget-providers.md`・`windows-integration/connected-experiences-overview.md`
- 2026-12-23: networking のうち `networking-basics`・`which-networking-technology`・`background-network-communications`・`background-downloader`・`background-uploader`・`download-operation`・`syndication`・`network-capabilities`・`windows-vs-dotnet-http`・`http-client`・`dnssd`、Windows People の各ページと `share-sheet-contacts`・`cross-device-resume-overview`、`security-identity/` の `age-signals`・`password-vault`・`appcontainer`・`key-credential`、`devices-sensors/lamp-array.md`（一部の節だけを再取得したページを含む）
- 2026-12-26: `mxc/` の全ページ（Learn の MXC 8 ページ。概要と releases は `overview.md` にまとめた）。Learn の本文は MXC 1.0 V1 SDK が基準で、取得時点の最新リリースは v1.3.0。後続リリースとの差は各ページの Notes

Windows App SDK の版は各ページの記述に従い、スキル全体では特定の版に pin していない。
