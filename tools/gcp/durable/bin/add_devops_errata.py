"""REST_ERRATA に devops の書式の誤記 2 件（cloudbuild gitRepositoryLink 単数形・artifactregistry repository 単数形）を足す（1 回だけ実行）。"""
p = '_/tools/gcp/gen_machine.py'
t = open(p, encoding='utf-8').read()
anchor = "    ('cloudchannel', 'preview the review, but do not post it',\n"
assert t.count(anchor) == 1
add = (
    "    # devops のスキーマ説明のコレクション名の単数形（schema_fmt_scan.py で検出）\n"
    "    ('cloudbuild', '/connections/*/gitRepositoryLink/*',\n"
    "     'Corrected from the official docs (the Discovery text above is verbatim): the `DeveloperConnectConfig.gitRepositoryLink` and "
    "`GitSourceRepository.developerConnect` descriptions give the format `projects/*/locations/*/connections/*/gitRepositoryLink/*`; the collection is "
    "`gitRepositoryLinks` (the developerconnect.v1 Discovery path pattern is `projects/[^/]+/locations/[^/]+/connections/[^/]+/gitRepositoryLinks/[^/]+`), "
    "so the value has the form `projects/*/locations/*/connections/*/gitRepositoryLinks/*`'),\n"
    "    ('artifactregistry', '/repository//pythonPackages/',\n"
    "     'Corrected from the official docs (the Discovery text above is verbatim): the `PythonPackage.name` description gives the format "
    "`projects//locations//repository//pythonPackages/` (placeholders dropped, see below); the collection is `repositories`, as in the example of the same "
    "description and the artifactregistry.v1 Discovery path pattern `projects/[^/]+/locations/[^/]+/repositories/[^/]+/pythonPackages/[^/]+`'),\n"
)
assert add not in t
t = t.replace(anchor, add + anchor, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
