"""gen_machine.py の REST_ERRATA に eventarc / monitoring の validateOnly 訂正を足す（1 回だけ実行）。"""
import sys

p = sys.argv[1]
t = open(p).read()
anchor = "    ('cloudchannel', 'preview the review, but do not post it',\n"
assert t.count(anchor) == 1
assert "('eventarc', 'preview the review" not in t

COMMON = (
    "this is the wording of the `ReviewBookRequest` example in AIP-163 (https://google.aip.dev/163, aip-dev/google.aip.dev commit 8b98ffe), "
    "and these methods do not post or save reviews. AIP-163 describes the option as a way to "
    "\"validate, but not actually execute, a request\" and return the response the request would have returned; the API "
    "must still perform the permission checks and other validation of a live request, and the request "
    "must fail if the actual request would fail. With `validateOnly` set, the method validates the request without creating, "
    "updating or deleting the resource"
)

new = (
    "    # validateOnly の説明が AIP-163 の ReviewBookRequest の例文（preview the review）のまま。実際は検証のみで変更しない\n"
    f"    ('eventarc', 'preview the review, but do not post it',\n"
    f"     {('Corrected from the official docs (the Discovery text above is verbatim): the `validateOnly` descriptions say ' + chr(34) + 'Optional. If set, validate the request and preview the review, but do not post it.' + chr(34) + ' (the same comment is in google/cloud/eventarc/v1/eventarc.proto at googleapis commit dfce92d); ' + COMMON)!r}),\n"
    f"    ('monitoring', 'preview the review, but do not actually save it',\n"
    f"     {('Corrected from the official docs (the Discovery text above is verbatim): the `validateOnly` descriptions say ' + chr(34) + 'If set, validate the request and preview the review, but do not actually save it.' + chr(34) + '; ' + COMMON)!r}),\n"
)
open(p, 'w').write(t.replace(anchor, new + anchor, 1))
print('ok')
