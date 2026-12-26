#!/usr/bin/env python3
"""aws-* スキルごとの LICENSE.md の草案を作る（試行 PR の準備、2026-12-01）。
使い方: python3 -I make_license_draft.py <lic dir（$A/lic）> <api-models-aws dir> <out（$A/LICENSE.draft.md）> [--skills <root>]
--skills <root> を渡すと <root>/aws-*/LICENSE.md に {{SKILL}} を置き換えて書く（既存の LICENSE.md は上書きする）。
2026-12-01 改訂（ユーザー決定 6）: SAR JSON は使わない（4 節を「使っていない」に）。SAR の Markdown（docs、CC BY-SA）
と botocore（Apache-2.0、NOTICE を verbatim。現在の版は 1.45.8 で、1.45.7・1.44.15 のページも残る）を足した。botocore の LICENSE.txt は 3 節の Apache License 2.0 と
空白と末尾の "END OF TERMS AND CONDITIONS" 行だけが違う（diff -w で確認）ので、本文は 3 節の 1 回だけ載せる。
ライセンス本文は取得したファイルからそのまま写す（MIT-0 は github.com/aws/mit-0 の MIT-0、Apache-2.0 は
api-models-aws の LICENSE、NOTICE は api-models-aws の NOTICE）。{{SKILL}} はスキル名に置き換えて使う。"""
import sys, os
lic, models, out = sys.argv[1:4]
mit0 = open(os.path.join(lic, 'aws__mit-0__master__MIT-0'), encoding='utf-8').read().rstrip('\n')
apache = open(os.path.join(models, 'LICENSE'), encoding='utf-8').read().rstrip('\n')
notice = open(os.path.join(models, 'NOTICE'), encoding='utf-8').read().rstrip('\n')
bc_notice = open(os.path.join(lic, 'boto__botocore__1.45.8__NOTICE'), encoding='utf-8').read().rstrip('\n')
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md_ops import BOTOCORE_TAG_OBJ, BOTOCORE_COMMIT  # noqa: E402
PIN = '2db75858fb106a3570a7f936172e785c7b2f12c1'
PREV_PIN = 'b62fee37db08daa9e8155b8217b59c755bf40ea0'
PREV2_PIN = '5f67801665323ce243c208079783ed895324e99a'  # 内容差分の無いサービスのページはこの pin のまま
T = f"""# License and attribution ({{{{SKILL}}}})

This skill combines material from several sources under different terms. Each page names its source in the
`source:` frontmatter and in the `- Source:` lines under `## Notes`, with the retrieval date or the pinned commit.

## 1. AWS documentation text: CC BY-SA 4.0

Pages whose source is a `docs.aws.amazon.com` URL contain text adapted from the AWS documentation. This includes
the Service Authorization Reference (https://docs.aws.amazon.com/service-authorization/latest/reference/, read as its
Markdown twin `full.md`; each page names its retrieval date): the pages under `references/iam-actions/` (actions, descriptions,
access levels, resource types, ARN formats, condition keys and their types, and the operation-to-action mapping), the
"IAM actions" lines of the pages under `references/api/`, and the IAM prefixes of the service index.

- Attribution: Amazon Web Services, Inc. or its affiliates, AWS documentation, https://docs.aws.amazon.com/
  (the page URL and retrieval date are on each page).
- License: Creative Commons Attribution-ShareAlike 4.0 International, https://creativecommons.org/licenses/by-sa/4.0/
- Basis: the AWS Site Terms (https://aws.amazon.com/terms/, retrieved 2026-12-01) state: "The materials hosted on
  docs.aws.amazon.com are licensed as follows: documentation (e.g., user guides, developer guides, other
  publications) is licensed under CC-BY-SA-4.0, while any code therein is licensed under MIT-0."
- Changes: the text was excerpted, reorganized into per-topic pages, shortened, and converted to Markdown.
  Code that was changed for safety or correctness is preceded by an `Adapted (not in the official docs): ...` line
  and explained under `## Notes`.
- The adapted documentation text in this skill is licensed under CC BY-SA 4.0. AWS does not endorse this skill.

## 2. Code from the AWS documentation: MIT-0

Code blocks taken from `docs.aws.amazon.com` pages (for example the IAM policy examples on the
`references/iam-actions/` pages, each marked `Snippet taken from <URL>`) are licensed under MIT No Attribution
(Site Terms, above). The
license text, as published at https://github.com/aws/mit-0 (file `MIT-0`, retrieved 2026-12-01):

```text
{mit0}
```

## 3. Content generated from aws/api-models-aws: Apache-2.0

Pages under `references/api/` are generated from the Smithy models in https://github.com/aws/api-models-aws at the
commit named on each page, `{PIN}`, `{PREV_PIN}` or `{PREV2_PIN}`,
licensed under the Apache License, Version 2.0.

- Changes: the Smithy JSON AST was converted into Markdown tables; `smithy.api#documentation` HTML was converted to
  Markdown; examples and shape definitions are quoted verbatim with their line numbers. Each generated page says so
  under `## Notes` ("Generated from the Smithy JSON AST").
- A request line marked `Generated example (not in the official docs)` is built from the model's protocol and HTTP
  binding (method, URI, `X-Amz-Target`, or `Action` / `Version`) and contains no values.
- NOTICE file of aws/api-models-aws (verbatim):

```text
{notice}
```

- License text (the `LICENSE` file of aws/api-models-aws at that commit, verbatim):

```text
{apache}
```

## 4. boto3 method names from boto/botocore 1.45.8: Apache-2.0

The "boto3" lines of the pages under `references/api/` give, for each operation that appears in
`botocore/data/<client>/<version>/service-2.json` of https://github.com/boto/botocore at tag `1.45.8` (tag object
`{BOTOCORE_TAG_OBJ}`, commit `{BOTOCORE_COMMIT}`), the method name that botocore's `xform_name` makes from the
operation name. Pages whose source lines name botocore `1.45.7` use that tag instead (tag object
`e15e6d897a32b07eaad1bc46ad59e1cc2ede079a`, commit `a2a57e6d3e9d0e176424a80cb34ec8d8eb2239bd`), and pages that name
`1.44.15` use that tag (tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit
`ba3471b9469e977642d72aea8df476b4dd26b2d1`). botocore is licensed under the Apache License, Version 2.0 (its `LICENSE.txt` at that commit is the
license text in section 3; the two files differ only in whitespace and a final "END OF TERMS AND CONDITIONS" line).

- NOTICE file of boto/botocore at that commit (verbatim):

```text
{bc_notice}
```

## 5. Service Authorization Reference JSON: not used

The JSON files of the Service Authorization Reference for programmatic access state no license, so no name, value,
code block or link in this skill comes from them. They were read only for a local cross-check; where they list
entries that the documentation (section 1) does not, the affected pages give only the number of such entries under
`## Notes` ("Not published").
"""
open(out, 'w', encoding='utf-8').write(T)
print('wrote', out, 'lines', T.count('\n'))
if '--skills' in sys.argv:
    import glob
    root = sys.argv[sys.argv.index('--skills') + 1]
    n = 0
    for d in sorted(glob.glob(os.path.join(root, 'aws-*'))):
        if os.path.isdir(d):
            open(os.path.join(d, 'LICENSE.md'), 'w', encoding='utf-8').write(T.replace('{{SKILL}}', os.path.basename(d)))
            n += 1
    print('LICENSE.md written', n)

# 2026-12-02 追加（ユーザー決定 guides 3・言語 / boto3、decisions-guides.md）: 手書きガイドで GitHub / npm の Apache-2.0 の
# 出典を使うスキルだけ、共通の草案の後ろに章を足した「スキル別の草案」LICENSE.draft.<skill>.md を書く。共通の草案
# （1〜5 章）は変えない（機械生成 unit の LICENSE.md と main の LICENSE.md が草案と一致したままになるように）。
# ライセンス本文は 3 章と同じ Apache License 2.0（boto3 の LICENSE は空白、aws-cdk-lib の LICENSE は空白と APPENDIX
# だけが違う。diff -w で確認）なので再掲せず、NOTICE だけを取得したファイルから verbatim で載せる。
EXTRA = {
    'aws-sdk-python': """
## 6. boto3 user guide from boto/boto3 1.45.7: Apache-2.0

Pages whose `source:` is a `docs.aws.amazon.com/boto3/latest/guide/` URL are transcribed from the reStructuredText
source of that guide, `docs/source/guide/*.rst` in https://github.com/boto/boto3 at tag `1.45.7` (commit
`56c98f4d4d2b58384431b994961ebec242596796`), licensed under the Apache License, Version 2.0 (its `LICENSE` file at that
commit is the license text in section 3; the two files differ only in whitespace).

- Changes: the reStructuredText was converted to Markdown, excerpted and reorganized into per-topic pages. Code that
  was changed for safety or correctness is preceded by an `Adapted (not in the official docs): ...` line.
- NOTICE file of boto/boto3 at that commit (verbatim):

```text
{boto3_notice}
```
""",
    'aws-cdk': """
## 6. AWS CDK construct library READMEs from aws-cdk-lib 2.278.0: Apache-2.0

Pages under `references/` whose `source:` is a `docs.aws.amazon.com/cdk/api/v2/` module overview are transcribed from
the module READMEs in the jsii assembly (`.jsii.gz`) of the npm package `aws-cdk-lib` version `2.278.0` (tarball SHA-256
`a4617464cad788ebbbd58fcdc856f4391c28494d985ad6bad18dc7c501f3f6ec`; source https://github.com/aws/aws-cdk at tag
`v2.278.0`), licensed under the Apache License, Version 2.0 (the package's `LICENSE` file is the license text in
section 3; the two files differ only in whitespace and the license's APPENDIX).

- Changes: each README was excerpted, split into parts where it exceeds the page size, and placed under the page
  template headings. Code that was changed for safety or correctness is preceded by an
  `Adapted (not in the official docs): ...` line.
- NOTICE file of aws-cdk-lib 2.278.0 (verbatim):

```text
{cdk_notice}
```
""",
}
if '--extra' in sys.argv:
    vals = {
        'boto3_notice': open(os.path.join(lic, 'boto__boto3__1.45.7__NOTICE'), encoding='utf-8').read().rstrip('\n'),
        'cdk_notice': open(os.path.join(lic, 'aws-cdk-lib__2.278.0__NOTICE'), encoding='utf-8').read().rstrip('\n'),
    }
    for sk, ch in EXTRA.items():
        p = os.path.join(os.path.dirname(out), f'LICENSE.draft.{sk}.md')
        txt = T + ch.format(**vals)
        open(p, 'w', encoding='utf-8').write(txt)
        print('wrote', p, 'lines', txt.count('\n'))
