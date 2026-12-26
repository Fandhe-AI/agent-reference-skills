---
name: android-media-camera
description: >
  Android アプリ開発 (Kotlin) の Media3 / CameraX リファレンス。androidx.media3, androidx.camera。
  ExoPlayer, HLS / DASH / RTSP / SmoothStreaming, HlsInterstitialsAdsLoader, CMCD,
  MediaSession, MediaSessionService, MediaLibraryService, DRM, Compose UI (PlayerSurface),
  ProcessCameraProvider, CameraSelector, ImageCapture, ImageAnalysis, VideoCapture, CameraInfo,
  CameraX Extensions, Camera2 Interop, Camera1 移行。
user-invocable: false
---

# Android メディア再生・カメラリファレンス

Android の Media3 (再生・セッション) と CameraX (撮影) の公式ドキュメントを蒸留したスキル。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

## 対象バージョン

取得日 2026-11-14（CameraX 1.7.0 / MediaRouter 1.9.0 の追従分は 2026-12-10）。2026-12-23 の再取得: `android-tv.md` / `troubleshooting.md` / `surface-types.md` / `camera1-to-camerax.md` は各ガイドと照合、`compose-ui.md` は compose-material3 ガイドによる操作部表示の追記のみ、`dash.md` / `hls.md` / `rtsp.md` / `smoothstreaming.md` は依存関係の版のみ、`media-router.md` はリリースノートの 1.9.1 分のみ。2026-12-26: `camerax-architecture.md` をガイドと照合。出典は developer.android.com のガイドページと androidx リリースノート。

- Media3: 1.11.2（stable、2026-12-21）。1.12.0-rc02 は pre-release のため本文未追従（`C.DEFAULT_BUFFER_SEGMENT_SIZE` 変更・`Timeline.getPeriodPosition` 削除・`Flags` / Canary mode・`minSdk` 24・`Player` のスロット型変更等）
- CameraX: 1.7.0（stable、2026-11-18）。1.8.0-alpha01 は pre-release のため未追従。`camerax-architecture.md` は公式ガイドの記載に追従（minSdk 24・Java 11 target。ガイドの依存例は 1.8.0-alpha01 だが stable 1.7.0 を維持）。Camera2 Interop V2 の stable 化は `camera2-interop.md` の Notes。CameraX の他ページの本文は `camera1-to-camerax.md`（2026-12-23 再取得）を除き 2026-11-14 取得のままで、1.7.0 の追加分は該当ページの Notes のみ（未追従: Kotlin DSL ビルダー、`camera-common`、ImageAnalysis の capabilities 等の詳細）。`camera-state.md` / `camera1-to-camerax.md` の API 21 の記述は公式原文のまま（minSdk 24 との食い違いは Notes に記載）
- MediaRouter: 1.9.1（stable、2026-12-16）。1.9.0 / 1.9.1 の追加分は `media-router.md` の Notes のみ。他ページの版数は未記載
- `developer.android.com/reference/**` は取得不可のため、シグネチャはガイドページ・リリースノートと Google Maven の sources.jar に基づく
- 追跡トリガー: Media3 1.12.0 stable、CameraX 1.7.x 以降の stable、MediaRouter 1.9.2 以降の stable の公開時に `/update-skill android-media-camera check`

## ディレクトリ構成

```text
skills/android-media-camera/
  SKILL.md
  references/
    media3-playback/
      README.md
      ad-insertion.md
      analytics.md
      android-tv.md
      audio-attributes.md
      cast-player.md
      cmcd.md
      compose-ui.md
      customization.md
      dash.md
      data-source-cache.md
      downloading-media.md
      drm.md
      exoplayer.md
      hls.md
      images.md
      live-streaming.md
      media-item.md
      media-metadata.md
      media-source.md
      network-stacks.md
      playback-exception.md
      playback-parameters.md
      player.md
      player-listener.md
      player-view.md
      preload-manager.md
      progressive.md
      retrieving-metadata.md
      rtsp.md
      smoothstreaming.md
      surface-types.md
      timeline-tracks.md
      track-selection.md
      troubleshooting.md
    media-session-editing/
      README.md
      command-button.md
      composition-player.md
      composition.md
      edited-media-item.md
      media-browser.md
      media-button-receiver.md
      media-controller.md
      media-library-service.md
      media-notification-provider.md
      media-session-callback.md
      media-session-service.md
      media-session.md
      muxer-customization.md
      session-commands.md
      session-token.md
      tone-mapping.md
      transformer.md
    media3-inspector/
      README.md
      frame-extractor.md
      media-extractor-compat.md
      metadata-retriever.md
    mediarouter/
      README.md
      media-router.md
      media-route-button.md
      media-route-provider.md
      media-route-selector.md
      remote-playback-client.md
    camerax-usecases/
      README.md
      camera1-to-camerax.md
      camera-permissions.md
      camera-controller.md
      camera-effect.md
      camera-compose-viewfinder.md
      camera-selector.md
      camerax-architecture.md
      image-analysis.md
      image-capture.md
      mlkit-analyzer.md
      orientation-rotation.md
      preview.md
      preview-view.md
      process-camera-provider.md
      recording.md
      transform-output.md
      use-case-group-viewport.md
      video-capture.md
      zero-shutter-lag.md
    camerax-config/
      README.md
      camera2-interop.md
      camera-control.md
      camera-filter.md
      camera-info.md
      camera-state.md
      camera-extensions.md
      camerax-config.md
      concurrent-camera.md
      dynamic-range.md
      exposure-state.md
      focus-metering-action.md
      resolution-selector.md
      zoom-state.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/{category}/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Player / ExoPlayer で音声・動画を再生したい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| MediaItem / MediaSource / DataSource でメディアソースを構築したい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| TrackSelector / Timeline / Tracks でトラック選択・再生リスト構造を扱いたい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| PlayerView / Compose UI で再生画面を組み立てたい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| DRM 保護コンテンツを再生したい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| DownloadManager / DownloadService でオフライン再生用にメディアをダウンロードしたい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| ストリーム形式別 (Progressive / DASH / HLS / SmoothStreaming / RTSP / 画像) に再生したい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| ExoPlayer の再生トラブル (cleartext / SSL / シーク / MPEG-TS / unstable API lint) を解決したい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| 動画出力 Surface (SurfaceView / TextureView) の選択や Android TV の D-pad 対応をしたい | media3-playback | [references/media3-playback/README.md](references/media3-playback/README.md) |
| MediaSession / MediaSessionService でバックグラウンド再生・外部連携をしたい | media-session-editing | [references/media-session-editing/README.md](references/media-session-editing/README.md) |
| MediaController / MediaBrowser でセッションに接続・操作したい | media-session-editing | [references/media-session-editing/README.md](references/media-session-editing/README.md) |
| メディア通知 (MediaNotification.Provider) をカスタマイズしたい | media-session-editing | [references/media-session-editing/README.md](references/media-session-editing/README.md) |
| Transformer でメディアの編集・トランスコードをしたい | media-session-editing | [references/media-session-editing/README.md](references/media-session-editing/README.md) |
| 再生せずに MediaItem のメタデータ・解像度・コーデックを取得したい | media3-inspector | [references/media3-inspector/README.md](references/media3-inspector/README.md) |
| サムネイル・フレーム抽出や MediaExtractor 互換のデマルチプレクスをしたい | media3-inspector | [references/media3-inspector/README.md](references/media3-inspector/README.md) |
| 外部出力デバイス・出力先ルートの検出・選択をしたい | mediarouter | [references/mediarouter/README.md](references/mediarouter/README.md) |
| MediaRouteButton でルート選択 UI を表示したい | mediarouter | [references/mediarouter/README.md](references/mediarouter/README.md) |
| カスタム MediaRouteProvider の公開やリモート再生コマンド送信をしたい | mediarouter | [references/mediarouter/README.md](references/mediarouter/README.md) |
| ProcessCameraProvider / Preview / ImageCapture でカメラプレビュー・撮影を実装したい | camerax-usecases | [references/camerax-usecases/README.md](references/camerax-usecases/README.md) |
| ImageAnalysis / VideoCapture でフレーム解析・動画録画をしたい | camerax-usecases | [references/camerax-usecases/README.md](references/camerax-usecases/README.md) |
| CameraController で高レベル API を使いたい | camerax-usecases | [references/camerax-usecases/README.md](references/camerax-usecases/README.md) |
| CameraX のアーキテクチャ・ライフサイクル・依存関係を理解したい | camerax-usecases | [references/camerax-usecases/README.md](references/camerax-usecases/README.md) |
| Camera1 (android.hardware.Camera) から CameraX へ移行したい | camerax-usecases | [references/camerax-usecases/README.md](references/camerax-usecases/README.md) |
| CameraControl / CameraInfo でズーム・フォーカス・露出を制御したい | camerax-config | [references/camerax-config/README.md](references/camerax-config/README.md) |
| CameraX Extensions / Camera2 Interop / ConcurrentCamera を使いたい | camerax-config | [references/camerax-config/README.md](references/camerax-config/README.md) |

フォアグラウンドサービスの実装は `android-background-work`、通知の一般的な扱いは `android-platform-core`、撮影データの保存先（MediaStore/ストレージ）は `android-data` を参照。
