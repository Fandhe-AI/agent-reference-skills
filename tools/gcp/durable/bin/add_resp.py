"""gen_machine.py の REST_ERRATA に「Response 型の説明が Request と書かれている」訂正を足す（1 回だけ実行）。"""
import sys

p = sys.argv[1]
t = open(p).read()
anchor = "    ('cloudchannel', 'preview the review, but do not post it',\n"
assert t.count(anchor) == 1
assert 'ListSchemaRegistriesResponse' not in t

# (API, Discovery の説明（verbatim）, スキーマ名, それを応答型に持つメソッド)
ROWS = (
    ('managedkafka', 'Request for ListSchemaRegistries.', 'ListSchemaRegistriesResponse', 'managedkafka.projects.locations.schemaRegistries.list'),
    ('baremetalsolution', 'Request for getting all available OS images.', 'ListOSImagesResponse', 'baremetalsolution.projects.locations.osImages.list'),
    ('cloudbilling', 'Request message for `ListProjectBillingInfoResponse`.', 'ListProjectBillingInfoResponse', 'cloudbilling.billingAccounts.projects.list'),
    ('developerconnect', 'Request for response to listing InsightsConfigs.', 'ListInsightsConfigsResponse', 'developerconnect.projects.locations.insightsConfigs.list'),
)
lines = ["    # Response 型のスキーマ説明が Request と書かれている（Discovery の誤記）。応答型であることを Notes で訂正する\n"]
for api, desc, name, method in ROWS:
    note = (f'Corrected from the official docs (the Discovery text above is verbatim): the `{name}` schema is described as "{desc}", '
            f'but it is the response message of `{method}` (the method\'s `response` in the Discovery document), not a request')
    lines.append(f"    ({api!r}, '### `{name}`',\n     {note!r}),\n")
open(p, 'w').write(t.replace(anchor, ''.join(lines) + anchor, 1))
print('ok')
