"""REST_ERRATA に括弧崩れ 2 件（eventarc Enrollment.destination・connectors Settings.name）を足す（1 回だけ実行）。"""
p = '_/tools/gcp/gen_machine.py'
t = open(p, encoding='utf-8').read()
anchor = "    ('cloudchannel', 'preview the review, but do not post it',\n"
assert t.count(anchor) == 1
add = (
    "    # スキーマ説明のリソース名書式の括弧崩れ（閉じ括弧が `)`、閉じ括弧だけの残骸 `settings}`）。schema_fmt_scan.py で検出\n"
    "    ('eventarc', 'pipelines/{PIPELINE_ID)',\n"
    "     'Corrected from the official docs (the Discovery text above is verbatim): the `Enrollment.destination` description gives the format "
    "`projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID)`; the closing brace is `}` (the eventarc.v1 Discovery path pattern is "
    "`projects/[^/]+/locations/[^/]+/pipelines/[^/]+`), so the value has the form `projects/{PROJECT_ID}/locations/{region}/pipelines/{PIPELINE_ID}`'),\n"
    "    ('connectors', 'locations/global/settings}',\n"
    "     'Corrected from the official docs (the Discovery text above is verbatim): the `Settings.name` description and the `name` path parameter of "
    "`connectors.projects.locations.global.updateSettings` give the format `projects/{project}/locations/global/settings}`; the path pattern of `name` is "
    "`^projects/[^/]+/locations/global/settings$` (no trailing `}`), so the value has the form `projects/{project}/locations/global/settings`'),\n"
)
assert add not in t
t = t.replace(anchor, add + anchor, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
