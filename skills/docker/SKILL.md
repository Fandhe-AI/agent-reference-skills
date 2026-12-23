---
name: docker
description: >
  Docker (Docker Engine / Dockerfile / Compose / Buildx) の Dockerfile 命令, docker CLI,
  compose.yaml (Compose Specification), BuildKit, Bake (HCL), マルチステージ, マルチプラットフォーム,
  ビルドキャッシュ, SBOM / provenance (SLSA v1), reproducible builds, Compose jobs (実験的), dockerd, daemon.json,
  logging driver, rootless, seccomp。
user-invocable: false
---

# Docker

Docker Engine / Dockerfile / Docker Compose / Buildx (BuildKit) の公式ドキュメントを蒸留したリファレンス。

## 対象バージョン

- 出典は docs.docker.com の Markdown twin（`<path>.md`）。本文の取得日 2026-12-10 JST、原本との差分照合 2026-12-24 JST（範囲内の本文に反映すべき差分が無いため、ページは再取得していない）
- 原本 `docker/docs` の `main` は `5103ce13ce3cd0bf242f0bc278d2fe2f50e21e60`（2026-12-23T16:28:07+01:00）。`docker/docs` には現行版のリリースタグが無いため SHA で pin
- 同 SHA の `go.mod` / `_vendor/modules.txt` に書かれた vendoring 版を正とする: CLI v29.10.1 / Engine v29.10.2（`hugo.yaml` の `docker_ce_version`）/ Engine API v1.57.0 / BuildKit v0.35.1 / Buildx v0.39.1 / Compose v5.8.1
- 公開済みだが同 SHA では未 vendoring の版: CLI v29.10.2 / BuildKit v0.35.2 / Engine API v1.57.1。CLI と BuildKit は旧版とのタグ間比較でドキュメントの変更なし。Engine API リファレンスは収録範囲外
- 旧 pin（ae91be2、2026-12-10）との差分は、範囲内では Engine の版表記、`docker buildx rm` の誤記修正（本 skill は元から `rm`）、Compose インストール概要の画像削除のみで、本文の変更なし
- さらに前の旧 pin（553482c、2026-11-14）との差分（Compose file の `services` ページの container-spec / workload-spec / jobs への分割、SLSA provenance v1 既定化、`oci-mediatypes` 既定値、local exporter の `mode=delete`、S3 キャッシュの追加パラメータ、`TARGETSTAGE`、実験的 Jobs 等）を反映済み。その前の旧 pin（31d174d、2026-10-16）からの差分のうち skill の範囲（Dockerfile / build / bake / Compose / buildx / GitHub Actions）を反映済み。公式側が旧版のままのページ（Compose インストール手順の v5.6.0 など）は原文どおり。`scripts/` のうち CLI 例由来のページ（cli-cheatsheet / cleanup-prune / buildx-bake）は取得日 2026-10-16 のまま未再取得（該当 CLI 例に差分なし）。install-engine は対応ディストリビューション表に AlmaLinux / Oracle Linux / Rocky Linux のみ 2026-12-10 で追加（本文の手順は 2026-10-16 のまま）
- `hugo.yaml` の `buildkit_version` 0.32.0 は例示用の値であり、版の根拠にしない

## ディレクトリ構成

```text
skills/docker/
  SKILL.md
  references/
    dockerfile/
      README.md
      from.md / run.md / run-mount.md / copy.md / add.md / cmd.md / entrypoint.md / env.md ...
    build/
      README.md
      build-overview.md / build-context.md / multi-stage.md / multi-platform.md / secrets.md / drivers.md / reproducible-builds.md ...
    build-cache-bake/
      README.md
      cache.md / cache-backends.md / cache-backend-gha.md / bake.md / bake-targets.md / bake-variables.md ...
    cli-buildx/
      README.md
      buildx-build.md / buildx-bake.md / buildx-create.md / buildx-imagetools-create.md ...
    cli-container/
      README.md
      container-run.md / container-exec.md / container-logs.md / container-ls.md ...
    cli-image-system/
      README.md
      docker.md / image-pull.md / image-push.md / login.md / system-prune.md ...
    cli-network-volume-context/
      README.md
      network-create.md / volume-create.md / context-create.md ...
    compose-file/
      README.md
      overview.md / services-image-command.md / services-lifecycle.md / jobs.md / networks.md / volumes.md / profiles.md ...
    compose-cli/
      README.md
      compose-up.md / compose-down.md / compose-build.md / compose-watch.md / envvars.md ...
    engine-network-storage/
      README.md
      networking-overview.md / driver-bridge.md / port-publishing.md / volumes.md / bind-mounts.md / storage-drivers.md ...
    engine-daemon-logging/
      README.md
      dockerd.md / daemon-overview.md / daemon-jobs.md / logging-configure.md / log-driver-json-file.md / live-restore.md ...
    engine-containers-security/
      README.md
      running-containers.md / resource-constraints.md / gpu.md / rootless.md / seccomp.md / security-overview.md ...
  samples/
    README.md
    writing-a-dockerfile.md / multi-stage-builds.md / compose-quickstart.md / compose-gpu-support.md / gha-cache.md ...
  scripts/
    README.md
    install-engine.md
    install-compose.md
    cli-cheatsheet.md
    cleanup-prune.md
    buildx-bake.md
```

## 探索手順

タスクからカテゴリを引き、カテゴリの README.md で目的のページを特定する:

1. 下記マッピング表でタスクに対応するカテゴリを探す
2. そのカテゴリの `references/<category>/README.md` を参照して目的のページを特定する
3. 該当ページの `.md` を Read して詳細を確認する
4. 使い方の実例は `samples/README.md`、実行コマンドは `scripts/README.md` を参照する

## タスク → カテゴリ マッピング

| タスク | カテゴリ | 参照 README |
|--------|---------|------------|
| Dockerfile 命令 (FROM / RUN / COPY / ENTRYPOINT / HEALTHCHECK) の構文を知りたい | dockerfile | [references/dockerfile/README.md](references/dockerfile/README.md) |
| parser directive・here-document・build check rules を知りたい | dockerfile | [references/dockerfile/README.md](references/dockerfile/README.md) |
| ビルドコンテキスト・マルチステージ・マルチプラットフォームを設定したい | build | [references/build/README.md](references/build/README.md) |
| builder / driver / exporter / BuildKit 設定 (buildkitd.toml) を知りたい | build | [references/build/README.md](references/build/README.md) |
| SBOM・provenance などの attestations、ビルドシークレットを扱いたい | build | [references/build/README.md](references/build/README.md) |
| 再現可能ビルド (SOURCE_DATE_EPOCH、source policy で HTTP ダウンロードを pin) を設定したい | build | [references/build/README.md](references/build/README.md) |
| ビルドキャッシュの最適化・キャッシュバックエンド (registry / gha / s3 / local) を選びたい | build-cache-bake | [references/build-cache-bake/README.md](references/build-cache-bake/README.md) |
| Bake ファイル (HCL / targets / variables / matrix / inheritance) を書きたい | build-cache-bake | [references/build-cache-bake/README.md](references/build-cache-bake/README.md) |
| docker buildx サブコマンドのオプションを知りたい | cli-buildx | [references/cli-buildx/README.md](references/cli-buildx/README.md) |
| buildx imagetools・build history を使いたい | cli-buildx | [references/cli-buildx/README.md](references/cli-buildx/README.md) |
| docker container run / exec / logs / cp などのオプションを知りたい | cli-container | [references/cli-container/README.md](references/cli-container/README.md) |
| docker image / login / search / system prune / docker init を使いたい | cli-image-system | [references/cli-image-system/README.md](references/cli-image-system/README.md) |
| docker network / volume / context コマンドを使いたい | cli-network-volume-context | [references/cli-network-volume-context/README.md](references/cli-network-volume-context/README.md) |
| Compose ファイルの services / networks / volumes / secrets / profiles を書きたい | compose-file | [references/compose-file/README.md](references/compose-file/README.md) |
| Compose の include / merge / extends / interpolation / models を使いたい | compose-file | [references/compose-file/README.md](references/compose-file/README.md) |
| Compose の jobs (一回限り・cron 実行、実験的) と Engine の jobs extension を設定したい | compose-file / engine-daemon-logging | [references/compose-file/README.md](references/compose-file/README.md) / [references/engine-daemon-logging/README.md](references/engine-daemon-logging/README.md) |
| docker compose up / down / run / watch などのオプションを知りたい | compose-cli | [references/compose-cli/README.md](references/compose-cli/README.md) |
| COMPOSE_* 環境変数と優先順位を知りたい | compose-cli | [references/compose-cli/README.md](references/compose-cli/README.md) |
| ネットワークドライバー・ポート公開・iptables / nftables・IPv6 を設定したい | engine-network-storage | [references/engine-network-storage/README.md](references/engine-network-storage/README.md) |
| volume / bind mount / tmpfs / ストレージドライバー / containerd image store を選びたい | engine-network-storage | [references/engine-network-storage/README.md](references/engine-network-storage/README.md) |
| dockerd と daemon.json、proxy、live restore、リモートアクセスを設定したい | engine-daemon-logging | [references/engine-daemon-logging/README.md](references/engine-daemon-logging/README.md) |
| logging driver (json-file / local / syslog / fluentd / awslogs) を設定したい | engine-daemon-logging | [references/engine-daemon-logging/README.md](references/engine-daemon-logging/README.md) |
| リソース制限・restart policy・GPU・ランタイムメトリクスを設定したい | engine-containers-security | [references/engine-containers-security/README.md](references/engine-containers-security/README.md) |
| rootless・seccomp・AppArmor・userns-remap・デーモンソケット保護を知りたい | engine-containers-security | [references/engine-containers-security/README.md](references/engine-containers-security/README.md) |
| CLI の --filter / --format / completion / OpenTelemetry を使いたい | engine-containers-security | [references/engine-containers-security/README.md](references/engine-containers-security/README.md) |
| 典型的な使い方を知りたい (Dockerfile / Compose / GitHub Actions) | samples | [samples/README.md](samples/README.md) |
| インストール・CLI コマンドを知りたい | scripts | [scripts/README.md](scripts/README.md) |
