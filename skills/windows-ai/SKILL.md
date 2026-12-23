---
name: windows-ai
description: >
  Windows アプリ開発 (Windows AI Foundry) の AI/ML 統合リファレンス。
  Windows ML (ONNX Runtime)、Windows ML CLI (winml-cli)、CGC、Windows AI APIs、
  LanguageModel (Phi Silica)、Foundry Local、MCP サーバー、App Actions、DirectML、NPU。
  TextRecognizer, ImageObjectExtractor, ImageDescriptionGenerator, SemanticSearch,
  Windows ML Runtime API、execution providers、LearningModel、
  Foundry Local (CLI / REST API / SDK)、IActionProvider。
user-invocable: false
---

# Windows AI リファレンス

Windows AI Foundry を中心とした Windows 上の AI/ML 開発機能の公式ドキュメントを蒸留したリファレンス。
組み込み AI API、ローカル ONNX 推論 (Windows ML)、ローカルモデルホスティング (Foundry Local)、
エージェント連携 (MCP / App Actions)、低レベル GPU 推論 (DirectML)、NPU ハードウェア・プロファイリング (Copilot+ PC / WPR / WPA) を扱う。
ユーザーのタスクに応じて適切な README.md を読み、そこから個別ファイルへ辿ること。

対象版: MS Learn 取得日 2026-12-23 / 2026-12-10 以前 (en-us、各ページ Notes の Source 行)、公式ソース `MicrosoftDocs/windows-ai-docs` コミット `07040c3`、Windows ML 2.6.93 stable (ORT 1.30.1) / Windows ML Runtime API・Task APIs・CGC backend 2.9.42-experimental (ORT 1.30.1)、winml-cli 0.5.0、Windows App SDK 2.6.4 (Phi Silica のトークン不要アクセスの下限)、Foundry Local CLI は preview (新 `server` コマンド体系)。

未追従 (2026-12-23 時点): Windows ML の platform card (`cards/windows-ml-platform-card`) はページ無し。VSR の device-selection ページは専用ページ無し (video-scaler.md に要点のみ)。`winml-cli-samples.md` の `windowsml==2.7.2021a0` は当該公式サンプルページの記載どおり (2.9.42a0 へ未更新)。出典行の無いページと取得日が 2026-12-23 より前のページは、上流の差分 (`9c12477`..`07040c3`) を確認して必要な箇所を反映したが、全文は再確認していない。上流の `get-help`、PyTorch / ML.NET チュートリアル、`models/get-started-*` は対応ページ無し。

## ディレクトリ構成

```text
skills/windows-ai/
  SKILL.md
  references/
    ai-apis/
      README.md
      ai-dev-gallery.md
      platform-card-click-to-do.md
      platform-card-paint.md
      platform-card-recall.md
      platform-card-windows-studio-effects.md
      faq-cloud-vs-local.md
      choose-your-windows-ai-solution.md
      content-moderation.md
      copilot-plus-developer-guide.md
      device-requirements.md
      faq-using-ai.md
      foundry-toolkit-vscode.md
      phi-silica-structured-output.md
      image-description-generator.md
      image-foreground-extractor.md
      image-generator.md
      image-object-extractor.md
      image-object-remover.md
      image-scaler.md
      language-model-best-practices.md
      language-model.md
      language-model-context.md
      language-model-options.md
      phi-silica-lora.md
      platform-card-image-ai-apis.md
      platform-card-phi-silica.md
      platform-card-ocr.md
      local-llms.md
      recognized-text.md
      responsible-ai.md
      semantic-search.md
      speech-recognition-model.md
      text-intelligence-skills.md
      text-recognizer.md
      video-scaler.md
      troubleshooting.md
      get-started.md
      phi-silica-tutorial-maui.md
      phi-silica-tutorial-winui.md
      text-recognition-tutorial.md
      app-content-search-tutorial.md
      imaging-tutorial.md
      imaging-overview.md
      phi-silica-transparency-note.md
      ai-dev-gallery-onnx-llm.md
      app-content-search.md
      text-watermarking.md
      windows-ai-code-samples.md
    windows-ml/
      README.md
      runtime-overview.md
      runtime-get-started.md
      runtime-concepts.md
      runtime-tutorial.md
      runtime-text-generation.md
      runtime-speech-recognition.md
      tasks-overview.md
      tasks-choose-model-path.md
      tasks-chat-completion.md
      tasks-decision.md
      multiple-onnx-versions.md
      efficiency-tips.md
      model-distribution.md
      optional-msix-models.md
      api-reference.md
      bring-your-own-eps.md
      cgc-backend.md
      check-ep-versions.md
      deployment-bootstrap.md
      eps-vs-bring-your-own.md
      execution-provider-catalog.md
      execution-provider-errors.md
      execution-providers-overview.md
      get-started.md
      install-execution-providers.md
      learning-model-binding.md
      learning-model-evaluation-result.md
      learning-model-session.md
      learning-model.md
      legacy-windows-machine-learning.md
      logs.md
      migrate-to-windows-ml.md
      model-catalog-source-schema.md
      model-catalog.md
      model-compilation.md
      model-conversion.md
      models.md
      onnx-runtime-inference.md
      onnx-versions.md
      overview.md
      register-execution-providers.md
      run-genai-onnx-models.md
      samples.md
      select-execution-providers.md
      supported-execution-providers.md
      tutorial.md
      update-eps.md
      webgpu-ep.md
      winml-cli.md
      third-party-notices.md
      winml-cli-agent-skill.md
      winml-cli-cgc-setup.md
      winml-cli-cgc-samples.md
      winml-cli-cgc-text-generation.md
      winml-cli-cgc-gpu-measurement.md
      winml-cli-cmd-analyze.md
      winml-cli-cmd-build.md
      winml-cli-cmd-catalog.md
      winml-cli-cmd-cgc.md
      winml-cli-cmd-compile.md
      winml-cli-cmd-config.md
      winml-cli-cmd-eval.md
      winml-cli-cmd-export.md
      winml-cli-cmd-inspect.md
      winml-cli-cmd-optimize.md
      winml-cli-cmd-perf.md
      winml-cli-cmd-quantize.md
      winml-cli-cmd-sys.md
      winml-cli-commands-overview.md
      winml-cli-concepts-fundamentals.md
      winml-cli-concepts-pipeline.md
      winml-cli-config-schema.md
      winml-cli-contributing.md
      winml-cli-installation.md
      winml-cli-output-layout.md
      winml-cli-privacy.md
      winml-cli-python-api.md
      winml-cli-quickstart.md
      winml-cli-samples.md
      winml-cli-supported-models.md
      winml-cli-troubleshooting.md
      winml-cli-tutorials.md
      winml-cli-ui-quickstart.md
    foundry-local/
      README.md
      architecture.md
      cache-management.md
      installation-and-cli.md
      model-catalog.md
      overview.md
      rest-api.md
      sdk.md
      winml-package.md
      get-started.md
      winui-local-ai-tutorial.md
    mcp-app-actions/
      README.md
      mcp-overview.md
      mcp-server-overview.md
      mcp-windows-identity.md
      mcp-mcpb.md
      mcp-manual.md
      mcp-containment.md
      test-mcp-server.md
      quickstart-mcp-host.md
      file-connector.md
      odr-tool.md
      app-actions-overview.md
      actions-get-started.md
      actions-uri-launch.md
      actions-iactionprovider-manual.md
      actions-filter-caller.md
      actions-streaming-text.md
      actions-remote-files.md
      actions-availability.md
      actions-display-ui.md
      actions-json.md
      actions-provider-manifest.md
      actions-test-tool.md
      actions-consume.md
      actions-rai-safety.md
      agent-launchers-overview.md
      agents-get-started.md
      agents-json.md
      agent-workspace.md
      security-consent-model.md
    directml/
      README.md
      api-reference-constants.md
      api-reference-enumerations.md
      api-reference-functions.md
      api-reference-interfaces.md
      api-reference-structures.md
      cuda-on-wsl2.md
      debug-layer.md
      dmlcreatedevice.md
      directml-overview.md
      directml-tools.md
      directmlx.md
      errors-and-device-removal.md
      feature-level-history.md
      fused-operators.md
      gpu-accelerated-training.md
      graphs.md
      helper-functions.md
      idmlbindingtable.md
      idmlcommandrecorder.md
      idmlcompiledoperator.md
      idmloperator.md
      idmloperatorinitializer.md
      onnxruntime-directml.md
      operators.md
      programming-guide.md
      pytorch-directml.md
      resource-lifetime-sync.md
      sample-applications.md
      strides-padding-layout.md
      tensors.md
      tensorflow-directml.md
      tensorflow-directml-faq.md
      uav-barriers.md
      version-history.md
      webnn-overview.md
      webnn-tutorial.md
    npu-devices/
      README.md
      byom-model-sources.md
      gpuview-npu.md
      npu-hardware-overview.md
      onnxruntime-etw-tracing.md
      task-manager-npu.md
      wpr-wpa-npu-profiling.md
  samples/
    README.md
    first-windows-ai-api-call.md
    foundry-local-quickstart.md
    compile-onnx-model-on-first-run.md
    windows-ml-runtime-api-run-model.md
  scripts/
    README.md
    install.md
    diagnostics.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/<category>/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| LanguageModel でオンデバイス生成 AI (Phi Silica) を呼び出したい | ai-apis | [references/ai-apis/README.md](references/ai-apis/README.md) |
| TextRecognizer / ImageScaler / ImageObjectExtractor / ImageDescriptionGenerator で画像・OCR 処理を実装したい | ai-apis | [references/ai-apis/README.md](references/ai-apis/README.md) |
| SemanticSearch / App Content Search (AppContentIndexer) / ContentModeration / テキスト API ウォーターマーク / responsible AI ガイドラインを適用したい | ai-apis | [references/ai-apis/README.md](references/ai-apis/README.md) |
| Copilot+ PC 向け開発ガイド・AI Dev Gallery・Foundry Toolkit で AI 機能を選定・試作したい | ai-apis | [references/ai-apis/README.md](references/ai-apis/README.md) |
| Windows ML で ONNX モデルをローカル推論したい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| execution providers の選択・登録・インストール・トラブルシューティングをしたい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| LearningModel / LearningModelSession でモデルをバインド・評価したい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| Windows ML の CLI・診断ログ・WebGPU EP を扱いたい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| Windows AI API の開発環境構築・初回呼び出し・Phi Silica / OCR / Imaging / Semantic Search のチュートリアルを進めたい | ai-apis | [references/ai-apis/README.md](references/ai-apis/README.md) |
| Windows ML Runtime API (experimental, C++/Python。C# は一時ラッパー経由) でパイプライン・ステージ・テンソルを明示制御したい (GGUF / SafeTensors は Runtime パイプライン非対応で Task APIs 経由、llama.cpp は `windowsml-llama-core`) | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| 自前の LM / Whisper モデルで Text Generation / Speech Recognition (experimental) を使いたい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| モデル配布 (同梱 / optional MSIX package / 別途ダウンロード / アプリ間共有)・推論の効率化・複数 ORT 版の同居を設計したい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| CGC backend (experimental) で GPU 推論したい (検証済みモデル・`.oir` / `.mlirbc`・`winml cgc`・CGC 向けのセットアップ / サンプル / テキスト生成 / GPU 計測) (cgc-backend, winml-cli-cgc-*) | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| 自前モデルで Task APIs (experimental: テキスト生成 / chat completion / 音声認識 / decision) を使いたい (tasks-*) | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| Windows ML CLI (`winml`: sys / inspect / catalog / cgc / config / export / analyze / optimize / quantize / compile / build / perf / eval) でモデルを変換・量子化・EP 向けコンパイル・ベンチマークしたい (winml-cli-*) | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| Windows ML の EP による高速化の概要・サードパーティライセンスを確認したい | windows-ml | [references/windows-ml/README.md](references/windows-ml/README.md) |
| Foundry Local を WinUI / C# アプリに組み込みたい | foundry-local | [references/foundry-local/README.md](references/foundry-local/README.md) |
| Foundry Local で LLM をローカルホストしたい | foundry-local | [references/foundry-local/README.md](references/foundry-local/README.md) |
| Foundry Local の CLI / REST API / SDK / model catalog / キャッシュ管理を使いたい | foundry-local | [references/foundry-local/README.md](references/foundry-local/README.md) |
| MCP サーバーを実装・登録・テストしたい | mcp-app-actions | [references/mcp-app-actions/README.md](references/mcp-app-actions/README.md) |
| App Actions / IActionProvider でアプリの機能を外部公開したい | mcp-app-actions | [references/mcp-app-actions/README.md](references/mcp-app-actions/README.md) |
| Agent Launchers / Agent Workspace / セキュリティ同意モデルを実装したい | mcp-app-actions | [references/mcp-app-actions/README.md](references/mcp-app-actions/README.md) |
| DirectML で GPU 推論デバイス・オペレーター・テンソルを直接制御したい | directml | [references/directml/README.md](references/directml/README.md) |
| ONNX Runtime / PyTorch / TensorFlow から DirectML バックエンドを利用したい | directml | [references/directml/README.md](references/directml/README.md) |
| WebNN で GPU/NPU 推論をブラウザ・アプリから呼び出したい | directml | [references/directml/README.md](references/directml/README.md) |
| Copilot+ PC / NPU ハードウェア要件を確認したい | npu-devices | [references/npu-devices/README.md](references/npu-devices/README.md) |
| Task Manager / WPR / WPA / GPUView / ETW で NPU 使用率・推論を計測したい | npu-devices | [references/npu-devices/README.md](references/npu-devices/README.md) |
| 自前 ONNX モデルを NPU 向けに調達・量子化したい (BYOM) | npu-devices | [references/npu-devices/README.md](references/npu-devices/README.md) |
| 典型的な使い方 (初回 API 呼び出し・Foundry Local・初回起動時のモデルコンパイル・Runtime API 実行) を知りたい | samples | [samples/README.md](samples/README.md) |
| インストール・診断コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |

棲み分け: Windows ML Runtime の Speech Recognition / Text Generation (自前モデル持ち込み、experimental) と、Windows AI APIs の SpeechRecognitionModel / LanguageModel (OS 提供モデル) は別物。

このスキルは Windows AI Foundry 配下の AI/ML 機能（組み込み AI API、ローカル推論、エージェント連携、DirectML、NPU ハードウェア・プロファイリング）のみを扱う。
WinUI コントロールやレイアウト・データバインディングなど UI 実装は windows-winui-controls, windows-winui-ui, windows-app-sdk が担当し、パッケージング・配布は windows-packaging-publish、グラフィックス・メディア描画は windows-graphics-media が担当する。
