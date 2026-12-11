"""CLAUDE.md に gcp-messaging-workflows の収録を反映する（1 回だけ実行）。"""
p = 'CLAUDE.md'
t = open(p, encoding='utf-8').read()
R = [
    ('## Current Skills (168)', '## Current Skills (169)'),
    ('gcp-load-balancing, gcp-networking,', 'gcp-load-balancing, gcp-messaging-workflows, gcp-networking,'),
    ('残り（messaging-workflows 等）と波 3 は未収録で、',
     '続いて `gcp-messaging-workflows`（Pub/Sub（publish・push / pull / export subscription・import topic・SMT・schema・exactly-once・'
     'dead letter・replay）・Pub/Sub Lite・Eventarc（Standard / Advanced）・Workflows（構文・コネクタ・callback・エラー処理）・'
     'Managed Service for Apache Kafka（Kafka Connect・Schema Registry を含む）。22 カテゴリの手書きガイドと gcloud 4 グループ'
     '（`pubsub` / `eventarc` / `workflows` / `managed-kafka`）・REST 6 API・IAM 5 サービスの機械生成。分割 PR #1095・#1097・#1100・'
     '#1106〜#1116 の 14 本 + 最終 PR）を収録済み。Pub/Sub Lite は 2024-09-24 以降の新規作成不可・2027-01-31 停止の告知を '
     'gcloud `pubsub lite-*`・REST・スキーマ・IAM の各生成ページの Notes に出す。Eventarc Advanced の publish に使う '
     '`eventarcpublishing.googleapis.com` は Discovery document が無く REST ページを持たない。`gcloud orchestration-pipelines`'
     '（Composer 上の Orchestration Pipelines、beta 専用）は `gcp-data-pipelines` の担当。Discovery の説明に残る AIP-163 の例文'
     '（`validateOnly` の「preview the review」）や、Response 型を「Request for ...」と書く誤記は REST_ERRATA で Notes に訂正する'
     '（収録済みの monitoring・baremetalsolution・cloudbilling は生成修正の反映 PR で直す）。'
     '`gcloud pubsub lite-subscriptions subscribe` / `lite-topics publish` は gcloud の Python に grpcio と `setuptools<81` が要る'
     '（81 以降は `pkg_resources` が無く読み込めない）ため、実行例は専用 venv を `CLOUDSDK_PYTHON` に指定する。'
     '残り（devops・iac・bigquery 等）と波 3 は未収録で、'),
]
for old, new in R:
    assert t.count(old) == 1, old
    t = t.replace(old, new, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
