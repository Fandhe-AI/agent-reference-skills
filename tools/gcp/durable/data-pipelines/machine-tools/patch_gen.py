import sys
p = sys.argv[1]; s = open(p, encoding='utf-8').read()
def rep(old, new, cnt=1):
    global s
    assert s.count(old) == cnt, (old[:80], s.count(old))
    s = s.replace(old, new)
rep("DATE = '2026-11-14'\n",
"DATE = '2026-11-14'\n"
"# gcloud の help（`gcloud meta generate-help-docs`）を取得した日。スキルごとに環境変数 GCP_HELP_DATE で渡す（既定は従来どおり DATE）。\n"
"# Discovery / IAM の取得日（DATE）とは別（gcp-data-pipelines は help を 2026-11-28 に取り直した）\n"
"HELP_DATE = os.environ.get('GCP_HELP_DATE', DATE)\n"
"assert re.fullmatch(r'\\d{4}-\\d{2}-\\d{2}', HELP_DATE), HELP_DATE\n")
# alpha / beta の deprecated を収集
rep("""            blocks = []
            for track, parts, fp in ents:
                text = open(fp, encoding='utf-8', errors='replace').read()
                full = 'gcloud ' + ('' if track == 'ga' else track + ' ') + ' '.join(parts) if parts != ('gcloud',) else 'gcloud'
                if track == 'ga':
                    blocks.append((full, f'### {full}\\n\\n' + fence(text)))
                else:
""", """            blocks = []
            for track, parts, fp in ents:
                text = open(fp, encoding='utf-8', errors='replace').read()
                full = 'gcloud ' + ('' if track == 'ga' else track + ' ') + ' '.join(parts) if parts != ('gcloud',) else 'gcloud'
                if track == 'ga':
                    blocks.append((full, f'### {full}\\n\\n' + fence(text)))
                else:
                    # alpha / beta は DESCRIPTION の前で切るため、DESCRIPTION 冒頭の (DEPRECATED) がページに残らない。その段落を Notes に引用する
                    _dd = re.search(r'^DESCRIPTION\\n +(?:\\([A-Z]+\\) )*\\(DEPRECATED\\) ', text, re.M)
                    if _dd:
                        DEP_PREVIEW[full] = ' '.join(text[_dd.end():].split('\\n\\n', 1)[0].split())
""")
rep("""                L += ['## Notes', '', f'- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI {GCLOUD_VER} (retrieved {DATE}). Release tracks on this page: {", ".join(tracks)}.',
""", """                _dp = [k for k, _ in pb if k in DEP_PREVIEW]
                L += ['## Notes', '', f'- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI {GCLOUD_VER} (retrieved {HELP_DATE}). Release tracks on this page: {", ".join(tracks)}.',
                      *([DEP_PREVIEW_HEAD + '; '.join(f'`{k}`: "{_md_lit(DEP_PREVIEW[k])}"' for k in _dp) + '. Do not start new work with them; use the command that the quote names, where it names one.'] if _dp else []),
                      *([f'- {GCLOUD_LIFE[g]}.'] if g in GCLOUD_LIFE else []),
""")
rep("# ---------------------------------------------------------------- gcloud\n",
"""# alpha / beta のコマンドのうち、help の DESCRIPTION が (DEPRECATED) で始まるもの（full → 冒頭の段落）。add_runnable.py の minex() は
# この Notes 行（DEP_PREVIEW_HEAD）に挙がったコマンドに最小の例を作らない
DEP_PREVIEW = {}
DEP_PREVIEW_HEAD = ('- Deprecated alpha / beta commands (the 593.0.0 help marks them `(DEPRECATED)` at the start of the DESCRIPTION, which this page '
                    'leaves out for alpha and beta commands; quoted verbatim): ')

def _md_lit(q):
    \"\"\"help の原文を Markdown の本文に置くとき、記号（バッククォート・強調・角括弧）を文字として残す。\"\"\"
    for a in ('\\\\', '`', '*', '_', '[', ']'):
        q = q.replace(a, '\\\\' + a)
    return q

# ---------------------------------------------------------------- gcloud
""")
# lifecycle（SCHEMA_INTRO の直前）
rep("# Discovery に別版の型の写しがある API の、スキーマページ冒頭の説明（#1258 の Codex P1）\n",
"""# lifecycle.json（gcp-services-index の Lifecycle と同じ出典）にある一部の機能・版の告知。原文の引用と URL は lifecycle.json から取り、
# サービス全体の終了と読まれないよう範囲を文頭に置く（gcp-data-pipelines、2026-11-28 の main 判断）。引用は生成のたびに lifecycle.json と照合する
LIFE = {x['svc']: x for x in json.load(open(os.path.join(DATA, 'lifecycle.json'), encoding='utf-8'))}

def _life_src(x):
    return x['url'].removesuffix('.md.txt') + f' (retrieved {x["retrieved"]})'

def _life_q(svc, *parts):
    x = LIFE[svc]; hay = (x['quote'] + ' ' + x['notes']).replace('**', '')
    for q in parts: assert q in hay, (svc, q)
    return x

_CMP_Q1 = "On September 15, 2026 , all Managed Airflow (Legacy Gen 1) environments will reach their planned end of life, and you won't be able to use them."
_CMP_Q2 = ("On September 15, 2026 , versions 2.0.x of Managed Airflow (Gen 2) will reach their planned end of life, and you won't be able to use them. "
           "Versions 2.1.x and later aren't affected by this change.")
_CMP = _life_q('composer', _CMP_Q1, _CMP_Q2)
COMPOSER_LIFE = ('Lifecycle (Managed Airflow (Legacy Gen 1) environments and Managed Airflow (Gen 2) 2.0.x environments only, not the whole service): '
                 f'the Managed Service for Apache Airflow documentation says "{_CMP_Q1}" and "{_CMP_Q2}" ({_life_src(_CMP)}; the page still uses the future tense '
                 'after that date, and no later statement was found). Managed Airflow (Gen 3) and Managed Airflow (Gen 2) 2.1.x and later are not affected; '
                 f'the successor is {_CMP["successor"]}')
_DST = _life_q('datastream', 'The v1alpha1 version will be deprecated by the end of 2022.')
DATASTREAM_LIFE = ('Deprecated version (the `v1alpha1` Discovery document only; `v1` is generally available): the Datastream documentation says '
                   f'"{_DST["quote"]}" ({_life_src(_DST)}); it gives no shutdown date. The `v1alpha1` methods and types are listed because the pinned '
                   'Discovery document is still published; use `v1`')
REST_ERRATA += [('composer', re.compile(r'\\A'), COMPOSER_LIFE), ('datastream', re.compile(r'\\bv1alpha1\\b'), DATASTREAM_LIFE)]
# gcloud のグループの全ページの Notes に出す lifecycle の行
GCLOUD_LIFE = {'composer': COMPOSER_LIFE}

# Discovery に別版の型の写しがある API の、スキーマページ冒頭の説明（#1258 の Codex P1）
""")
open(p, 'w', encoding='utf-8').write(s)
print('ok')
