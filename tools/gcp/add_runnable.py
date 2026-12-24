#!/usr/bin/env python3
"""gcloud ページの GA ヘルプ EXAMPLES のうち、折り返しでトークンが分断された例・未クォートの $VAR を含む例に、
実行可能な Adapted 版（行結合・変数クォート）を GA テキストブロック直後に追加する。冪等。
使い方: add_runnable.py <file.md>...  （--check で変更対象の一覧のみ）"""
import json, re, sys

MARK = 'Adapted (not in the official docs): runnable form of the example'
# narrow モード（GCP_REFLECT_NARROW=1）: 他の gcp-* スキルへの反映用に、書き換えを次の 4 つだけに絞る（2026-11-27 のユーザー判断。
# --project の付与・ID のプレースホルダー化は PR ごとに新しい型の指摘が出て収束しなかった）。
#   1. IAM の例の principal（PRINCIPAL_EMAIL 等）と、その他の実在ドメインのメールアドレス・ドメイン（example.com）
#   2. IAM ロール一覧に無いロール ID（ROLE_ID）
#   3. set-iam-policy の例を外し、Notes の Removed 行で同じグループの IAM コマンドと公式ガイドを案内する（代わりの読み取り例は足さない）
#   4. フラグ説明の `--clear-labels` 定型例に SYNOPSIS の必須部分を足す（#1268 r1。--project も ID のプレースホルダーも足さない）
# runnable form の新設・行の結合・help と同一の runnable form の削除・Deprecated の Notes などは行わない。既定（未設定）の動作は変えない
# （gcp-agent-platform の再生成は既定のまま使う）。
import os as _os_mode
NARROW = _os_mode.environ.get('GCP_REFLECT_NARROW') == '1'
MIDBS = re.compile(r'\s*\\\s+(?=\S)')

# 収録済み main（gcp-foundation / gcp-networking の再生成 PR をレビューで直した版）に合わせた、ブロック単位の書き換えモード。
#   default   : 従来どおり（変更系の例に --project=PROJECT_ID・ID のプレースホルダー・SYNOPSIS 必須の属性を足す）
#   noproj    : --project=PROJECT_ID を足さない（作用先を --project 以外で決めるコマンド。ID のプレースホルダー等は default と同じ）
#   norewrite : 変更系・事前確認の例を help のまま残す（--project・ID・属性のどれも足さない。IAM の例は noproj と同じ）
#               ただしグループ指定（末尾 `*`）の変更系の例は対象の保護を外さず、default（作用先が組織のグループは noproj）として扱う
# 表は block_modes.json（derive_block_modes.py が main の同ページと突き合わせて作る）。キーは track を除いた見出し、末尾 `*` は前方一致（グループ単位）。
# 環境変数 GCP_BLOCK_MODE_ALL=<mode> は表を使わず全ブロックにそのモードを当てる（derive_block_modes.py が表を作るために使う）
import os as _os_bm
try:
    BLOCK_MODES = json.load(open(_os_bm.path.join(_os_bm.path.dirname(_os_bm.path.abspath(__file__)), 'block_modes.json')))
except (OSError, ValueError) as e:
    # 表が無いまま進むと、noproj / norewrite のグループに --project を足すなど、収録済み main と違う例が黙って出る
    raise SystemExit(f'block_modes.json を読めない: {e}')


_ORG_SCOPED_GROUP = re.compile(r'gcloud network-security (?:org-address-groups|security-profile-groups|security-profiles|operations)\b')


_PROJECT_SCOPED_GROUP = re.compile(r'gcloud (?:network-security (?:address-groups|intercept-deployments|intercept-endpoint-groups|mirroring-deployments|'
                                   r'mirroring-endpoint-groups)|network-connectivity transports|network-management vpc-flow-logs-configs)\b')


def _block_mode(full):
    env = _os_bm.environ.get('GCP_BLOCK_MODE_ALL')
    if env:
        return env
    # full は見出しのコマンド（`gcloud iam workforce-pools set-iam-policy`）か、位置引数・フラグの続く例のコマンド行。後者でも前方一致で引ける
    key = ' '.join(w for w in (full or '').split() if w not in ('alpha', 'beta'))
    best = ''
    for k in BLOCK_MODES:
        b = k[:-1] if k.endswith('*') else k
        if (key == b or key.startswith(b + ' ') or (k.endswith('*') and key.startswith(b))) and len(b) > len(best.rstrip('*')):
            best = k
    mode = BLOCK_MODES[best] if best else 'default'
    if mode == 'noproj' and _PROJECT_SCOPED_GROUP.match(key):
        rest = key[len(best[:-1]):].split()
        if rest and _mutating(rest[0]):
            return 'default'  # 作用先がプロジェクトのグループは、変更系の例の --project を外さない
    if mode == 'norewrite' and best.endswith('*'):
        # norewrite のグループでも、変更系の例は対象の保護（プロジェクトと ID の明示）を外さない。help の原文のままだと、コピーして実行したときに
        # core/project の同名リソースを変更・削除し得る。作用先が組織のグループは --project を足さない（noproj）
        rest = key[len(best[:-1]):].split()
        if rest and _mutating(rest[0]):
            return 'noproj' if _ORG_SCOPED_GROUP.match(key) else 'default'
    return mode


def quote_wrapped_examples(ex):
    """EXAMPLES 節の例のうち、引用符の中で `\\` 無しに改行された例（`--log-filter='... AND` + 次の行の `timestamp...'`）の、結合した形の集合。
    help 本文の結合規則（_join_midtoken / _join_json_strings）はこの折り返しを直さず、help の例は改行を含んだままになる。
    parse_examples() が結合した形は runnable form と同じになるが、help 側は同じ例ではないため、runnable form を「help の例と同じ」として外してはいけない
    （2026-12 の全再生成の計測で、run logs read / logging copy 等 17 ページの runnable form が消える後退の原因）。"""
    out, cur, inq = set(), None, None
    wrapped = False
    for raw in ex.split('\n'):
        line = raw.strip()
        if cur is None:
            if not line.startswith('$ '):
                continue
            cur, inq, wrapped = '', None, False
            line = line[2:]
        if MIDBS.search(line):  # 行中の `\` + 空白（`configs \        create`）も help に残る折り返し
            wrapped = True
        text = MIDBS.sub(' ', line)
        cont = text.endswith('\\')
        if cont:
            body = text[:-1]
            text = body.rstrip() if (body.endswith(' ') or body == '') else body
            sep = ' ' if (body.endswith(' ') or body == '') else ''
        for ch in text:
            if inq:
                if ch == inq:
                    inq = None
            elif ch in "'\"":
                inq = ch
        cur += text
        if cont:
            cur += sep
            continue
        if inq and "'''" in cur:
            cur += '\n'
            continue
        if inq:
            wrapped = True
            cur += ' '
            continue
        if wrapped:
            out.add(' '.join(cur.split()))
        cur = None
    return out


def parse_examples(ex):
    """EXAMPLES 節から `$ ` で始まるコマンドを論理行に結合して返す（分断判定つき）。"""
    out, cur, broken, inq = [], None, False, None
    _all = ex.split('\n')
    for _n, raw in enumerate(_all):
        line = raw.strip()
        if cur is None:
            if line.startswith('$ '):
                cur, broken, inq = '', False, None
                line = line[2:]
            else:
                continue
        # quote state tracking over this line
        text = line
        if MIDBS.search(text):  # 行中の `\` + 空白は help の折り返しで改行が失われたもの
            text = MIDBS.sub(' ', text)
            broken = True
        cont = False
        if text.endswith('\\'):
            cont = True
            body = text[:-1]
            if body.endswith(' ') or body == '':
                sep = ' '
            elif (not inq and _n + 1 < len(_all) and _all[_n + 1].strip().startswith('--') and not body.endswith(('=', '-'))
                  and not re.search(r'["\']', body[-1:])):
                sep = ' '  # `...com\` の次の行が別のフラグ（`--project=...`）のとき、引数の途中の折り返しではない（結合しない）
                broken = True
            else:
                sep = ''
                broken = True
            text = body.rstrip() if sep == ' ' else body
        for ch in text:
            if inq:
                if ch == inq:
                    inq = None
            elif ch in "'\"":
                inq = ch
        cur += text
        if cont:
            cur += sep
            continue
        if inq and "'''" in cur:  # --config=''' ... ''' は改行を値に含める意図的な複数行（help の折り返しではない）
            cur += '\n'
            continue
        if inq:  # quote spans lines without backslash
            broken = True
            cur += ' '
            continue
        out.append((cur.strip(), broken))
        cur = None
    if cur:
        out.append((cur.strip(), broken))
    return out


def tokens(cmd):
    toks, cur, q = [], '', None
    for ch in cmd:
        if q:
            cur += ch
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
            cur += ch
        elif ch.isspace():
            if cur:
                toks.append(cur)
                cur = ''
        else:
            cur += ch
    if cur:
        toks.append(cur)
    return toks


VAR = re.compile(r'\$([A-Z_][A-Z0-9_]*)')


def quote_tok(t):
    if '$' not in t or "'" in t or '"' in t or not VAR.search(t):
        return t
    if t.startswith('--') and '=' in t:
        k, v = t.split('=', 1)
        return f'{k}="{VAR.sub(r"${\1}", v)}"'
    return '"' + VAR.sub(r'${\1}', t) + '"'


def render(cmd):
    toks = [quote_tok(t) for t in tokens(cmd)]
    lines, cur = [], []
    for t in toks:
        if t.startswith('--') and cur:
            lines.append(' '.join(cur))
            cur = [t]
        else:
            cur.append(t)
    if cur:
        lines.append(' '.join(cur))
    return (' \\\n    ').join(lines)


# 上流 gcloud help の例の誤り（SYNOPSIS / フラグ定義と食い違うもの）。runnable 版でだけ直し、Notes に明記する。
# (正規表現, 置換, Notes に書く説明)
FIXES = [
    (re.compile(r"--database=\(default\)"), "--database='(default)'",
     "the examples pass `--database=(default)` unquoted; in bash and sh the parentheses are shell syntax, so the command fails with a syntax error before gcloud runs. The runnable form quotes the value: `--database='(default)'`"),
    (re.compile(r'<([a-z][a-z0-9_-]*)>'), lambda m: m.group(1).upper().replace('-', '_'),
     'angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; the runnable form writes them as upper-case placeholders (`SERVICE_NAME`)'),
    (re.compile(r'\[(--[a-z0-9_-]+=[^\]\s]+)\]'), r'\1',
     'optional flags shown in square brackets in the example are written without the brackets'),
    (re.compile(r'--page_size='), '--page-size=',
     '`--page_size` in the example is corrected to `--page-size`, the flag defined in the SYNOPSIS'),
    (re.compile(r'--use="ENCRYPTION"'), '--use=encryption',
     '`--use="ENCRYPTION"` is corrected to `--use=encryption` (the flag accepts lowercase values)'),
    (re.compile(r'\bmy-workload-identity-pool-provider\b'), 'my-provider',
     'the provider ID `my-workload-identity-pool-provider` (34 characters) exceeds the 4-32 character limit of a provider ID, so the runnable form uses `my-provider`'),
    (re.compile(r'\btagkeys/(?=\d)'), 'tagKeys/',
     '`tagkeys/...` in the example is corrected to `tagKeys/...`, the TagKey resource name format (`tagKeys/{numeric_id}`)'),
    (re.compile(r'\btagValue/(?=\d)'), 'tagValues/',
     '`tagValue/...` in the example is corrected to `tagValues/...`, the TagValue resource name format (`tagValues/{numeric_id}`) required by the flags'),
    (re.compile(r'(?<=[A-Za-z0-9])--(?=[a-z][a-z0-9-]*=)'), ' --',
     'the help wraps a line between a flag value and the next flag with a bare backslash, which drops the space; the runnable form restores the space before the next flag'),
    (re.compile(r'(\.(?:date|list)\((?:show=)?)"([^"]*)"\)'), r"\1'\2')",
     'a double-quoted argument inside the double-quoted `--format` / `--filter` value (for example `date("%Y-%m-%d")`) ends the shell quoting early, so the runnable form uses single quotes inside'),
    (re.compile(r'--spec="RSA_(\d+)"'), r'--spec=rsa-\1',
     '`--spec="RSA_4096"` is corrected to `--spec=rsa-4096` (the flag accepts lowercase, hyphenated values)'),
    (re.compile(r"=`([^`']*)`"), r"='\1'",
     'the example wraps flag values in backticks (for example `` --instance=`my-instance` ``), which the shell runs as command substitutions; the runnable form passes the values in single quotes'),
    (re.compile(r'--automated-backup-retention_period='), '--automated-backup-retention-period=',
     '`--automated-backup-retention_period` in the example is corrected to `--automated-backup-retention-period`, the flag defined in the SYNOPSIS (gcloud 593.0.0 rejects the underscore spelling as an unrecognized argument)'),
    (re.compile(r'--backup_collection='), '--backup-collection=',
     '`--backup_collection` in the example is corrected to `--backup-collection`, the flag defined in the SYNOPSIS (gcloud 593.0.0 rejects the underscore spelling as an unrecognized argument)'),
]
# ファイル名の正規表現に一致するページにだけ適用する runnable 版の修正。(ファイル名正規表現, 正規表現, 置換, 説明)
FILE_FIXES = [
    (re.compile(r'^topic-escaping\.md$'), re.compile(r'--metadata (\^:\^\S+)'), r"--metadata '\1'",
     'the text says the value of `key1` is `"value1"` including the double quotes, but the shell removes unprotected double quotes; the runnable form single-quotes the whole `--metadata` argument so the quotes reach gcloud'),
    (re.compile(r'-saml\.md$'), re.compile(r'google\.subject=assertion\.sub(?=[",])'), 'google.subject=assertion.subject',
     'the SAML example maps `google.subject=assertion.sub`, which is the OIDC claim form; in a SAML assertion the NameID is '
     '`assertion.subject`, so the runnable form uses `google.subject=assertion.subject`'),
    (re.compile(r'^resource-manager-tags-values\.md$'), re.compile(r'values update 465/env/dev'), 'values update 456/env/dev',
     'the update example says organization `456` but passes `465/env/dev`; the runnable form uses `456/env/dev`'),
    (re.compile(r'-x509\.md$'), re.compile(r'google\.subject=assertion\.sub(?=[",])'), 'google.subject=assertion.subject.dn.cn',
     'the X.509 example maps `google.subject=assertion.sub`, which is the OIDC claim form; X.509 mappings use certificate '
     'attributes, so the runnable form uses `google.subject=assertion.subject.dn.cn` (the default mapping for X.509 providers)'),
    (re.compile(r'^emulators-firestore\.md$'), re.compile(r'--host-port=0\.0\.0\.0:8080'), '--host-port=localhost:8080',
     'the `--host-port=0.0.0.0:8080` example exposes the unauthenticated emulator on every network interface; the runnable form binds to `localhost:8080` (bind to `0.0.0.0` only on an isolated network or behind a firewall)'),
    (re.compile(r'^emulators-firestore\.md$'), re.compile(r'<path/to/file>'), 'PATH_TO_FILE',
     'the `<path/to/file>` and `<path/to/directory>` placeholders are bash redirections when pasted; the runnable form writes them as `PATH_TO_FILE` / `PATH_TO_DIRECTORY`'),
    (re.compile(r'^emulators-firestore\.md$'), re.compile(r'<path/to/directory>'), 'PATH_TO_DIRECTORY',
     'the `<path/to/file>` and `<path/to/directory>` placeholders are bash redirections when pasted; the runnable form writes them as `PATH_TO_FILE` / `PATH_TO_DIRECTORY`'),
    (re.compile(r'^emulators-firestore\.md$'), re.compile(r'--edition=edition\b'), '--edition=enterprise',
     'the `--edition=edition` example passes a placeholder that is not an accepted value (`EDITION must be one of: standard, enterprise`); the runnable form uses `--edition=enterprise`'),
    (re.compile(r'^components-repositories\.md$'), re.compile(r'http://repo\.location\.com'), 'https://REPOSITORY_URL',
     'the example registers a component repository over plain HTTP; components are code that `gcloud components install` / `update` runs, so the runnable form uses an HTTPS placeholder (add only repositories you trust)'),
    (re.compile(r'^cloud-shell-scp\.md$'), re.compile(r'^gcloud cloud-shell scp (?=cloudshell:~/REMOTE-DIR)'), 'gcloud cloud-shell scp --recurse ',
     'the example copies the directory `~/REMOTE-DIR`, which `gcloud cloud-shell scp` copies only with `--recurse` ("Upload directories recursively"); the runnable form adds `--recurse`'),
    (re.compile(r'^storage-rm\.md$'), re.compile(r'^gcloud storage rm -recursive gs://my-bucket/\*\.txt$'), "gcloud storage rm 'gs://my-bucket/*.txt'",
     'the example that deletes only the top-level text files is written `gcloud storage rm -recursive gs://my-bucket/*.txt`; `-recursive` is not a valid flag and recursion contradicts the description, so the runnable form drops it and single-quotes the wildcard so the local shell does not expand it'),
    (re.compile(r'^backup-dr-backup-plan-associations\.md$'), re.compile(r'--resource=sample-resource-uri$'),
     '--resource=sample-resource-uri --resource-type=compute.googleapis.com/Instance',
     'the create example omits `--resource-type`, which the SYNOPSIS and REQUIRED FLAGS list as required; the runnable form adds `--resource-type=compute.googleapis.com/Instance` (a Compute Engine instance; replace `sample-resource-uri` with that instance\'s resource name, or use `file.googleapis.com/Instance` and so on for other resource types)'),
    (re.compile(r'^backup-dr-backup-plans\.md$'), re.compile(r'--backup-rules-fom-file <FILE_PATH>'), '--backup-rules-from-file=FILE_PATH',
     'the example that overrides backup rules from a file passes `--backup-rules-fom-file <FILE_PATH>`; the flag is `--backup-rules-from-file` (SYNOPSIS and FLAGS), and `<FILE_PATH>` is a shell redirection when pasted, so the runnable form uses `--backup-rules-from-file=FILE_PATH`'),
    (re.compile(r'^backup-dr-backups-restore\.md$'), re.compile(r'^(gcloud backup-dr backups restore compute .*) --<target-properties>$'),
     r'\1 --name=sample-restored-vm --target-project=sample-project --target-zone=us-central1-a',
     'the restore examples end with `--<target-properties>`, which is not a flag, and omit flags the SYNOPSIS and REQUIRED FLAGS mark as required; the runnable forms pass `--name`, `--target-project` and `--target-zone` (compute) or `--target-zone` (disk; `--target-region` is the mutually exclusive alternative) with example values'),
    (re.compile(r'^backup-dr-backups-restore\.md$'), re.compile(r'^(gcloud backup-dr backups restore disk .*) --<target-properties>$'),
     r'\1 --name=sample-restored-disk --target-project=sample-project --target-zone=us-central1-a',
     'the restore examples end with `--<target-properties>`, which is not a flag, and omit flags the SYNOPSIS and REQUIRED FLAGS mark as required; the runnable forms pass `--name`, `--target-project` and `--target-zone` (compute) or `--target-zone` (disk; `--target-region` is the mutually exclusive alternative) with example values'),
    (re.compile(r'^storage-rsync\.md$'), re.compile(r'(--recursive) - (?=--delete-unmatched-destination-objects)'), r'\1 ',
     'the `rsync dir1 dir2` example has a stray `-` argument before `--delete-unmatched-destination-objects`; the runnable form removes it'),
    # python37 は runtime-support で 2025-01-30 decommission。1st gen の Firestore トリガー例なので 1st gen 対応の最新 python312 にする
    (re.compile(r'^functions-deploy\.md$'), re.compile(r'^gcloud functions deploy my_function (?=--runtime=python37 --trigger-event=providers/cloud\.firestore/)'),
     'gcloud functions deploy my_function --no-gen2 ',
     'the Firestore `--trigger-event` example is a 1st gen trigger but does not pass `--no-gen2`, so it depends on the `functions/gen2` property; the runnable form adds `--no-gen2` so it always deploys a 1st gen function'),
    (re.compile(r'^functions-deploy\.md$'), re.compile(r'--runtime=python37\b'), '--runtime=python312',
     'the example uses `--runtime=python37`; the runtime-support page lists Python 3.7 as decommissioned on 2025-01-30, so the runnable form uses `python312`, the newest Python runtime the page lists for 1st gen (the Firestore `--trigger-event` example is a 1st gen trigger)'),
    (re.compile(r'^functions-deploy\.md$'), re.compile(r'--trigger-resource=projects/project_id/(databases/\(default\)/documents/messages/\{pushId\})'),
     r"--trigger-resource='projects/PROJECT_ID/\1'",
     'the `--trigger-resource` value contains `(default)`, which bash parses as a subshell and rejects unquoted; the runnable form single-quotes the value and writes the project as the `PROJECT_ID` placeholder'),
    # 以下 4 件は gcloud 593.0.0 で実行して確認（unrecognized arguments / platform エラー / 非推奨警告）
    (re.compile(r'^storage-batch-operations\.md$'), re.compile(r'jobs (cancel|delete) my-job --location=us-central1'),
     r'jobs \1 projects/my-project/locations/us-central1/jobs/my-job',
     'the `cancel` and `delete` examples pass `my-job --location=us-central1`, but these commands have no `--location` flag (gcloud 593.0.0 rejects it as an unrecognized argument; the location is taken from a fully specified name and defaults to `global`); the runnable form uses the fully specified name `projects/my-project/locations/us-central1/jobs/my-job`'),
    (re.compile(r'^storage-diagnose\.md$'), re.compile(r'--no-of-objects=(\d+)'), r'--object-count=\1',
     'the example passes `--no-of-objects=10`, which is not a flag (gcloud 593.0.0 rejects it as an unrecognized argument); the SYNOPSIS flag is `--object-count`'),
    # GKE 例はサービス名を省略（対話プロンプト前提）し --cluster-location も無い。プロンプト無効の環境でも通る形にする
    (re.compile(r'^run-deploy\.md$'), re.compile(r'^gcloud run deploy (--image=us-docker\.pkg\.dev/project/image) --cluster=my-cluster$'),
     r'gcloud run deploy my-service \1 --platform=gke --cluster=my-cluster --cluster-location=us-central1-a',
     'the Cloud Run on GKE example passes `--cluster` without `--platform=gke`; gcloud 593.0.0 rejects it with "The `--cluster` flag is not supported on the fully managed version of Cloud Run. Specify `--platform gke`", so the runnable form adds `--platform=gke`; '
     'it also adds `--cluster-location=us-central1-a` (without it and with prompts disabled, gcloud 593.0.0 stops with "You must specify a cluster in a given location") '
     'and the service name `my-service` (the example omits the name so that gcloud prompts for one, which fails in a non-interactive shell); '
     '`--platform`, `--cluster` and `--cluster-location` are not listed in this help\'s SYNOPSIS, but gcloud 593.0.0 accepts them'),
    # netapp volumes create の help 例は --location も netapp/location プロパティも無いと失敗する（SYNOPSIS は VOLUME : --location）。scripts と同じ us-central1 を補う
    (re.compile(r'^netapp-volumes-create\.md$'), re.compile(r'^gcloud netapp volumes create NAME (--capacity=1024 --protocols=smb)'), r'gcloud netapp volumes create NAME --location=us-central1 \1',
     'the SMB `volumes create` help example has no `--location`; the volume resource takes its location from a fully specified name, `--location` or the `netapp/location` property (no default), so the runnable form adds `--location=us-central1`'),
    # Anywhere Cache の TTL は twin（storage/docs/anywhere-cache）で 24 時間〜7 日。help 例の 6h は範囲外なので最小値 24h にする
    (re.compile(r'^storage-buckets-anywhere-caches\.md$'), re.compile(r'--ttl=6h\b'), '--ttl=24h',
     'the help examples use `--ttl=6h`, but the Anywhere Cache page (https://docs.cloud.google.com/storage/docs/anywhere-cache) says the TTL can be set between 24 hours and 7 days, so the runnable form uses `--ttl=24h`, the documented minimum and default'),
    (re.compile(r'^storage-buckets-anywhere-caches\.md$'), re.compile(r" --admission-policy='ADMIT_ON_SECOND_MISS'"), '',
     "the examples pass `--admission-policy='ADMIT_ON_SECOND_MISS'`; the flag is hidden (absent from the SYNOPSIS) and gcloud 593.0.0 warns that the `ADMIT_ON_SECOND_MISS` choice is deprecated and mapped to `ADMIT_ON_FIRST_MISS`, so the runnable form omits it"),
]
# 2026-11 の実行監査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した例の訂正。ページ固有の置換は汎用 FIXES より先に当たる
_BDR_RULE = {  # 同じ help の "Backup Rule Examples" の 1・2 番（3 番の weekly は days-of-week の引用符が解析で失敗するので使わない）
    'HOURLY': 'rule-id=sample-hourly-rule,retention-days=30,recurrence=HOURLY,hourly-frequency=6,time-zone=UTC,backup-window-start=10,backup-window-end=20',
    'DAILY': 'rule-id=sample-daily-rule,retention-days=7,recurrence=DAILY,backup-window-start=1,backup-window-end=14',
}
_BDR_PLANS_WHY = (
    'the `create` and `update` examples pass the placeholders `<BACKUP-VAULT>` and `<BACKUP-RULE>` (shell redirections when pasted) and the resource types '
    '`compute.<UNIVERSE_DOMAIN>/Instance` / `file.<UNIVERSE_DOMAIN>/Instance`; the runnable forms use `compute.googleapis.com/Instance` / '
    '`file.googleapis.com/Instance` (the default universe domain), the backup vault `projects/sample-project/locations/us-central1/backupVaults/sample-vault` '
    'and the rules from "Backup Rule Examples" in the same help (`sample-hourly-rule`, plus `sample-daily-rule` where a second rule is needed and for the Filestore plan)')
_LUSTRE_OPS_WHY = ('the examples give only the command, without the operation and `--location` that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); '
                   'the runnable forms pass the sample operation `my-operation` (`list` takes no operation) and the zone `us-central1-a` used by the other Lustre examples')
_LUSTRE_DP_WHY = ('the examples give only the command, without the directory policy, `--instance` and `--location` that the SYNOPSIS requires, and `--directory-path` for `create` '
                  '(gcloud 593.0.0: "Must be specified"); the runnable forms pass the policy `my-policy` (`list` takes no policy), the instance `my-instance` and zone '
                  '`us-central1-a` used by the other Lustre examples, and `/lustre/testFolder`, the example path in the `--directory-path` description')
_RUN_NAME_WHY = ('the `<{ph}>` placeholder is a shell redirection when pasted into bash, and gcloud validates Cloud Run resource names and rejects upper-case ones such as '
                 '`{up}` ("Invalid resource name [{up}]. The name must use only lowercase alphanumeric characters and dashes"); the runnable form uses the sample name `{name}`')
_DOMAIN_MAPPINGS_WHY = (
    'the GA `domain-mappings` commands are for Cloud Run for Anthos (DESCRIPTION: "For domain mapping support with fully managed Cloud Run, use gcloud beta run '
    'domain-mappings"), and gcloud 593.0.0 refuses them on fully managed Cloud Run, the default platform ("This command group is in beta for fully managed Cloud Run; '
    'use `gcloud beta run domain-mappings`"); the runnable forms use `gcloud beta run domain-mappings` with `--region=us-central1`')
FILE_FIXES += [
    (re.compile(r'^backup-dr-backup-plans\.md$'), re.compile(r"--resource-type '(compute|file)\.<UNIVERSE_DOMAIN>/Instance'"), r'--resource-type=\1.googleapis.com/Instance', _BDR_PLANS_WHY),
    (re.compile(r'^backup-dr-backup-plans\.md$'), re.compile(r'--backup-vault <BACKUP-VAULT>'),
     '--backup-vault=projects/sample-project/locations/us-central1/backupVaults/sample-vault', _BDR_PLANS_WHY),
    # 2 本並びは異なる rule-id にする（同じ rule-id の重複は解析では検出されない）。--add-backup-rule に一致しないよう前を否定先読み
    (re.compile(r'^backup-dr-backup-plans\.md$'), re.compile(r'(?<![a-z-])--(add-|)backup-rule <BACKUP-RULE> --\1backup-rule <BACKUP-RULE>'),
     lambda m: f'--{m.group(1)}backup-rule={_BDR_RULE["HOURLY"]} --{m.group(1)}backup-rule={_BDR_RULE["DAILY"]}', _BDR_PLANS_WHY),
    (re.compile(r'^backup-dr-backup-plans\.md$'), re.compile(r'(?<=file\.googleapis\.com/Instance --backup-vault=)(\S+) --backup-rule <BACKUP-RULE>$'),
     lambda m: f'{m.group(1)} --backup-rule={_BDR_RULE["DAILY"]}', _BDR_PLANS_WHY),
    (re.compile(r'^storage-diagnose\.md$'), re.compile(r'--destination=<PATH>'), '--destination=DESTINATION_DIR',
     'the export example passes `--destination=<PATH>`, a shell redirection when pasted; the runnable form uses `--destination=DESTINATION_DIR`, which must be an existing '
     'directory although the flag description says "Destination file path" (gcloud 593.0.0 checks that the path is a directory and otherwise fails with "Invalid destination path")'),
    (re.compile(r'^storage-insights-inventory-reports\.md$'), re.compile(r'(?<= )/projects/'), 'projects/',
     'the examples that pass a fully specified name write it with a leading slash (`/projects/foo/...`); a fully specified name starts with `projects/`, and gcloud 593.0.0 '
     'rejects the slashed form in `delete`, `describe` and `details` with "Error parsing [report_config]" / "Error parsing [report_detail]", so the runnable forms drop the leading slash'),
    (re.compile(r'^storage-buckets-notifications\.md$'), re.compile(r'--custom-attributes=key1:value1,key2:value2'), '--custom-attributes=key1=value1,key2=value2',
     'the example passes `--custom-attributes=key1:value1,key2:value2`, but the flag takes `KEY=VALUE` pairs (SYNOPSIS) and gcloud 593.0.0 rejects the colon form '
     '("Bad syntax for dict arg: [key1:value1]"); the runnable form uses `key1=value1,key2=value2`'),
    (re.compile(r'^netapp-volumes-replications\.md$'), re.compile(r'--cluster-location= (?=\S)'), '--cluster-location=',
     'the `update` example has a space after `--cluster-location=`, so the flag gets an empty value and `us-central1` becomes an extra argument (gcloud 593.0.0: '
     '"unrecognized arguments: us-central1"); the runnable form removes the space'),
    (re.compile(r'^storage-batch-operations\.md$'),
     re.compile(r'^gcloud storage batch-operations jobs create my-job --bucket=my-bucket --put-object-event-based-hold --put-metadata=Content-Disposition=inline,Content-Language=en (?=--log-actions=)'),
     'gcloud storage batch-operations jobs create my-job --bucket=my-bucket --included-object-prefixes=prefix1 --put-object-event-based-hold ',
     "the event-based-hold example passes neither `--included-object-prefixes` nor `--manifest-location`, one of which the SYNOPSIS requires with `--bucket` (gcloud 593.0.0: "
     '"argument (--included-object-prefixes | --manifest-location): Must be specified"), and combines `--put-object-event-based-hold` with `--put-metadata`, which the SYNOPSIS '
     'lists as alternative transformations (gcloud 593.0.0: "Exactly one of (--put-metadata | ... ) must be specified"); the runnable form adds `--included-object-prefixes=prefix1` '
     "(the prefix of the other examples; `--included-object-prefixes=''` selects every object) and drops `--put-metadata`"),
    (re.compile(r'^netapp-backup-vaults\.md$'), re.compile(r' The following command creates a Backup Vault named CMEK_BACKUP_VAULT with a KMS config:$'), '',
     'in the first `create` example, the sentence that introduces the next example ("The following command creates a Backup Vault named CMEK_BACKUP_VAULT with a '
     'KMS config:") starts on the line of `--description="test"` and its lines end with backslashes, so it becomes part of the command; the runnable form ends the command after `--description="test"`'),
    (re.compile(r'^memorystore-instances-update\.md$'),
     re.compile(r'^(gcloud memorystore instances update) `my-instance` '), r'\1 my-instance ',
     'the examples wrap the instance name in backticks (`` `my-instance` ``), which the shell runs as a command substitution, so the INSTANCE argument is not passed; '
     'the runnable form passes `my-instance` without backticks'),
    (re.compile(r'^redis-clusters-reschedule-maintenance\.md$'),
     re.compile(r'--reschedule-type=IMMEDIATE\b'), '--reschedule-type=immediate',
     'the example passes `--reschedule-type=IMMEDIATE`, while REQUIRED FLAGS lists the values as `immediate` and `specific-time`; gcloud 593.0.0 also accepts the upper-case form, but the runnable form uses the documented value `immediate`'),
    (re.compile(r'^netapp-volumes-(start-split|get-split-status)\.md$'),
     re.compile(r'^(gcloud netapp volumes (?:start-split|get-split-status)) `my-clone` --location=`us-central1`$'), r'\1 my-clone --location=us-central1',
     'the example wraps the values in backticks (`` `my-clone` ``, `` `us-central1` ``), which the shell runs as command substitutions; '
     'the runnable form passes `my-clone` and `--location=us-central1` without them'),
    (re.compile(r'^storage-restore\.md$'),
     re.compile(r'--allow-overwrite --created-after-time="2023-01-01T00:00:00Z" --deleted-after-time="2023-01-01T00:00:00Z"$'),
     '--allow-overwrite --created-before-time="2023-01-01T00:00:00Z" --deleted-after-time="2023-01-01T00:00:00Z"',
     'the point-in-time example says it selects the objects that were live at 2023-01-01T00:00:00Z and then soft-deleted, but passes '
     '`--created-after-time`, which selects generations created after that time and excludes the ones that were live then (with '
     '`--allow-overwrite` it can make a wrong generation live); an object live at that time was created before it and deleted after it, '
     'so the runnable form uses `--created-before-time` with `--deleted-after-time`'),
    (re.compile(r'^netapp-kms-configs\.md$'), re.compile(r'--location=us-central1s$'), '--location=us-central1',
     'the `describe` example in a specified location passes `--location=us-central1s`, which is not a Google Cloud region (a typo of `us-central1`, '
     'the location of the `create` and `encrypt` examples on this page); the runnable form uses `--location=us-central1`'),
    (re.compile(r'^netapp-backup-vaults\.md$'), re.compile(r'^(gcloud netapp backup-vaults backups update NAME) (?=--location=)'), r'\1 --backup-vault=BACKUP_VAULT ',
     'the backups `update` example omits `--backup-vault`; the backup resource takes its backup vault from a fully specified name or `--backup-vault` (POSITIONAL ARGUMENTS), '
     'and gcloud 593.0.0 fails with "Error parsing [backup]" without it, so the runnable form adds `--backup-vault=BACKUP_VAULT` as in the other backups examples'),
    (re.compile(r'^lustre-operations\.md$'), re.compile(r'^gcloud lustre operations (cancel|delete|describe|wait)$'), r'gcloud lustre operations \1 my-operation --location=us-central1-a', _LUSTRE_OPS_WHY),
    (re.compile(r'^lustre-operations\.md$'), re.compile(r'^gcloud lustre operations list$'), 'gcloud lustre operations list --location=us-central1-a', _LUSTRE_OPS_WHY),
    (re.compile(r'^lustre-instances-directory-policies\.md$'), re.compile(r'^gcloud lustre instances directory-policies create$'),
     'gcloud lustre instances directory-policies create my-policy --instance=my-instance --location=us-central1-a --directory-path=/lustre/testFolder', _LUSTRE_DP_WHY),
    (re.compile(r'^lustre-instances-directory-policies\.md$'), re.compile(r'^gcloud lustre instances directory-policies (delete|describe)$'),
     r'gcloud lustre instances directory-policies \1 my-policy --instance=my-instance --location=us-central1-a', _LUSTRE_DP_WHY),
    (re.compile(r'^lustre-instances-directory-policies\.md$'), re.compile(r'^gcloud lustre instances directory-policies list$'),
     'gcloud lustre instances directory-policies list --instance=my-instance --location=us-central1-a', _LUSTRE_DP_WHY),
    (re.compile(r'^storage-hmac\.md$'), re.compile(r'^gcloud storage hmac delete$'), 'gcloud storage hmac delete ACCESS_ID',
     'the second `delete` example omits the access ID and says gcloud prompts for the keys to delete, but `ACCESS_ID` is a required positional argument (SYNOPSIS) and '
     'gcloud 593.0.0 has no prompt for it ("argument ACCESS_ID: Must be specified"); the runnable form passes `ACCESS_ID`'),
    (re.compile(r'^(storage-buckets-add-iam-policy-binding|storage-managed-folders)\.md$'), re.compile(r'--role=roles/customRoleName\b'), '--role=projects/my-project/roles/customRoleName',
     'the custom-role example passes `--role=roles/customRoleName`; the `roles/` prefix names predefined roles, and a custom role is addressed by its full name '
     '(`projects/PROJECT_ID/roles/ROLE_ID` or `organizations/ORGANIZATION_ID/roles/ROLE_ID`), so the runnable form uses `projects/my-project/roles/customRoleName`'),
    (re.compile(r'^netapp-storage-pools-1\.md$'), re.compile(r'--network=name=projects/VPC_PROJECT/locations/us-central1/networks/default\b'),
     '--network=name=projects/VPC_PROJECT/global/networks/default',
     'the shared VPC example (and the `--network` description) write the long-form network name as `projects/VPC_PROJECT/locations/us-central1/networks/default`; the NetApp '
     'API v1 discovery document defines `StoragePool.network` as `projects/{project}/global/networks/{network}`, so the runnable form passes '
     '`projects/VPC_PROJECT/global/networks/default` (`name=` is the dictionary key of `--network`)'),
    (re.compile(r'^scheduler-operations\.md$'), re.compile(r'^gcloud scheduler operations describe (projects/\S+)$'), r'gcloud scheduler operations describe --name=\1',
     'the example passes the operation name as a positional argument, but the SYNOPSIS has no positional argument and requires `--name=NAME` (gcloud 593.0.0: '
     '"unrecognized arguments"); the runnable form passes the name with `--name=`'),
    (re.compile(r'^run-(services-(describe|delete)|multi-region-services)\.md$'), re.compile(r'<service-name>'), 'my-service',
     _RUN_NAME_WHY.format(ph='service-name', up='SERVICE_NAME', name='my-service')),
    (re.compile(r'^run-worker-pools-(describe|delete)\.md$'), re.compile(r'<worker-pool-name>'), 'my-worker-pool',
     _RUN_NAME_WHY.format(ph='worker-pool-name', up='WORKER_POOL_NAME', name='my-worker-pool')),
    (re.compile(r'^run-domain-mappings\.md$'), re.compile(r'^gcloud run domain-mappings ((?:create|delete|describe|list)\b.*)$'),
     r'gcloud beta run domain-mappings \1 --region=us-central1', _DOMAIN_MAPPINGS_WHY),
    (re.compile(r'^tasks-queues-1\.md$'), re.compile(r'^(gcloud tasks queues (?:get-iam-policy my-queue|set-iam-policy my-queue policy-file\.json))$'), r'\1 --location=us-central1',
     'the `get-iam-policy` and `set-iam-policy` examples pass only `my-queue` (and the policy file); the queue resource of these IAM commands takes its location from a fully '
     'specified name or `--location` (no property sets it), and gcloud 593.0.0 fails with "Error parsing [queue]" without it, so the runnable forms add `--location=us-central1`'),
]
# gcp-databases-relational（AlloyDB / Database Migration Service / Spanner）の実行監査で失敗した例の訂正。
# いずれもファイル名とコマンドで限定し、他スキル（gcp-run / gcp-storage / gcp-foundation / gcp-cli）の出力を変えない
_DMS_REGION_WHY = ('the example passes `--location=us-central1`, but the SYNOPSIS of this command takes the region with `--region` and has no `--location` flag '
                   '(gcloud 593.0.0: "unrecognized arguments: --location=us-central1"); the runnable form uses `--region=us-central1`')
FILE_FIXES += [
    (re.compile(r'^alloydb-clusters(-\d+)?\.md$'), re.compile(r'^(gcloud alloydb clusters import .*--user=my-user)"$'), r'\1',
     'the `import` example ends with a stray double quote after `--user=my-user`, which opens a quoted string that is never closed (the shell waits for more input); '
     'the runnable form removes it'),
    (re.compile(r'^alloydb-clusters(-\d+)?\.md$'), re.compile(r'^(gcloud alloydb clusters migrate-cloud-sql .*) --cloud-sql-backup-id=my-cloud-sql-backup-id$'),
     r'\1 --cloud-sql-backup-id=1234567890 --password=PASSWORD',
     'the `migrate-cloud-sql` example passes `--cloud-sql-backup-id=my-cloud-sql-backup-id`, but gcloud 593.0.0 parses the flag as an integer ("invalid int value"), '
     'and it omits `--password`, which the SYNOPSIS and REQUIRED FLAGS list as required ("argument --password: Must be specified"); the runnable form passes the '
     'numeric sample ID `1234567890` (use the ID of the Cloud SQL backup) and `--password=PASSWORD` (the initial `postgres` user password)'),
    # alloydb instances describe の --view=BASIC/FULL は help 本文ごと直す（HELP_TEXT_FIXES、gcp-data-pipelines の反映で移した）
    (re.compile(r'^alloydb-users\.md$'), re.compile(r'(gcloud alloydb users set-superuser .*)--superuser=true/false$'), r'\1--superuser=true',
     'the `set-superuser` example passes `--superuser=true/false`, the two alternatives written as one value; gcloud 593.0.0 rejects it ("Invalid flag value [true/false], '
     'expected one of [true, yes, false, no]"), so the runnable form passes `--superuser=true` (use `--superuser=false` to remove the role)'),
    (re.compile(r'^database-migration-connection-profiles-create(-\d+)?\.md$'),
     re.compile(r'^(gcloud database-migration connection-profiles create oracle my-profile .*--port=5432)$'), r'\1 --database-service=DATABASE_SERVICE',
     'the Oracle `create` example omits `--database-service`, which the SYNOPSIS and REQUIRED FLAGS list as required (gcloud 593.0.0: "argument --database-service: '
     'Must be specified"); the runnable form adds `--database-service=DATABASE_SERVICE` (the Oracle database service name)'),
    (re.compile(r'^database-migration-connection-profiles-create(-\d+)?\.md$'),
     re.compile(r'^(gcloud database-migration connection-profiles create sqlserver my-dest-profile .*--cloudsql-instance=cloudsql-id)$'),
     r'\1 --username=USERNAME --prompt-for-password',
     'the SQL Server destination `create` example passes `--cloudsql-instance` alone; the SYNOPSIS groups it with `--username` and `--password` / `--prompt-for-password` '
     '(gcloud 593.0.0: "argument --cloudsql-instance: --username (--password | --prompt-for-password) must be specified"), so the runnable form adds '
     '`--username=USERNAME --prompt-for-password` (gcloud asks for the password instead of taking it on the command line)'),
    (re.compile(r'^database-migration-objects\.md$'), re.compile(r'^(gcloud database-migration objects lookup .*)--location='), r'\1--region=', _DMS_REGION_WHY),
    (re.compile(r'^database-migration-private-connections\.md$'), re.compile(r'^(gcloud database-migration private-connections create .*)--location='), r'\1--region=',
     _DMS_REGION_WHY),
    (re.compile(r'^database-migration-private-connections\.md$'), re.compile(r'--network-attachment=network-attachment-example$'),
     '--network-attachment=projects/my-project/regions/us-central1/networkAttachments/network-attachment-example',
     'the `create` example passes `--network-attachment=network-attachment-example`, but the flag description on this page asks for the full URI of the network attachment (`projects/test-project/regions/us-central1/networkAttachments/my-na`), so the runnable form passes `--network-attachment=projects/my-project/regions/us-central1/networkAttachments/network-attachment-example`'),
    # 追加・削除の両方を同じロールにそろえる（削除例は解析では通るが、条件付きの基本ロールのバインディングは作れないため対応する追加例と同じにする）
    (re.compile(r'^spanner-backup-schedules\.md$'), re.compile(r"--role='roles/editor'(?= --condition=)"), "--role='roles/spanner.backupAdmin'",
     "the conditional binding examples grant `roles/editor`, but the `--condition` description on this page says that with a condition `--role cannot be a basic role` "
     "(`roles/editor`, `roles/owner`, `roles/viewer`), and gcloud 593.0.0 rejects the `add-iam-policy-binding` example (\"Binding with a condition and a basic role is not allowed\"); "
     "the runnable forms of `add-iam-policy-binding` and the matching `remove-iam-policy-binding` use `roles/spanner.backupAdmin`, the role of the conditional binding examples "
     "of `gcloud spanner backups add-iam-policy-binding`"),
]
# backup-dr の describe 例は ID だけで、SYNOPSIS が要求する --location 等（プロパティ無し）が無く "Error parsing" になる。
# (ファイル名, help 例のコマンド, 追加するフラグ, 解析エラーの引数名)。値は同じページ（無ければ隣のページ）の例に合わせる
for _page, _cmd, _flags, _arg in [
    ('backup-dr-backup-plans.md', 'backup-plans describe BACKUP_PLAN', '--location=us-central1', 'backup_plan'),
    ('backup-dr-backups-describe.md', 'backups describe BACKUP', '--backup-vault=sample-vault --data-source=sample-ds --location=us-central1', 'backup'),
    ('backup-dr-data-sources.md', 'data-sources describe DATA_SOURCE', '--backup-vault=my-vault --location=us-central1', 'data_source'),
    ('backup-dr-management-servers.md', 'management-servers describe MANAGEMENT_SERVER', '--location=us-central1', 'management_server'),
    ('backup-dr-operations.md', 'operations describe OPERATION', '--location=us-central1', 'operation'),
    ('backup-dr-backup-plan-associations.md', 'backup-plan-associations describe BACKUP_PLAN_ASSOCIATION', '--location=us-central1', 'backup_plan_association'),
    # SYNOPSIS のフラグ名は --backup_plan（アンダースコア）
    ('backup-dr-backup-plan-revisions.md', 'backup-plan-revisions describe BACKUP_PLAN_REVISION', '--backup_plan=my-backup-plan --location=us-central1', 'backup_plan_revision'),
    ('backup-dr-data-source-references.md', 'data-source-references describe DATA_SOURCE_REFERENCE', '--location=us-central1', 'data_source_reference'),
]:
    _fl = [f'`{f.split("=")[0]}`' for f in _flags.split()]
    _names = ', '.join(_fl[:-1]) + (' and ' if len(_fl) > 1 else '') + _fl[-1]
    FILE_FIXES.append((re.compile('^' + re.escape(_page) + '$'), re.compile('^gcloud backup-dr ' + re.escape(_cmd) + '$'), f'gcloud backup-dr {_cmd} {_flags}',
                       f'the `describe` example passes only `{_cmd.split()[-1]}`; the SYNOPSIS also requires {_names} for the resource (no property sets '
                       f'{"them" if len(_fl) > 1 else "it"}), and gcloud 593.0.0 fails with "Error parsing [{_arg}]" without '
                       f'{"them" if len(_fl) > 1 else "it"}, so the runnable form adds `{_flags}`'))
# MySQL の事前チェックは help 自身が「Beta only」と書くため、実行可能形は beta トラックで実行する
FILE_FIXES += [
    (re.compile(r'^sql-instances-pre-check-major-version-upgrade\.md$'),
     re.compile(r'^gcloud sql (instances pre-check-major-version-upgrade .*--target-database-version=MYSQL_)'), r'gcloud beta sql \1',
     'the help says the MySQL pre-check is "supported in Beta only", but its example runs the GA command `gcloud sql instances '
     'pre-check-major-version-upgrade`; the runnable form runs `gcloud beta sql instances pre-check-major-version-upgrade` '
     '(the beta command exists in 593.0.0). The PostgreSQL example is supported in both GA and Beta and needs no change'),
]
# 本文（DESCRIPTION / フラグ説明）の誤記。本文は verbatim のまま Notes に訂正だけを書く。ファイル名 → 説明
_MS_WHY = ('the examples give only the command, without the {what} that the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); '
           'the runnable form adds sample values{extra}')
_MS = '--location=us-central1'
_MS_ACL = _MS_WHY.format(what='ACL policy and `--location` (and `--rules` for `create`)', extra='; `update` adds a rule with `--add-rules`, since an update without a change flag has nothing to apply. '
          'Replace `RULE` with a Valkey ACL rule (https://valkey.io/topics/acl/) and quote it when it contains spaces, and `USERNAME` with the IAM user or service account')
_MS_REV = _MS_WHY.format(what='revision, `--acl-policy` and `--location`', extra='')
_MS_BC = _MS_WHY.format(what='backup collection, backup and `--location`', extra='; `backups export` adds `--gcs-bucket` (the Cloud Storage bucket to export to)')
_MS_TAU = _MS_WHY.format(what='token auth user, auth token, `--instance` and `--location`', extra='')
FILE_FIXES += [
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies create$'),
     f'gcloud memorystore acl-policies create my-acl-policy {_MS} --rules=rule=RULE,username=USERNAME', _MS_ACL),
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies update$'),
     f'gcloud memorystore acl-policies update my-acl-policy {_MS} --add-rules=rule=RULE,username=USERNAME', _MS_ACL),
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies (delete|describe)$'),
     rf'gcloud memorystore acl-policies \1 my-acl-policy {_MS}', _MS_ACL),
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies list$'), f'gcloud memorystore acl-policies list {_MS}', _MS_ACL),
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies revisions describe$'),
     f'gcloud memorystore acl-policies revisions describe REVISION --acl-policy=my-acl-policy {_MS}', _MS_REV),
    (re.compile(r'^memorystore-acl-policies\.md$'), re.compile(r'^gcloud memorystore acl-policies revisions list$'),
     f'gcloud memorystore acl-policies revisions list --acl-policy=my-acl-policy {_MS}', _MS_REV),
    (re.compile(r'^memorystore-backup-collections\.md$'), re.compile(r'^gcloud memorystore backup-collections backups (delete|describe)$'),
     rf'gcloud memorystore backup-collections backups \1 my-backup --backup-collection=my-backup-collection {_MS}', _MS_BC),
    (re.compile(r'^memorystore-backup-collections\.md$'), re.compile(r'^gcloud memorystore backup-collections backups export$'),
     f'gcloud memorystore backup-collections backups export my-backup --backup-collection=my-backup-collection {_MS} --gcs-bucket=my-bucket', _MS_BC),
    (re.compile(r'^memorystore-backup-collections\.md$'), re.compile(r'^gcloud memorystore backup-collections backups list$'),
     f'gcloud memorystore backup-collections backups list --backup-collection=my-backup-collection {_MS}', _MS_BC),
    (re.compile(r'^memorystore-backup-collections\.md$'), re.compile(r'^gcloud memorystore backup-collections describe$'),
     f'gcloud memorystore backup-collections describe my-backup-collection {_MS}', _MS_BC),
    (re.compile(r'^memorystore-backup-collections\.md$'), re.compile(r'^gcloud memorystore backup-collections list$'),
     f'gcloud memorystore backup-collections list {_MS}', _MS_BC),
    (re.compile(r'^memorystore-instances-backup\.md$'), re.compile(r'^gcloud memorystore instances backup$'),
     f'gcloud memorystore instances backup my-instance {_MS}', _MS_WHY.format(what='instance and `--location`', extra='')),
    (re.compile(r'^memorystore-instances-create-token-auth-user\.md$'), re.compile(r'^gcloud memorystore instances create-token-auth-user$'),
     f'gcloud memorystore instances create-token-auth-user my-instance {_MS} --token-auth-user=my-user', _MS_WHY.format(what='instance, `--location` and `--token-auth-user`', extra='')),
    (re.compile(r'^memorystore-instances-get-shared-regional-certificate-authority\.md$'), re.compile(r'^gcloud memorystore instances get-shared-regional-certificate-authority$'),
     f'gcloud memorystore instances get-shared-regional-certificate-authority {_MS}', _MS_WHY.format(what='`--location`', extra='')),
    (re.compile(r'^memorystore-instances-token-auth-users\.md$'), re.compile(r'^gcloud memorystore instances token-auth-users auth-tokens (delete|describe)$'),
     rf'gcloud memorystore instances token-auth-users auth-tokens \1 AUTH_TOKEN --token-auth-user=my-user --instance=my-instance {_MS}', _MS_TAU),
    (re.compile(r'^memorystore-instances-token-auth-users\.md$'), re.compile(r'^gcloud memorystore instances token-auth-users auth-tokens list$'),
     f'gcloud memorystore instances token-auth-users auth-tokens list --token-auth-user=my-user --instance=my-instance {_MS}', _MS_TAU),
    (re.compile(r'^memorystore-instances-token-auth-users\.md$'), re.compile(r'^gcloud memorystore instances token-auth-users (create-auth-token|delete|describe)$'),
     rf'gcloud memorystore instances token-auth-users \1 my-user --instance=my-instance {_MS}', _MS_TAU),
    (re.compile(r'^memorystore-instances-token-auth-users\.md$'), re.compile(r'^gcloud memorystore instances token-auth-users list$'),
     f'gcloud memorystore instances token-auth-users list --instance=my-instance {_MS}', _MS_TAU),
    (re.compile(r'^redis-acl-policies\.md$'), re.compile(r'^gcloud redis acl-policies update$'),
     'gcloud redis acl-policies update my-acl-policy --region=us-central1 --add-rules=rule=RULE,username=USERNAME',
     _MS_WHY.format(what='ACL policy and `--region`', extra=' and adds a rule with `--add-rules`, since an update without a change flag has nothing to apply. '
                    'Replace `RULE` with a Redis ACL rule and quote it when it contains spaces, and `USERNAME` with the IAM user or service account')),
    (re.compile(r'^redis-clusters-backups\.md$'), re.compile(r'--bucket-name=my-bucket$'), '--gcs-bucket=my-bucket',
     'the `export` example passes `--bucket-name=my-bucket`, which is not a flag of this command (gcloud 593.0.0 rejects it as an unrecognized argument); the SYNOPSIS flag is `--gcs-bucket`'),
    (re.compile(r'^redis-clusters-add-cluster-endpoints\.md$'), re.compile(r'(?s)^gcloud redis clusters add-cluster-endpoints my-redis-cluster .*\Z'),
     'gcloud redis clusters add-cluster-endpoints my-redis-cluster --region=us-east1 '
     '--cluster-endpoint=\'[{"psc-connection": [{"psc-connection-id": "PSC_CONNECTION_ID", "address": "IP_ADDRESS", '
     '"network": "projects/PROJECT_ID/global/networks/NETWORK", "forwarding-rule": "projects/PROJECT_ID/regions/us-east1/forwardingRules/FORWARDING_RULE", '
     '"service-attachment": "projects/PROJECT_ID/regions/us-east1/serviceAttachments/SERVICE_ATTACHMENT"}, '
     '{"psc-connection-id": "ADDITIONAL_PSC_CONNECTION_ID", "address": "ADDITIONAL_IP_ADDRESS", '
     '"network": "projects/PROJECT_ID/global/networks/NETWORK", "forwarding-rule": "projects/PROJECT_ID/regions/us-east1/forwardingRules/ADDITIONAL_FORWARDING_RULE", '
     '"service-attachment": "projects/PROJECT_ID/regions/us-east1/serviceAttachments/ADDITIONAL_SERVICE_ATTACHMENT"}]}]\'',
     'the example repeats the subcommand (`add-cluster-endpoints my-redis-cluster add-cluster-endpoints`), passes a value that is not valid JSON (`["psc-connection":[...]]`, a key inside an array), '
     'repeats the flag as `--cluster_endpoint`, and ends with the sentence "$PSCConnectionID SHOULD be extracted from forwarding rules. E.g. 75311697652483351" inside the command; '
     'the runnable form passes one cluster endpoint in the JSON form of the flag description (`[{"psc-connection": [{...}, {...}]}]`) with the two PSC connections the DESCRIPTION requires as a pair (one for the discovery service attachment, `SERVICE_ATTACHMENT`, and one for the additional service attachment, `ADDITIONAL_SERVICE_ATTACHMENT`; the example writes the second as `{$ADDITIONAL_PSC_CONNECTION}`), upper-case placeholders and `--region=us-east1` '
     '(the region of the forwarding rule in the example). The PSC connection ID is taken from the forwarding rule, as the example says'),
    (re.compile(r'^redis-clusters-remove-cluster-endpoints\.md$'), re.compile(r'(?s)^gcloud redis clusters remove-cluster-endpoints my-redis-cluster .*\Z'),
     'gcloud redis clusters remove-cluster-endpoints my-redis-cluster --region=us-east1 '
     '--cluster-endpoint=\'[{"psc-connection": [{"psc-connection-id": "PSC_CONNECTION_ID"}, {"psc-connection-id": "ADDITIONAL_PSC_CONNECTION_ID"}]}]\'',
     'the example repeats the subcommand (`remove-cluster-endpoints my-redis-cluster remove-cluster-endpoints`), passes a value that is not valid JSON (`["psc-connection":[...]]`, a key inside an array), '
     'repeats the flag as `--cluster_endpoint`, and ends with the sentence "$PSCConnectionID SHOULD be extracted from forwarding rules. E.g. 75311697652483351" inside the command; '
     'the runnable form passes the cluster endpoint in the JSON form of the flag description (`[{"psc-connection": [{...}, {...}]}]`) with the two PSC connection IDs the DESCRIPTION requires as a pair (the discovery and the additional service attachment connections; the example writes the second as `{$ADDITIONAL_PSC_CONNECTION}`), upper-case placeholders and `--region=us-east1`. '
     'The PSC connection ID is taken from the forwarding rule, as the example says'),
    (re.compile(r'^bigtable-(?:instances-)?tables-create\.md$'),
     re.compile(r'^(gcloud bigtable (?:instances )?tables create my-table --instance=my-instance) (--automated-backup-locations=us-central1-b,us-east1-c)$'),
     r'\1 --column-families="my-family" --automated-backup-locations=projects/my-project/locations/us-central1-b,projects/my-project/locations/us-east1-c',
     'the `--automated-backup-locations` example has no `--column-families`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --column-families: Must be specified"); '
     'the runnable form adds `--column-families="my-family"`, as in the retention-period example before it. Also, the flag description says "Locations are in the format projects/{project}/locations/{zone}" and gcloud 593.0.0 passes the values to the API unchanged (`api_lib/bigtable/tables.py`), but the example passes bare zone IDs (`us-central1-b,us-east1-c`); the runnable form uses full location names with the placeholder project `my-project`'),
    (re.compile(r'^bigtable-(?:instances-)?tables-update\.md$'),
     re.compile(r'^(gcloud bigtable (?:instances )?tables update my-table --instance=my-instance) --automated-backup-locations=us-central1-b,us-east1-c$'),
     r'\1 --automated-backup-locations=projects/my-project/locations/us-central1-b,projects/my-project/locations/us-east1-c',
     'the flag description says "Locations are in the format projects/{project}/locations/{zone}" and gcloud 593.0.0 passes the values to the API unchanged (`api_lib/bigtable/tables.py`), but the example passes bare zone IDs (`us-central1-b,us-east1-c`); the runnable form uses full location names with the placeholder project `my-project`'),
    (re.compile(r'^bigtable-schema-bundles\.md$'),
     re.compile(r'^(gcloud bigtable schema-bundles list --instance=my-instance --table=my-table) --filter="name=\( `NAME` \.\.\. \)"$'),
     r"\1 --filter='name=( projects/my-project/instances/my-instance/tables/my-table/schemaBundles/my-schema-bundle )'",
     'the filter example `` --filter="name=( `NAME` ... )" `` puts backticks inside double quotes, so the shell runs `NAME` as a command substitution and passes its output instead of a name; '
     'the runnable form single-quotes the filter and uses a full schema bundle name with placeholder IDs (`my-project`, `my-schema-bundle`)'),
    (re.compile(r'^bigtable-app-profiles\.md$'),
     re.compile(r'^gcloud bigtable app-profiles create my-app-profile-id --instance=my-instance-id --data-boost '),
     'gcloud bigtable app-profiles create my-app-profile-id --instance=my-instance-id --route-to=my-cluster-id --data-boost ',
     'the Data Boost example has no routing flag, but the SYNOPSIS requires exactly one of `--route-any` and `--route-to` (gcloud 593.0.0: "Exactly one of ... must be specified"); '
     'a Data Boost app profile uses a single-cluster routing policy (https://docs.cloud.google.com/bigtable/docs/data-boost-overview), so the runnable form adds `--route-to=my-cluster-id`'),
    (re.compile(r'^bigtable-logical-views\.md$'), re.compile(r'^(gcloud bigtable logical-views update my-logical-view-id --instance=my-instance-id) --deletion-protection$'),
     r'\1 --deletion-protection=true',
     'the deletion-protection example passes `--deletion-protection` without a value, but the flag takes one (`--deletion-protection=DELETION_PROTECTION`; gcloud 593.0.0: '
     '"argument --deletion-protection: expected one argument", and the accepted values are `true`, `yes`, `false` and `no`); the runnable form uses `--deletion-protection=true`'),
    (re.compile(r'^datastore-export\.md$'), re.compile(r"--project='exampleProject'"), "--project='example-project'",
     "the examples pass `--project='exampleProject'`, which gcloud 593.0.0 rejects (\"[exampleProject] is not a valid project ID\"; project IDs use lower-case letters, digits and hyphens); the runnable form uses `example-project`"),
]
# GKE（container / fleet / hub）。hub は fleet の旧名で help が同一のため、ファイル名は両方に一致させる
_FH = r'^container-(?:fleet|hub)-'
_REQ = ('the example omits {what}, which the SYNOPSIS requires (gcloud 593.0.0: "Must be specified"); the runnable form adds {how}')
FILE_FIXES += [
    (re.compile(_FH + r'rbacrolebindingactuation-update\.md$'), re.compile(r'\b(container (?:fleet|hub)) rbacrolebinding-actuation\b'), r'\1 rbacrolebindingactuation',
     'the examples run `gcloud container fleet rbacrolebinding-actuation update`, but the command group is `rbacrolebindingactuation` (no hyphen; gcloud 593.0.0: '
     '"Invalid choice: \'rbacrolebinding-actuation\'"); the runnable form uses `gcloud container fleet rbacrolebindingactuation update`'),
    # --role=viewer は help 本文ごと直す（HELP_TEXT_FIXES、gcp-data-pipelines の反映で runnable form だけの訂正から移した）
    (re.compile(_FH + r'scopes-rbacrolebindings\.md$'), re.compile(r' --role=admin (--user=\S+) (--custom-role=\S+)'), r' \1 \2',
     'the custom-role example passes both `--role=admin` and `--custom-role=custom-role`, but the SYNOPSIS takes exactly one of `--custom-role` and `--role` '
     '(gcloud 593.0.0: "Exactly one of (--custom-role | --role) must be specified"); the runnable form drops `--role=admin`'),
    (re.compile(_FH + r'rolloutsequences-update\.md$'), re.compile(r'(--display-name=my-display-name)"$'), r'\1',
     'the example ends with a stray double quote after `--display-name=my-display-name`, which leaves the shell waiting for the closing quote; the runnable form removes it'),
    (re.compile(_FH + r'packages-resource-bundles\.md$'), re.compile(r'releases update --version=v1\.0\.0\b'), 'releases update v1.0.0',
     'the release `update` example passes the release as `--version=v1.0.0`, but the SYNOPSIS takes it as the positional `RELEASE` and has no `--version` flag '
     '(gcloud 593.0.0: "unrecognized arguments: --version=v1.0.0"); the runnable form passes `v1.0.0` as the positional argument'),
    (re.compile(_FH + r'packages-resource-bundles\.md$'), re.compile(r'(resource-bundles update cert-manager --location=us-central1) \.\.\.$'), r'\1 --description=DESCRIPTION',
     'the resource bundle `update` example ends with a literal `...` in place of the flags to change, which gcloud 593.0.0 rejects as an unrecognized argument; '
     'the runnable form passes `--description=DESCRIPTION`, the only field the SYNOPSIS lets `update` change'),
    (re.compile(_FH + r'scopes-namespaces\.md$'), re.compile(r'^(gcloud container (?:fleet|hub) scopes namespaces list)(?! --scope)'), r'\1 --scope=SCOPE',
     _REQ.format(what='`--scope`', how='`--scope=SCOPE`')),
    (re.compile(_FH + r'memberships-bindings\.md$'), re.compile(r'^(gcloud container (?:fleet|hub) memberships bindings update BINDING_NAME --membership=MEMBERSHIP_NAME)$'),
     r'\1 --scope=SCOPE_NAME', _REQ.format(what='`--scope` in the first `update` example', how='`--scope=SCOPE_NAME`, as in the regional example')),
    (re.compile(r'^container-images\.md$'), re.compile(r'list-tags --filter='), 'list-tags gcr.io/myproject/myimage --filter=',
     'the last `list-tags` example omits the positional `IMAGE_NAME` that the SYNOPSIS requires (gcloud 593.0.0: "argument IMAGE_NAME: Must be specified"); '
     'the runnable form adds `gcr.io/myproject/myimage`, as in the other examples'),
    (re.compile(r'^container-aws-clusters\.md$'), re.compile(r'^(gcloud container aws clusters create my-cluster .*)$'),
     r'\1 --config-encryption-kms-key-arn=CONFIG_ENCRYPTION_KMS_KEY_ARN --fleet-project=my-fleet-project',
     _REQ.format(what='`--config-encryption-kms-key-arn` and `--fleet-project`', how='`--config-encryption-kms-key-arn=CONFIG_ENCRYPTION_KMS_KEY_ARN` and '
                 '`--fleet-project=my-fleet-project` (gcloud validates the project ID, so the sample uses a lower-case project ID instead of an upper-case placeholder)')),
    (re.compile(r'^container-aws-node-pools\.md$'), re.compile(r'^(gcloud container aws node-pools create my-node-pool .*)$'),
     r'\1 --config-encryption-kms-key-arn=CONFIG_ENCRYPTION_KMS_KEY_ARN --max-pods-per-node=110 --min-nodes=1 --max-nodes=3',
     _REQ.format(what='`--config-encryption-kms-key-arn`, `--max-pods-per-node` and the `--min-nodes` / `--max-nodes` pair',
                 how='`--config-encryption-kms-key-arn=CONFIG_ENCRYPTION_KMS_KEY_ARN` and sample values `--max-pods-per-node=110 --min-nodes=1 --max-nodes=3` (integers; choose your own)')),
    (re.compile(r'^container-azure-clusters\.md$'), re.compile(r'^(gcloud container azure clusters create my-cluster .*)$'),
     r'\1 --fleet-project=my-fleet-project --service-address-cidr-blocks=SERVICE_ADDRESS_CIDR_BLOCKS',
     _REQ.format(what='`--fleet-project` and `--service-address-cidr-blocks`', how='`--fleet-project=my-fleet-project` (gcloud validates the project ID, so the sample uses a '
                 'lower-case project ID instead of an upper-case placeholder) and `--service-address-cidr-blocks=SERVICE_ADDRESS_CIDR_BLOCKS`')),
    (re.compile(r'^container-azure-node-pools\.md$'), re.compile(r'^(gcloud container azure node-pools create my-node-pool .*)$'),
     r'\1 --max-pods-per-node=110 --min-nodes=1 --max-nodes=3',
     _REQ.format(what='`--max-pods-per-node` and the `--min-nodes` / `--max-nodes` pair',
                 how='sample values `--max-pods-per-node=110 --min-nodes=1 --max-nodes=3` (integers; choose your own)')),
]
_TM = 'the `--system-config-from-file` YAML example sets `topologyManager` `policy: BestEffort`, while the list of supported values on the same page is `none`, `best-effort`, `single-numa-node` or `restricted`; use `policy: best-effort`'
_RO = 'the `--autoprovisioning-standard-rollout-policy` description gives its examples as `--standard-rollout-policy=batch-node-count=3,batch-soak-duration=60s` and `--standard-rollout-policy=batch-percent=0.05,batch-soak-duration=180s`; for node auto-provisioning on this command the flag in the SYNOPSIS is `--autoprovisioning-standard-rollout-policy` (for example `--autoprovisioning-standard-rollout-policy=batch-node-count=3,batch-soak-duration=60s`)'
# autoscaling 系フラグの説明は clusters update 用の文（"--node-pool"）を流用しており、--node-pool の無いコマンドでは対象の指定方法が違う
_NP = ('the autoscaling flag descriptions (`--enable-autoscaling`, `--max-nodes`, `--min-nodes`, `--total-max-nodes`, `--total-min-nodes`) say they apply to '
       '"the node pool specified by --node-pool (or default node pool if unspecified)"; this command has no `--node-pool` flag in its SYNOPSIS, {how}')
_NP_POS = _NP.format(how='and the node pool is the one named by the required positional `NAME`')
_NP_CREATE = _NP.format(how='and these flags apply to the default node pool that the command creates')

PROSE = {
    **{f: 'the `--cloudbuild-service-account` description says "You must specify the --logs-location flag when you set a user-managed service account", but this command has no `--logs-location` flag; the flag in the SYNOPSIS and FLAGS is `--log-location`' for f in ('compute-images-export.md', 'compute-images-import.md', 'compute-instances-import.md')},
    'compute-machine-images.md': 'in `machine-images import`, the `--cloudbuild-service-account` description says "You must specify the --logs-location flag when you set a user-managed service account", '
        'but the command has no `--logs-location` flag; the flag in the SYNOPSIS and FLAGS is `--log-location`. '
        'In `machine-images get-iam-policy`, the DESCRIPTION refers to "gcloud compute machine-images get-iam-policy set-iam-policy", which is not a command; '
        'the command that sets the policy is `gcloud compute machine-images set-iam-policy MACHINE_IMAGE POLICY_FILE` (see its SYNOPSIS on this page)',
    'compute-reservations-update.md': 'the `--share-setting` value `projects` says "you must also include the --share-with flag in the command", but `update` has no `--share-with` flag '
        '(its SYNOPSIS has `--add-share-with`, `--add-share-with-project` and `--remove-share-with`); use `--add-share-with` to list the projects to share the reservation with',
    'compute-network-firewall-policies-mirroring-rules.md': 'the `--src-ip-ranges` description says "Either --src-ip-ranges or --src-secure-tags must be specified for INGRESS traffic", '
        'but `--src-secure-tags` is not in the SYNOPSIS of the GA `mirroring-rules create` / `update`; among the source flags, only `--src-ip-ranges` is available there',
    'compute-instances-update-container.md': 'the `--container-arg` description says it "Cannot be used in the same command with --clear-container-arg"; the flag in the SYNOPSIS is `--clear-container-args` '
        '(gcloud 593.0.0 rejects `--clear-container-arg`: "did you mean \'--clear-container-args\'?")',
    'compute-snapshots-1.md': 'the `--kms-location` description of the GA `snapshots create` lists "provide the argument --region on the command line" as a way to set the kms-location attribute, '
        'but `--region` is not in the GA SYNOPSIS (gcloud 593.0.0 rejects it on the GA command); set the location with `--kms-location` or a fully specified `--kms-key`',
    **{f: 'the `--peer-asn` description ends with "for example --asn=64512", but this command has no `--asn` flag; the example value is for `--peer-asn` (`--peer-asn=64512`)' for f in ('compute-routers-add-bgp-peer.md', 'compute-routers-update-bgp-peer.md')},
    'compute-firewall-rules-create.md': 'the `--[no-]enable-logging` description shows `gcloud compute firewall-rules create MY-RULE --enable-logging` (and `--no-enable-logging`) "for an existing rule"; '
        '`create` does not change an existing rule and also needs `--action` or `--allow`. To change logging on an existing rule, use `gcloud compute firewall-rules update MY-RULE --enable-logging` '
        '(or `--no-enable-logging`); `update` documents the same `--[no-]enable-logging` flag',
    **{f: 'the `--src-networks` description says it "can only be specified when --src-network-type is VPC_NETWORKS", but `--src-network-type` is not in the GA SYNOPSIS (it appears only in the alpha and beta SYNOPSIS; gcloud 593.0.0 rejects it on the GA command: "--src-network-type flag is available in one or more alternate release tracks"). In GA, the flag whose valid values include `VPC_NETWORKS` is `--src-network-context`, so pass `--src-network-context=VPC_NETWORKS` with `--src-networks`' for f in ('compute-firewall-policies-rules.md', 'compute-network-firewall-policies-rules.md')},
    'compute-backend-buckets-update.md': 'the `--edge-security-policy` description gives the empty-string example as `--edge-security-policy="` (a single double quote), which leaves the shell quote open. '
        'To remove the attached policy, pass an empty string: `--edge-security-policy=""`',
    **{f'container-{g}-clusterupgrade-update.md': 'the `--remove-upgrade-soaking-overrides` description refers to `--add_upgrade_soaking_override`; '
       'the flag in the SYNOPSIS and FLAGS is `--add-upgrade-soaking-override`' for g in ('fleet', 'hub')},
    'database-migration-connection-profiles-create-1.md': 'the `--ca-certificate`, `--client-certificate` and `--private-key` descriptions suggest `--ca-certificate=$(</path/to/certificate_file.pem)` (and the same form for the other two) without quotes; an unquoted command substitution is split on the PEM\'s spaces and newlines into several arguments. Quote it: `--ca-certificate="$(</path/to/certificate_file.pem)"`, `--client-certificate="$(</path/to/certificate_file.pem)"`, `--private-key="$(</path/to/private_key_file.pem)"`',
    'database-migration-connection-profiles-create-2.md': 'the `--ca-certificate` description suggests `--ca-certificate=$(</path/to/certificate_file.pem)` without quotes; an unquoted command substitution is split on the PEM\'s spaces and newlines into several arguments. Quote it: `--ca-certificate="$(</path/to/certificate_file.pem)"`',
    'database-migration-connection-profiles-update.md': 'the `--ca-certificate`, `--client-certificate` and `--private-key` descriptions suggest `--ca-certificate=$(</path/to/certificate_file.pem)` (and the same form for the other two) without quotes; an unquoted command substitution is split on the PEM\'s spaces and newlines into several arguments. Quote it: `--ca-certificate="$(</path/to/certificate_file.pem)"`, `--client-certificate="$(</path/to/certificate_file.pem)"`, `--private-key="$(</path/to/private_key_file.pem)"`; the `--disable-iam-authentication` description repeats the `--enable-iam-authentication` text ("Use IAM database authentication to connect to the database. The username will be overridden by the DMS service agent principal."); `--disable-iam-authentication` turns IAM database authentication off for the profile (the two flags are mutually exclusive in the SYNOPSIS), so use `--enable-iam-authentication` to turn it on',
    'alloydb-clusters-2.md': 'the `restore` help (GA and beta) describes the full `--source-cluster` name as `projects/myProject/locations/us-central1/backups/myCluster`, which is a backup path; a cluster name has the form `projects/myProject/locations/us-central1/clusters/myCluster` (the cluster ID `myCluster` alone also works when the project and location match the restored cluster)',
    'backup-dr-backups-restore.md': 'the `restore disk` help describes `READ_ONLY_MANY` as "attached to multiple instances in RW mode" and `READ_WRITE_MANY` as "attached to multiple instances in RO mode", which is reversed: as the flag description just above says, `READ_ONLY_MANY` grants read-only access to multiple VMs and `READ_WRITE_MANY` grants read-write access to multiple VMs',
    'billing-budgets.md': 'the `update` help describes the `--add-threshold-rule` `percent` as an "Integer between 0 and 100", '
        'while the `create` help describes `--threshold-rule` `percent` as a "Number between 0.0 and 1.0" ("0.5 equals 50 '
        'percent"); the Budget API field `thresholdPercent` is a fraction (`1.0` = 100%), matching the `create` text. The '
        'official docs do not confirm which form `update` accepts, so check the resulting budget (`describe`) after updating',
    'domains-registrations-search-domains.md': 'the description refers to a `get-register-params` command; the command is '
        '`gcloud domains registrations get-register-parameters`',
    'run-worker-pools-update-instance-split.md': 'the `--to-revisions` description says to take revision names from '
        "`gcloud run workers revisions list --worker=WORKER`; that command does not exist in gcloud 593.0.0, and worker pool "
        'revisions are listed with `gcloud run worker-pools revisions list --worker-pool=WORKER_POOL` (see the '
        '`run-worker-pools-revisions.md` page)',
    'storage-diagnose.md': 'the `--test-type` description swaps the two throughput tests: it says `DOWNLOAD_THROUGHPUT` uploads objects and '
        '`UPLOAD_THROUGHPUT` downloads objects; in gcloud 593.0.0 `DOWNLOAD_THROUGHPUT` runs the download throughput diagnostic (configured with '
        '`--download-type`) and `UPLOAD_THROUGHPUT` the upload throughput diagnostic (configured with `--upload-type`), as the flag descriptions '
        'on this page say',
    'domains-verify.md': 'the example text refers to `gcloud domains app domain-mappings`; App Engine domain mappings are '
        'managed with `gcloud app domain-mappings`',
    **{b: 'the `--attribute-mapping` description shows `{"google.subject": "assertion.sub"}` for SAML; in a SAML assertion the '
        'NameID is `assertion.subject`, so map `google.subject` to `assertion.subject`'
       # workload-identity 側の JSON 例は「For OIDC providers」配下で正しいため、汎用の例として置かれている workforce 側だけ
       for b in ('iam-workforce-pools-providers-create-saml.md', 'iam-workforce-pools-providers-update-saml.md')},
    'container-clusters-check-autopilot-compatibility.md': 'the description spells the flag `--enable-autopilot-compatiblity-auditing`; '
        'the flag of `gcloud container clusters update` is `--enable-autopilot-compatibility-auditing` (as in the linked anchor; '
        'negated form `--no-enable-autopilot-compatibility-auditing`)',
    'container-clusters-create-1.md': ('the `--placement-policy` example `gcloud container clusters create node-pool-1 --cluster=example-cluster --placement-policy my-placement` uses the `node-pools create` form; `clusters create` has no `--cluster` flag in its SYNOPSIS and takes the cluster name as `NAME`, so use `gcloud container clusters create example-cluster --placement-policy my-placement`; '
        + _RO + '; the `--ephemeral-storage-local-ssd` examples name the cluster `example_cluster`, but `NAME` "may contain only lowercase alphanumerics and \'-\'" (see `NAME` above), so use a name such as `example-cluster`; ' + _TM + '; ' + _NP_CREATE),
    'container-clusters-update-1.md': _RO,
    'container-node-pools-create-1.md': _TM + '; ' + _NP_POS,
    'container-node-pools-update.md': _TM + '; ' + _NP_POS,
    'container-vmware-clusters-1.md': ('the examples in the `--ingress-vip`, `--control-plane-ip-block`, `--enable-dhcp`, '
        '`--metal-lb-config-address-pools` and `--static-ip-config-ip-blocks` descriptions start with `gcloud gcloud container vmware clusters ...`; '
        'drop the duplicated `gcloud` (`gcloud container vmware clusters create` / `update`)'),
    'iam-workforce-pools-update.md': 'the `--disable-programmatic-signin` description says to use '
        '`--no-disable-security-token-exchange` to re-enable programmatic sign-in; the negated form of the flag defined in '
        'the SYNOPSIS is `--no-disable-programmatic-signin`',
}
# EXAMPLES テキスト自体の破損（不対の引用符・空白欠落）。解析前に直し、Notes に明記する。ファイル名 → [(旧, 新)], 説明
PRE = {
    'compute-org-security-policies-list-rules.md': (
        [('list-rules list-rules \\\n', 'list-rules \\\n')],
        'the second example repeats `list-rules`, so `list-rules` is taken as SECURITY_POLICY and `123456789` as NAME; the runnable form drops the repeated word'),
    'compute-interconnects-application-awareness-configure-shaper-average-percentage.md': (
        [('--bandwidth-percentages="TC1=30,TC2=90\n', '--bandwidth-percentages="TC1=30,TC2=90" \\\n')],
        'the example does not close the `"` after `TC2=90`, so the shell keeps waiting for input; the runnable form closes it (`--bandwidth-percentages="TC1=30,TC2=90"`)'),
    'compute-interconnects-application-awareness-update.md': (
        [('example-interconnect application-awareness update --enabled', 'example-interconnect --enabled')],
        'the example repeats `application-awareness update` after NAME `example-interconnect`, which the SYNOPSIS does not accept as positional arguments; the runnable form drops the two extra words'),
    **{f: ([(f'{n}"\n', f'{n}\n')],
           f'the example ends with a stray unmatched `"` after `{n}`; the runnable form drops it')
       for f, n in (('compute-interconnects-attachments-groups.md', 'example-attachment-group'),
                    ('compute-interconnects-groups-delete.md', 'example-interconnect-group'),
                    ('compute-routers-download-route-policy.md', '--file-name=my-export-policy.yaml'),
                    ('compute-routers-upload-route-policy.md', '--file-name=my-import-policy.yaml'),
                    ('compute-routers-list-bgp-routes.md', '--route-direction=INBOUND'))},
    **{f'compute-migration-{k}.md': (
        [(f'Run:        $ gcloud compute migration {k} create', f'Run:\n        $ gcloud compute migration {k} create')],
        'the example puts `$ gcloud` on the same line as `Run:`, and the help wraps the `--target-project` value with a backslash; the runnable form starts the command on its own line and joins the value')
       for k in ('image-imports', 'machine-image-imports')},
    'backup-dr-backup-plans.md': (
        [('run:        $ gcloud backup-dr backup-plans update', 'run:\n        $ gcloud backup-dr backup-plans update')],
        'the override-from-file example puts `$ gcloud` on the same line as `run:`; the runnable form starts the command on its own line'),
    'spanner-instances-move.md': (
        [('run:        $ gcloud spanner instances move', 'run:\n        $ gcloud spanner instances move')],
        'the example puts `$ gcloud` on the same line as `run:`, and the help wraps the `--target-database-move-configs` values with backslashes inside the KMS key names; '
        'the runnable form starts the command on its own line and joins the wrapped key names'),
    'policy-intelligence-troubleshoot-policy.md': (
        [("my-image'\n", "my-image \\\n"), ("'192.2.2.2'--destination-port", "'192.2.2.2' --destination-port")],
        "the example has an unmatched `'` after `my-image` and no space before `--destination-port`; the runnable form "
        'replaces the quote with a line continuation and adds the space'),
}
# EXAMPLES 節の `$ gcloud ...` 形ではない本文中の例（環境変数の代入・変数・削除パイプ）で、そのままでは意図どおり動かないもの。
# ファイル名 → (実行可能形のコマンド列, Notes の訂正理由)。help 本文は verbatim のまま、最初の GA ブロックの後ろに実行可能形を置く
EXTRA = {
    **{f'container-{g}-scopes-update.md': ([f'gcloud container {g} scopes update SCOPE_NAME --default-upgrade-soaking=7d'],
        'the `--default-upgrade-soaking` description gives the example `gcloud container {g} scopes update SCOPE_NAME default-upgrade-soaking=7d` '
        'without the leading `--`, so `default-upgrade-soaking=7d` would be parsed as an extra positional argument; the flag in the SYNOPSIS and '
        'FLAGS is `--default-upgrade-soaking`, and the runnable form uses `--default-upgrade-soaking=7d`. The `--remove-upgrade-soaking-overrides` '
        'description also refers to `--add_upgrade_soaking_override`; the flag is `--add-upgrade-soaking-override`'.format(g=g),
        f'gcloud container {g} scopes update') for g in ('fleet', 'hub')},
    'redis-clusters-backup-collections.md': (['gcloud redis clusters backup-collections describe my-backup-collection --region=us-central1'],
        'the `describe` example starts with the unexpanded template `{commmand}` instead of the command name; the runnable form uses `gcloud redis clusters backup-collections describe`',
        'gcloud redis clusters backup-collections describe'),
    'firestore-export.md': (["gcloud firestore export gs://mybucket/my/path --namespace-ids='customers','orders'"],
        "the `--namespace-ids` flag description gives the example `gcloud firestore export --namespaces-ids='customers','orders'`, but the flag is `--namespace-ids` (as in the SYNOPSIS and FLAGS); gcloud 593.0.0 rejects `--namespaces-ids` as an unrecognized argument. The runnable form uses `--namespace-ids` and adds the required `OUTPUT_URI_PREFIX` (`gs://mybucket/my/path`, as in the EXAMPLES section)"),
    'firestore-import.md': (["gcloud firestore import gs://mybucket/my/path --namespace-ids='customers','orders'"],
        "the `--namespace-ids` flag description gives the example `gcloud firestore import --namespaces-ids='customers','orders'`, but the flag is `--namespace-ids` (as in the SYNOPSIS and FLAGS); gcloud 593.0.0 rejects `--namespaces-ids` as an unrecognized argument. The runnable form uses `--namespace-ids` and adds the required `INPUT_URI_PREFIX` (`gs://mybucket/my/path`, as in the EXAMPLES section)"),
    'firestore-bulk-delete.md': (["gcloud firestore bulk-delete --namespace-ids='customers','orders'"],
        "the `--namespace-ids` flag description gives the example `gcloud firestore bulk-delete --namespaces-ids='customers','orders'`, but the flag is `--namespace-ids` (as in the SYNOPSIS and FLAGS); gcloud 593.0.0 rejects `--namespaces-ids` as an unrecognized argument. The runnable form uses `--namespace-ids`"),
    'storage-buckets-create.md': (['cat > ip-filter.json <<\'EOF\'\n{\n  \"mode\": \"Enabled\",\n  \"publicNetworkSource\": { \"allowedIpCidrRanges\": [\"203.0.113.0/24\"] },\n  \"vpcNetworkSources\": [\n    {\n      \"network\": \"projects/PROJECT_NAME/global/networks/NETWORK_NAME\",\n      \"allowedIpCidrRanges\": [\"10.0.0.0/24\"]\n    }\n  ]\n}\nEOF\ngcloud storage buckets create gs://my-bucket --ip-filter-file=ip-filter.json'],
        'the `--ip-filter-file` JSON example ends the `vpcNetworkSources` array with a trailing comma after the last element, which is not valid JSON; the runnable form writes the file without it. It also replaces the allow-all range `0.0.0.0/0` with example ranges (`203.0.113.0/24`, a documentation range, and `10.0.0.0/24`); list the ranges that must reach the bucket, since an enabled IP filter blocks requests from every other address'),
    'storage-buckets-update.md': (['cat > ip-filter.json <<\'EOF\'\n{\n  \"mode\": \"Enabled\",\n  \"publicNetworkSource\": { \"allowedIpCidrRanges\": [\"203.0.113.0/24\"] },\n  \"vpcNetworkSources\": [\n    {\n      \"network\": \"projects/PROJECT_NAME/global/networks/NETWORK_NAME\",\n      \"allowedIpCidrRanges\": [\"10.0.0.0/24\"]\n    }\n  ]\n}\nEOF\ngcloud storage buckets update gs://my-bucket --ip-filter-file=ip-filter.json'],
        'the `--ip-filter-file` JSON example ends the `vpcNetworkSources` array with a trailing comma after the last element, which is not valid JSON; the runnable form writes the file without it. It also replaces the allow-all range `0.0.0.0/0` with example ranges (`203.0.113.0/24`, a documentation range, and `10.0.0.0/24`); list the ranges that must reach the bucket, since an enabled IP filter blocks requests from every other address'),
    'storage-batch-operations.md': (['cat > acl-updates.yaml <<\'EOF\'\ngrants:\n- entity: group-storage-readers@example.com\n  role: READER\nremove_entities:\n- allUsers\nEOF\ngcloud storage batch-operations jobs create my-job \\\n    --bucket=my-bucket \\\n    --included-object-prefixes=prefix1 \\\n    --set-object-acls-from-file=acl-updates.yaml'],
        'the `--set-object-acls-from-file` format and example are flattened by `gcloud help` into lines such as `+ entity: ENTITY role: ROLE remove_entities:`, which is not valid YAML; the gcloud 593.0.0 source lists `grants` as a sequence of `entity` / `role` mappings and `remove_entities` as a sequence of entities. The runnable form writes that structure to a file and passes it to `jobs create`; it grants `READER` to an example group (`group-storage-readers@example.com`) instead of `allAuthenticatedUsers`, which would let every signed-in Google account read the objects', 'gcloud storage batch-operations jobs create'),
    'topic-endpoint-override.md': (['CLOUDSDK_API_ENDPOINT_OVERRIDES_STORAGE=https://storage-vialink1.p.googleapis.com/ \\\n    gcloud storage objects list gs://my-bucket'],
        'the environment-variable example puts the assignment and the `gcloud` command on separate lines, so the variable is not exported to `gcloud`; the runnable form sets it on the same command line'),
    'topic-offline-help.md': (['HTML_DIR="<some-local-directory>"\ngcloud meta generate-help-docs --html-dir="${HTML_DIR}"'],
        'the example expands `$HTML_DIR` unquoted, which splits a path that contains spaces; the runnable form quotes it'),
    'topic-uninstall.md': (['find ~/Library/Caches/ -type d -name "google-cloud-sdk" -prune -exec rm -r {} +'],
        'the cache-cleanup example pipes `find` into plain `xargs rm -r`, which splits paths that contain spaces and can delete unrelated directories; the runnable form uses `find -exec`, which passes each path intact'),
    'auth-print-access-token.md': (['curl -H "X-Goog-User-Project: your-project" \\\n    -H "Authorization: Bearer $(gcloud auth print-access-token)" \\\n    https://foo.googleapis.com'],
        'the `curl` example that sends `Authorization: Bearer` with an access token passes the host `foo.googleapis.com` without a scheme, so curl uses plain HTTP and would send the token unencrypted; the runnable form uses `https://foo.googleapis.com` (replace `foo` with the API host)'),
    'auth-application-default.md': (['curl -H "X-Goog-User-Project: your-project" \\\n    -H "Authorization: Bearer $(gcloud auth application-default print-access-token)" \\\n    https://foo.googleapis.com'],
        'the `curl` example that sends `Authorization: Bearer` with an access token passes the host `foo.googleapis.com` without a scheme, so curl uses plain HTTP and would send the token unencrypted; the runnable form uses `https://foo.googleapis.com` (replace `foo` with the API host)'),
}
# 非推奨のコマンド（help の DESCRIPTION に (DEPRECATED) とあるもの）。ファイル名 → Notes の 1 行
DEPRECATED = {
    'cloud-shell-get-mount-command.md': 'Deprecated: the 593.0.0 help marks `gcloud cloud-shell get-mount-command` as deprecated and to be removed in a future release; use `gcloud cloud-shell scp` or `gcloud cloud-shell ssh` instead',
    'docker.md': 'Deprecated: the 593.0.0 help marks `gcloud docker` as deprecated (not supported for Docker client versions above 18.03); use `gcloud auth configure-docker` to set gcloud as a Docker credential helper and run `docker` directly. Container Registry (`gcr.io`), which this command targets, is shut down; current registries are in Artifact Registry',
}
# 破壊的な例を含むページの警告（Notes に 1 行）。ファイル名 → 文
WARN = {
    'compute-firewall-policies-rules.md': 'Incomplete example: the `gcloud compute firewall-policies rules create` example omits `--layer4-configs`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --layer4-configs: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-network-firewall-policies-rules.md': 'Incomplete example: the `gcloud compute network-firewall-policies rules create` example omits `--layer4-configs`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --layer4-configs: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-network-firewall-policies-mirroring-rules.md': 'Incomplete example: the `gcloud compute network-firewall-policies mirroring-rules create` example omits `--layer4-configs`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --layer4-configs: Must be specified."); the `gcloud compute network-firewall-policies mirroring-rules update` example omits `--global-firewall-policy`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --global-firewall-policy: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-instances-attach-disk.md': 'Incomplete example: the `gcloud compute instances attach-disk` example omits `--disk`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --disk: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-interconnects-wire-groups-create.md': 'Incomplete example: the `gcloud compute interconnects wire-groups create` example omits `--bandwidth-allocation`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --bandwidth-allocation: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-interconnects-wire-groups-list.md': 'Incomplete example: the `gcloud compute interconnects wire-groups list` example omits `--cross-site-network`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --cross-site-network: Must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-preview-features.md': 'Incomplete example: the `gcloud compute preview-features update` example omits `--rollout-plan` or `--custom-rollout-plan`, which the SYNOPSIS requires (gcloud 593.0.0: "Exactly one of (--custom-rollout-plan | --rollout-plan) must be specified."). Add the required flag (see FLAGS on this page)',
    'compute-tpus-tpu-vm-create.md': 'Incomplete example: the `gcloud compute tpus tpu-vm create` example omits `--version`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --version: Must be specified."). Add the required flag (see FLAGS on this page)',
    'oracle-database-operations.md': 'Incomplete example: the `gcloud oracle-database operations list` example omits `--location`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --location: Must be specified."). Add the required flag (see FLAGS on this page)',
    'spanner-backup-schedules.md': 'Choice values: the `update` example passes `--encryption-type=GOOGLE_DEFAULT_ENCRYPTION` while the flag lists `google-default-encryption`; gcloud lowercases a choice value and turns `_` into `-` before matching, so both spellings select the same choice (checked with gcloud 593.0.0: both pass argument parsing, while `--encryption-type=BOGUS_VALUE` fails with "Invalid choice: \'bogus-value\'"). The example needs no change',
    'netapp-volumes-create.md': 'Deprecated flag: the SMB example passes `--snap-reserve=0.1`, which the 593.0.0 help marks as deprecated ("The snap-reserve option is deprecated"); it is kept as in the help example and can be omitted',
    'storage-buckets-create.md': 'Relocation: the `--location` description says a bucket\'s location cannot be changed after creation; '
        'Cloud Storage bucket relocation (`gcloud storage buckets relocate`, see `storage-buckets-relocate.md`) can move an existing bucket '
        'to another location, and it is available only when Storage Intelligence is configured (see `cloud-storage-basics/locations.md`); '
        'otherwise copy the data to a new bucket in the other location',
    'storage-rm.md': 'Destructive: `gcloud storage rm --recursive gs://BUCKET/` deletes every object version in the bucket and then the bucket itself; run `gcloud storage ls --recursive` on the same URL first and target a disposable bucket when trying the examples',
    'storage-rsync.md': 'Destructive: `--delete-unmatched-destination-objects` deletes destination objects (or local files) that are absent from the source; run the same command with `--dry-run` first',
    'run-compose.md': 'Public access: `--allow-unauthenticated` lets anyone on the internet invoke the deployed services (see https://docs.cloud.google.com/run/docs/authenticating/public); use it only for intentionally public services and omit it otherwise',
}
_GDC_REQ = ('Incomplete example: the `{c}` example gives only the {what} and `--location`; gcloud 593.0.0 rejects it ("{err}"), because the SYNOPSIS '
            'requires {req}. Use the SYNOPSIS and flags on this page to complete the command')
# Policy Controller は製品ごと非推奨（help 本文には記載が無い）。fleet / hub 両系統の全ページに同じ告知を置く
_PC_DEP = ('Deprecated product: "Policy Controller is deprecated as of November 12, 2026, and reaches end of support on December 31, 2027. '
           'In version 1.39 and later, Google Kubernetes Engine (GKE) clusters don\'t support Policy Controller." Migrate admission policies to '
           'Kubernetes ValidatingAdmissionPolicies or self-managed OPA Gatekeeper (see `config-sync-policy/policy-controller-deprecation.md`; '
           'https://docs.cloud.google.com/kubernetes-engine/docs/deprecations/policy-controller, retrieved 2026-11-16)')
WARN.update({f'container-{g}-policycontroller-{c}.md': _PC_DEP for g in ('fleet', 'hub')
             for c in ('content', 'deployment', 'describe', 'detach', 'disable', 'enable', 'suspend', 'update')})
WARN.update({
    'oracle-database-db-systems.md': ('Incorrect example: the `create` examples pass `--properties-db-home-db-version` and `--properties-db-system-initial-storage-size`, which are not flags of this command; '
        'gcloud 593.0.0 rejects them ("unrecognized arguments: --properties-db-home-db-version=xx.0.0.0 (did you mean \'--properties-db-version\'?) --properties-db-system-initial-storage-size=1000 '
        '(did you mean \'--properties-initial-data-storage-size-gb\'?)"). Build the command from the SYNOPSIS and flags on this page'),
})
WARN.update({
    'container-bare-metal-admin-clusters.md': _GDC_REQ.format(c='create', what='cluster name', err='Exactly one of --control-plane-node-configs must be specified',
        req='`--version`, the control plane node configuration (`--control-plane-node-configs`), the control plane load balancer flags and the network flags'),
    'container-bare-metal-clusters-1.md': _GDC_REQ.format(c='create', what='cluster name', err='Exactly one of (--enable-manual-lb | [--bgp-address-pools ...]) ... must be specified',
        req='`--admin-cluster-membership`, `--version`, a load balancer mode (`--enable-manual-lb`, the BGP flags or the MetalLB flags), the control plane node configuration and the network flags'),
    'container-bare-metal-node-pools.md': _GDC_REQ.format(c='create', what='node pool name, `--cluster`', err='Exactly one of --node-configs must be specified',
        req='the node configuration (`--node-configs`, for example `--node-configs=node-ip=NODE_IP`)'),
    'container-vmware-clusters-1.md': _GDC_REQ.format(c='create', what='cluster name', err='Exactly one of (--metal-lb-config-address-pools | ... | [--f5-config-address ...]) must be specified',
        req='`--admin-cluster-membership`, `--version`, `--control-plane-vip` / `--ingress-vip` and a load balancer configuration (MetalLB address pools, the manual node ports, or the F5 BIG-IP flags)'),
    'container-vmware-node-pools.md': _GDC_REQ.format(c='create', what='node pool name, `--cluster`', err='argument (--image-type : ...): Must be specified',
        req='the node configuration (`--image-type`, optionally with `--boot-disk-size`, `--cpus`, `--memory`, `--replicas` and the other flags of that group)'),
})
EXPIRY = re.compile(r'timestamp\("(\d{4})-01-01T00:00:00Z"\),title=expires_end_of_(\d{4})')


# cluster-director clusters create / update の help 例は、ストレージ参照を名前だけで渡し（定義は id=...,name=... の辞書）、
# 定義に無いキー（lustre=）と nodeSetIds の大小違い（nodesetIds）を使う。SYNOPSIS とフラグ定義に合わせる
_CD_STORAGE_WHY = ('the create example passes the storage flags without the `id` key that the flag definitions on this page list (`--create-filestores`, '
                   '`--create-buckets` and `--create-lustres`: "Required fields: + id + name ..."; `--filestores`, `--buckets` and `--lustres` take `[id=ID],[name=NAME]`), '
                   'and passes only a name to `--filestores`, `--buckets` and `--lustres`; the runnable form adds `id=` (the resource name\'s last segment) and writes the existing resources as `id=...,name=...`')
_CD_LUSTRE_WHY = ('the update example passes `--add-new-lustre-instances=lustre=...`, a key the flag does not define (`[capacityGb=...],[description=...],[filesystem=...],[id=ID],[name=NAME],'
                  '[perUnitStorageThroughput=...]`, "Required fields: + id + name + capacityGb + filesystem"), and passes only a name to `--add-lustre-instances` (`[id=ID],[name=NAME]`); '
                  'the runnable form uses `id=lustre1,name=...` and `id=lustre0,name=...`')
_CD_NODESET_WHY = ('the partition examples write the key as `nodesetIds`, while the SYNOPSIS, the Shorthand Example and the JSON Example of the partition flags use `nodeSetIds`; '
                   'the runnable form uses `nodeSetIds`')
FILE_FIXES += [
    (re.compile(r'^cluster-director-clusters-1\.md$'), re.compile(r'--create-(filestores|lustres)=name=locations/us-central1-a/instances/(\w+)'),
     r'--create-\1=id=\2,name=locations/us-central1-a/instances/\2', _CD_STORAGE_WHY),
    (re.compile(r'^cluster-director-clusters-1\.md$'), re.compile(r'--(filestores|lustres)=locations/us-central1-a/instances/(\w+)'),
     r'--\1=id=\2,name=locations/us-central1-a/instances/\2', _CD_STORAGE_WHY),
    (re.compile(r'^cluster-director-clusters-1\.md$'), re.compile(r'--create-buckets=name=(\w+)'), r'--create-buckets=id=\1,name=\1', _CD_STORAGE_WHY),
    (re.compile(r'^cluster-director-clusters-1\.md$'), re.compile(r'--buckets=(\w+)'), r'--buckets=id=\1,name=\1', _CD_STORAGE_WHY),
    (re.compile(r'^cluster-director-clusters-2\.md$'), re.compile(r'--add-new-lustre-instances=lustre=locations/us-central1-a/instances/(\w+)'),
     r'--add-new-lustre-instances=id=\1,name=locations/us-central1-a/instances/\1', _CD_LUSTRE_WHY),
    (re.compile(r'^cluster-director-clusters-2\.md$'), re.compile(r'--add-lustre-instances=locations/us-central1-a/instances/(\w+)'),
     r'--add-lustre-instances=id=\1,name=locations/us-central1-a/instances/\1', _CD_LUSTRE_WHY),
    (re.compile(r'^cluster-director-clusters-[12]\.md$'), re.compile(r'\bnodesetIds='), 'nodeSetIds=', _CD_NODESET_WHY),
]


FILE_FIXES += [
    (re.compile(r'^compute-diagnose\.md$'), re.compile(r'(diagnose export-logs example-instance) --zone=us-central1$'), r'\1 --zone=us-central1-a',
     'the `export-logs` example passes `--zone=us-central1`, which is a region, not a zone (`--zone=ZONE` is the zone of the instance); the runnable form uses `--zone=us-central1-a` (use the zone of your VM)'),
]


FILE_FIXES += [
    (re.compile(r'^compute-disks-update\.md$'), re.compile(r'--replace-licenses='), '--remove-licenses=',
     'the "To remove licenses from the disk" example passes `--replace-licenses`, which is not a flag of this command (the SYNOPSIS and FLAGS define `--append-licenses`, `--remove-licenses` and `--replace-license`); the runnable form uses `--remove-licenses`, the flag whose description says the listed licenses "will be removed"'),
]


FILE_FIXES += [
    (re.compile(r'^oracle-database-exascale-db-storage-vaults\.md$'), re.compile(r'--total-size-gbs='), '--exascale-db-storage-details-total-size-gbs=',
     'the `create` example passes `--total-size-gbs=1000`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --total-size-gbs=1000"); the SYNOPSIS flag for "The total storage allocation for the ExascaleDbStorageVault, in gigabytes (GB)" is `--exascale-db-storage-details-total-size-gbs`, which the runnable form uses'),
    (re.compile(r'^oracle-database-goldengate-connections-1\.md$'), re.compile(r'(goldengate-connections create my-connection --location=us-east4) --display-name='), r'\1 --properties-display-name=',
     'the `create` example passes `--display-name`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --display-name=my connection (did you mean \'--properties-display-name\'?)"); the runnable form uses `--properties-display-name`, the flag in the SYNOPSIS'),
]


FILE_FIXES += [
    (re.compile(r'^compute-migration-machine-image-imports\.md$'), re.compile(r'--image-name='), '--machine-image-name=',
     'the `create` example passes `--image-name`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --image-name=... (did you mean \'--machine-image-name\'?)"); the runnable form uses `--machine-image-name`, the flag in the SYNOPSIS'),
]


FILE_FIXES += [
    (re.compile(r'^compute-future-reservations\.md$'), re.compile(r'^(gcloud compute future-reservations list) my-future-reservation$'), r'\1',
     'the `list` example ("To list all Compute Engine future reservations") passes the positional argument `my-future-reservation`, but the `list` SYNOPSIS takes no positional arguments; the runnable form drops it (use `--filter` to narrow the list)'),
]


FILE_FIXES += [
    (re.compile(r'^compute-images-import\.md$'), re.compile(r'^(gcloud compute images import \S+)'), r'\1 --cmd-deprecated',
     'the examples omit `--cmd-deprecated`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --cmd-deprecated: Must be specified."); the runnable form adds it'),
    (re.compile(r'^compute-machine-images\.md$'), re.compile(r'^(gcloud compute machine-images import \S+)'), r'\1 --cmd-deprecated',
     'the `import` example omits `--cmd-deprecated`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --cmd-deprecated: Must be specified."); the runnable form adds it'),
    (re.compile(r'^compute-images-add-iam-policy-binding\.md$'), re.compile(r"(--member='user:test-user@gmail\.com') --role='roles/editor'$"), r"\1 --role='roles/compute.securityAdmin'",
     'the first example is described as adding a binding "for the role of \'roles/compute.securityAdmin\'" but passes `--role=\'roles/editor\'`; the runnable form uses `roles/compute.securityAdmin`, the role the description names'),
]


FILE_FIXES += [
    (re.compile(r'^compute-instance-groups-managed-create-instance\.md$'), re.compile(r'/zones/europe-west4/disks/disk-1'), '/zones/europe-west4-a/disks/disk-1',
     'the disk URL in `--stateful-disk` uses `zones/europe-west4`, which is a region, not a zone; the runnable form uses `zones/europe-west4-a` (use the zone of the disk, which must be in the group\'s region `europe-west4`)'),
    (re.compile(r'^compute-instance-groups-managed-instance-configs\.md$'), re.compile(r'(--region=europe-west4 .*source=projects/my-project/)zones/us-central1-a/'), r'\1zones/europe-west4-a/',
     'the `create` and `update` stateful-disk examples target a group in `--region=europe-west4` but attach a disk from `zones/us-central1-a`; a zonal disk can only be attached to a VM in its own zone, so the runnable form uses `zones/europe-west4-a` (use the zone of the instance)'),
    (re.compile(r'^compute-instance-groups-managed-instance-configs\.md$'), re.compile(r'--remove-stateful-internal-ips=nic0$'), '--remove-stateful-external-ips=nic0',
     'the `update` example described as removing "a stateful external IP that\'s defined in network interface nic0" passes `--remove-stateful-internal-ips=nic0`, which removes the stateful internal IP instead; the runnable form uses `--remove-stateful-external-ips=nic0`'),
]


# --[no-]disabled の "Use --disabled to enable and --no-disabled to disable" は gcloud の真偽フラグ定型文（フラグを有効にする = 規則を無効化）で、規則の有効・無効と逆に読める
for _f in ('compute-network-firewall-policies-rules.md', 'compute-network-firewall-policies-mirroring-rules.md'):
    PROSE[_f] += ('. The `--[no-]disabled` description in `create` and `update` ends with "Use --disabled to enable and --no-disabled to disable", '
                  'which reads the opposite of its first sentence ("Use this flag to disable the rule"): `--disabled` disables the rule (it no longer affects traffic), '
                  'and `--no-disabled` enables it')


FILE_FIXES += [
    (re.compile(r'^compute-networks-vpc-access-(connectors|operations)\.md$'), re.compile(r'--region=us-central$'), '--region=us-central1',
     'the `describe` example says the resource is "in region us-central1" but passes `--region=us-central`, which is not a region; the runnable form uses `--region=us-central1`'),
]


FILE_FIXES += [
    (re.compile(r'^compute-routers-nats-(list|rules)\.md$'), re.compile(r'--region=us-central1\.$'), '--region=us-central1',
     'the `list` example ends with the sentence period attached to the region (`--region=us-central1.`), which gcloud would pass as the region; the runnable form drops the period'),
]


FILE_FIXES += [
    (re.compile(r'^compute-security-policies-add-layer7-ddos-defense-threshold-config\.md$'),
     re.compile(r'--traffic-granularity-configs=(type=HTTP_HEADER_HOST,\s*value=www\.my-test-host\.com;type=HTTP_PATH,enableEachUniqueValue=true)'),
     "--traffic-granularity-configs='type=HTTP_HEADER_HOST,value=www.my-test-host.com;type=HTTP_PATH,enableEachUniqueValue=true'",
     'the `--traffic-granularity-configs` value contains an unquoted `;`, which the shell treats as a command separator (gcloud would receive only the `HTTP_HEADER_HOST` config); the runnable form quotes the whole value'),
]


# --add-advertisement-ranges の説明の使用例が SYNOPSIS に無い --advertisement-ranges を使っている（routers update / update-bgp-peer）
_ADV = ('the `--add-advertisement-ranges` description gives its examples as "--advertisement-ranges=192.168.10.0/24" and "--advertisement-ranges=192.168.10.0/24=my-networks", '
        'but the SYNOPSIS has no `--advertisement-ranges` flag (only `--set-advertisement-ranges`, `--add-advertisement-ranges` and `--remove-advertisement-ranges`); '
        'to append ranges, use `--add-advertisement-ranges=192.168.10.0/24` (or `--add-advertisement-ranges=192.168.10.0/24=my-networks`)')
PROSE['compute-routers-update.md'] = _ADV
PROSE['compute-routers-update-bgp-peer.md'] += '. In addition, ' + _ADV


PROSE['compute-sole-tenancy-node-templates.md'] = (
    'the `--cpu-overcommit-type` description of `create` says "To overcommit CPUs on a VM, set --cpu-overcommit-type equal to either standard or none", '
    'but `standard` is not a valid value (the same description lists "enabled, none", and gcloud 593.0.0 rejects `standard`: "Valid choices are [enabled, none]"); '
    'to overcommit CPUs, set `--cpu-overcommit-type=enabled`')


FILE_FIXES += [
    (re.compile(r'^compute-url-maps-add-path-matcher\.md$'), re.compile(r"--new-hosts=example\.com '\*\.example\.com'"), "--new-hosts='example.com,*.example.com'",
     'the example passes the second host as a separate argument (`--new-hosts=example.com \'*.example.com\'`), so `*.example.com` becomes an extra positional argument; `--new-hosts` takes a comma-separated list (`--new-hosts=NEW_HOST,[NEW_HOST,...]`), so the runnable form uses `--new-hosts=\'example.com,*.example.com\'`'),
    (re.compile(r'^compute-url-maps-add-path-matcher\.md$'), re.compile(r'/search/\*=search_service,'), '/search/*=search-service,',
     'the example text names the backend service "search-service" but the path rule uses `search_service`; the runnable form uses `search-service`'),
]


FILE_FIXES += [
    (re.compile(r'^oracle-database-autonomous-databases-2\.md$'), re.compile(r'--properties-local-data-guard-enabled=true\b'), '--properties-local-data-guard-enabled',
     '`--[no-]properties-local-data-guard-enabled` is a boolean flag that takes no value (gcloud 593.0.0 rejects `--properties-local-data-guard-enabled=true`: "ignored explicit argument \'true\'"); the runnable form uses `--properties-local-data-guard-enabled` to enable Local Data Guard'),
    (re.compile(r'^oracle-database-autonomous-databases-2\.md$'), re.compile(r'--properties-local-data-guard-enabled=false\b'), '--no-properties-local-data-guard-enabled',
     'for the same reason, the disable example uses `--no-properties-local-data-guard-enabled` instead of `--properties-local-data-guard-enabled=false`'),
]


# oracle-database の EXAMPLES は列挙フラグに API の大文字名（LICENSE_INCLUDED 等）を渡す。gcloud は受理するが、help の許容値は小文字ハイフン形
_ORA_ENUM = re.compile(r'(--(?:properties-license-type|properties-db-workload|encryption-key-provider|properties-shape-attribute)=)([A-Z][A-Z_]*)\b')
FILE_FIXES += [
    (re.compile(r'^oracle-database-'), _ORA_ENUM, lambda m: m.group(1) + m.group(2).lower().replace('_', '-'),
     'the example passes the API enum name in uppercase (for example `LICENSE_INCLUDED`, `DW`, `GOOGLE_MANAGED`, `SMART_STORAGE`), while the flag description lists the choices in lowercase (`license-included`, `dw`, `google-managed`, `smart-storage`); the runnable form uses the documented lowercase choices (gcloud 593.0.0 also accepts the uppercase names)'),
    (re.compile(r'^oracle-database-'), re.compile(r'projects/my-project/locations/global/networks/'), 'projects/my-project/global/networks/',
     'the example gives the VPC network as `projects/my-project/locations/global/networks/default`, but the `--network` resource format in the same help is `projects/{project}/global/networks/{network}`; the runnable form uses `projects/my-project/global/networks/default`'),
]


FILE_FIXES += [
    (re.compile(r'^oracle-database-cloud-vm-clusters\.md$'), re.compile(r'(cloud-vm-clusters create my-instance) '), r'\1 --exadata-infrastructure=my-exadata-infrastructure ',
     'the `create` examples omit `--exadata-infrastructure`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --exadata-infrastructure: Must be specified."); the runnable form adds `--exadata-infrastructure=my-exadata-infrastructure` (an example ID; the flag takes the ID or the fully qualified name of an existing Exadata Infrastructure in the same `--location`). The resource format line in the help spells the collection `cloudExadataInfrastuctures/{cloud_extradata_infrastructure}`; the REST resource name is `projects/{project}/locations/{location}/cloudExadataInfrastructures/{cloud_exadata_infrastructure}`'),
]


# GoldenGate / odb-subnets の例も列挙フラグに大文字の API 名を渡す（_ORA_ENUM とは別フラグ。収録済みページの Notes を変えないよう別エントリ）
_ORA_ENUM2 = re.compile(r'(--(?:properties-license-model|maintenance-window-day|purpose|oracle-connection-properties-session-mode|properties-connection-type|properties-routing-method)=)("?)([A-Z][A-Z0-9_]*)\2(?=[\s\\]|$)')
FILE_FIXES += [
    (re.compile(r'^oracle-database-'), _ORA_ENUM2, lambda m: m.group(1) + m.group(2) + m.group(3).lower().replace('_', '-') + m.group(2),
     'the example passes enum choices as uppercase API names (for example `LICENSE_INCLUDED`, `MONDAY`, `CLIENT_SUBNET`), while the flag descriptions list the choices in lowercase with hyphens (`license-included`, `monday`, `client-subnet`); the runnable form uses the documented lowercase choices (gcloud 593.0.0 also accepts the uppercase names). Flags whose description gives no fixed list of choices (such as `--properties-deployment-type` and `--properties-environment-type`) keep the official values'),
    (re.compile(r'^oracle-database-goldengate-deployments\.md$'), re.compile(r'--ogg-data-deployment="my-ogg-deployment"'), '--ogg-data-deployment="myOggDeployment"',
     'the example sets `--ogg-data-deployment="my-ogg-deployment"`, but the flag description says the name "must contain only alphanumeric characters and must start with a letter"; the runnable form uses `myOggDeployment`'),
]



# 説明文中の使用例が存在しないフラグ名を使っている（収録済みスキル。gcloud 593.0.0 で unrecognized arguments を確認）
PROSE['transfer-agent-pools.md'] = (
    'the `--names` description of `list` says "Separate multiple names with commas (e.g., --name=foo,bar)", '
    'but there is no `--name` flag (gcloud 593.0.0: "unrecognized arguments: --name=foo,bar (did you mean \'--names\'?)"); use `--names=foo,bar`, as in the EXAMPLES')
PROSE['transfer-operations.md'] = (
    'the `--operation-names` description of `list` gives the example "--operation-names-name=foo,bar", '
    'but there is no `--operation-names-name` flag (gcloud 593.0.0: "unrecognized arguments: --operation-names-name=foo,bar (did you mean \'--operation-names\'?)"); '
    'use `--operation-names=foo,bar`, as in the EXAMPLES')
PROSE['container-clusters-update-1.md'] += '. In addition, ' + (
    'the `--node-locations` description of `gcloud container clusters update` says "if you specify --num-nodes=4 and choose two locations, 8 nodes will be created", '
    'but `--num-nodes` is not in this command\'s SYNOPSIS (gcloud 593.0.0: "unrecognized arguments: --num-nodes=4"); '
    'do not pass `--num-nodes` to `clusters update`')

# ---- gcp-networking（dns / edge-cloud / network-connectivity / network-security / network-services / service-directory / service-extensions）----
# 2026-11-17 の実行監査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した例の訂正。ファイル名はすべて gcp-networking にだけ存在する
# リソースの属性（--location / --hub 等）をプロパティで補えない例は、同じページの別の例の値で補う（backup-dr describe の前例）。
# 同じページに値が無いものは WARN に回す
def _net_req(ex, flags, attr, src):
    _fl = [f'`{f.split("=")[0]}`' for f in flags.split()]
    _names = ', '.join(_fl[:-1]) + (' and ' if len(_fl) > 1 else '') + _fl[-1]
    _it = 'them' if len(_fl) > 1 else 'it'
    return (f'the {ex} example omits {_names}, which the SYNOPSIS requires for the resource (no property sets {_it}); gcloud 593.0.0 fails with '
            f'"Failed to find attribute [{attr}]" without {_it}, so the runnable form adds `{flags}`, {src}')


_NET_SP = re.compile(r'^(gcloud network-security security-profiles (?:custom-intercept|custom-mirroring|threat-prevention|url-filtering|wildfire-analysis) [a-z-]+ [a-z][a-z0-9-]*)(?= |$)(?!.*--(?:organization|project|location)=)')
_NET_SP_WHY = ('the example gives only the security profile name; the SYNOPSIS is `(SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)`, and gcloud 593.0.0 fails with '
               '"[security_profile] resource missing required data" because `--location` is set only by a fully specified name or the flag (and `--organization` only by a fully specified name or the flag); '
               'the runnable form adds `--organization=1234 --location=global`, values that other examples on this page use')
_NET_DEPLOY_PRE = ('the first `create` example puts `$ gcloud` on the same line as `run:`; the runnable form starts the command on its own line')
_NET_POS_DROP = ('the last `list` example passes `projects/my-project/locations/global/{coll}` as a positional argument, but the `list` SYNOPSIS takes no positional arguments '
                 '(gcloud 593.0.0: "unrecognized arguments: projects/my-project/locations/global/{coll}"); the runnable form drops it (to give the project and location, use '
                 '`--location=projects/my-project/locations/global` as in the previous example)')
FILE_FIXES += [
    (re.compile(r'^dns-record-sets-create\.md$'), re.compile(r'--routing_policy_(type|data)='), r'--routing-policy-\1=',
     'the routing-policy examples pass `--routing_policy_type` and `--routing_policy_data`, while the GA SYNOPSIS defines `--routing-policy-type` and `--routing-policy-data`; '
     'gcloud 593.0.0 rejects the underscore spellings in GA ("unrecognized arguments: --routing_policy_data flag is available in one or more alternate release tracks. ... '
     '(did you mean \'--routing-policy-data\'?)"), so the runnable form uses the hyphenated flags'),
    (re.compile(r'^dns-record-sets-create\.md$'), re.compile(r' --zone=routing-policy-test(?= )'), '',
     'the failover and geo-fencing examples pass `--zone` twice (`--zone=routing-policy-test` and `--zone=my_zone`), while their descriptions create the record-set "in my_zone"; '
     'the runnable form keeps only `--zone=my_zone`'),
    (re.compile(r'^dns-response-policies\.md$'), re.compile(r'^gcloud dns response-policies create beta '), 'gcloud dns response-policies create ',
     'the GKE-scoped `create` example, introduced with "run (alpha/beta)", is written `gcloud dns response-policies create beta myresponsepolicy`; gcloud 593.0.0 rejects it '
     '("unrecognized arguments: myresponsepolicy"). The GA SYNOPSIS lists `--gkeclusters` and `--location`, and the GA command parses without `beta`, so the runnable form drops `beta`'),
    (re.compile(r'^edge-cloud-networking-subnets\.md$'), re.compile(r'^gcloud edge-cloud networking subnets create (?=.*--bonding-type=)'), 'gcloud alpha edge-cloud networking subnets create ',
     'the `create` example passes `--bonding-type=bonded`, which the GA SYNOPSIS does not list (gcloud 593.0.0: "--bonding-type flag is available in one or more alternate release tracks. '
     'Try: gcloud alpha edge-cloud networking subnets create --bonding-type"); the `gcloud alpha edge-cloud networking subnets create` SYNOPSIS on this page lists '
     '`[--bonding-type=BONDING_TYPE]`, so the runnable form runs the alpha command'),
    (re.compile(r'^network-connectivity-hubs-groups\.md$'), re.compile(r'^(gcloud network-connectivity hubs groups describe my-group)$'), r'\1 --hub=my-hub',
     _net_req('`describe`', '--hub=HUB_ID', 'hub', 'the hub placeholder of the other examples on this page')),
    (re.compile(r'^network-connectivity-hubs-route-tables\.md$'), re.compile(r'^(gcloud network-connectivity hubs route-tables describe my-route-table)$'), r'\1 --hub=my-hub',
     _net_req('route table `describe`', '--hub=my-hub', 'hub', 'the hub of the `list` examples on this page')),
    (re.compile(r'^network-connectivity-hubs-route-tables\.md$'), re.compile(r'^(gcloud network-connectivity hubs route-tables routes describe my-route)$'), r'\1 --hub=my-hub --route_table=my-route-table',
     _net_req('route `describe`', '--hub=my-hub --route_table=my-route-table', 'hub', 'the values of the `routes list` examples on this page (the SYNOPSIS spells the flag `--route_table`)')),
    (re.compile(r'^network-connectivity-internal-ranges\.md$'), re.compile(r'--network="https://www\.googleapis\.com/compute/v1/projects/my-project/locations/global/networks/my-network"'), '--network=my-network',
     'the `create` example (and the `--network` flag description, which matches the Discovery document) writes the network as `https://www.googleapis.com/compute/v1/projects/my-project/locations/global/networks/my-network`, '
     'but a Compute Engine network URL has no `locations/` segment (`https://www.googleapis.com/compute/v1/projects/PROJECT/global/networks/NETWORK`); the runnable form passes `my-network`, '
     'the network ID form the flag description also lists'),
    (re.compile(r'^network-connectivity-hubs-(?:accept|reject)-spoke-update\.md$'), re.compile(r'--spoke="projects/spoke-project/locations/global/hubs/my-spoke"'), '--spoke="projects/spoke-project/locations/global/spokes/my-spoke"',
     'the example passes `--spoke="projects/spoke-project/locations/global/hubs/my-spoke"` (shown in the help text as `.../hubs/SPOKE_ID` after the placeholder adaptation), a hub path, although `--spoke` is the "URI of the spoke" (`projects/PROJECT/locations/LOCATION/spokes/SPOKE`, '
     'the form the `accept-spoke` / `reject-spoke` examples use); the runnable form uses `projects/PROJECT_ID/locations/global/spokes/SPOKE_ID`'),
    (re.compile(r'^network-connectivity-policy-based-routes\.md$'), re.compile(r'^(gcloud network-connectivity policy-based-routes list) my-pbr$'), r'\1',
     'the `list` example repeats the description and argument of the `describe` example ("To display details about a policy-based route named my-pbr"), but the `list` SYNOPSIS '
     'takes no positional arguments (gcloud 593.0.0: "unrecognized arguments: my-pbr"); the runnable form drops `my-pbr` (to show one route, run '
     '`gcloud network-connectivity policy-based-routes describe my-pbr`)'),
    (re.compile(r'^network-connectivity-regional-endpoints\.md$'), re.compile(r'\[(--enable-global-access)\]'), r'\1',
     'optional flags shown in square brackets in the example are written without the brackets'),
    (re.compile(r'^network-connectivity-spokes-gateways\.md$'), re.compile(r'^(gcloud network-connectivity spokes gateways advertised-routes create (?!.*--advertise-to-hub).*)$'), r'\1 --advertise-to-hub',
     'the `advertised-routes create` example omits `--advertise-to-hub`, which the SYNOPSIS and REQUIRED FLAGS list as required (gcloud 593.0.0: "Exactly one of --advertise-to-hub must be specified."); '
     'the flag takes no value ("The gateway should advertise this route toward the hub"), so the runnable form adds `--advertise-to-hub`'),
    (re.compile(r'^network-connectivity-transports\.md$'), re.compile(r'^(gcloud network-connectivity transports create (?!.*--region).*)$'), r'\1 --region=us-east4',
     'the `create` examples do not pass `--region`; gcloud 593.0.0 fails with "Failed to find attribute [region]" (the region is set only by a fully specified name or `--region`, '
     'and no property sets it), so the runnable form adds `--region=us-east4`, the region of the `delete` example on this page (use the region of your transport)'),
    (re.compile(r'^network-connectivity-transports\.md$'), re.compile(r'--hub projects/12345/locations/us-central1/hubs/my-hub'), '--hub projects/12345/locations/global/hubs/my-hub',
     'the hub example passes `--hub projects/12345/locations/us-central1/hubs/my-hub`; NCC hubs are global resources, and gcloud 593.0.0 rejects the regional path '
     '("Error parsing [hub]. Invalid value: projects/12345/locations/us-central1/hubs/my-hub"), so the runnable form uses `projects/12345/locations/global/hubs/my-hub`'),
    (re.compile(r'^network-connectivity-transports\.md$'), re.compile(r'(?<= )--profile(?= )'), '--remote-profile',
     'the `create` examples pass `--profile aws-us-east-1`, but the SYNOPSIS flag for the remote transport profile is `--remote-profile` (gcloud 593.0.0: '
     '"unrecognized arguments: --profile (did you mean \'--remote-profile\'?) aws-us-east-1"); the runnable form uses `--remote-profile`'),
    (re.compile(r'^network-management-vpc-flow-logs-configs\.md$'), re.compile(r'--subnet="(projects/\{project_id\}/regions/\{region\}/vpnTunnels/)'), r'--vpn-tunnel="\1',
     'the Cloud VPN tunnel example passes the tunnel URI `projects/{project_id}/regions/{region}/vpnTunnels/{vpn_tunnel_id}` to `--subnet`, which the FLAGS describe as the subnetwork '
     '("Traffic will be logged from VMs within the subnetwork"); the VPN tunnel flag is `--vpn-tunnel` ("Traffic will be logged from the VPN Tunnel. Format: '
     'projects/{project_id}/regions/{region}/vpnTunnels/{name}"), so the runnable form uses `--vpn-tunnel`'),
    (re.compile(r'^network-management-vpc-flow-logs-configs\.md$'), re.compile(r'(--subnet="projects/\{project_id\}/regions/\{region\}/)subnets/'), r'\1subnetworks/',
     'the subnet example writes `projects/{project_id}/regions/{region}/subnets/{subnet_id}`, but the `--subnet` description gives the format '
     '`projects/{project_id}/regions/{region}/subnetworks/{name}`, so the runnable form uses `subnetworks/`'),
    (re.compile(r'^network-management-connectivity-tests\.md$'), re.compile(r'(--source-instance=projects/my-project/zones/)us-west-1/'), r'\1us-west1-a/',
     'the `create` example writes the source instance as `projects/my-project/zones/us-west-1/instances/my-instance`; `us-west-1` is not a Compute Engine zone name '
     '(zones are named like `us-west1-a`), so the runnable form uses `us-west1-a` (use the zone of your instance)'),
    (re.compile(r'^network-services-multicast-domains\.md$'), re.compile(r'--connection-type=(SAME_VPC|NCC)\b'), lambda m: '--connection-type=' + m.group(1).lower().replace('_', '-'),
     'the `create` examples pass `--connection-type=SAME_VPC` and `--connection-type=NCC`, while the FLAGS say "CONNECTION_TYPE must be one of: connection-type-unspecified, ncc, same-vpc"; '
     'gcloud 593.0.0 also parses the uppercase spelling, but the runnable form uses the documented values `same-vpc` and `ncc`'),
    (re.compile(r'^network-security-(?:intercept|mirroring)-endpoint-groups\.md$'), re.compile(r'^(gcloud network-security (?:intercept|mirroring)-endpoint-groups update my-endpoint-group .*)--location=us-central1-a'), r'\1--location=global',
     'the `update` examples pass `--location=us-central1-a`, but the `create`, `describe` and `delete` examples on this page put `my-endpoint-group` in `--location=global` '
     '(`projects/my-project/locations/global/...EndpointGroups/my-endpoint-group`), so the `update` examples would not find the group those examples create; the runnable form uses `--location=global`'),
    (re.compile(r'^network-security-(?:intercept|mirroring)-deployments\.md$'), re.compile(r'(create projects/my-project/locations/)us-central1(/(?:intercept|mirroring)Deployments/)'), r'\1us-central1-a\2',
     'the `create` examples that give the deployment as a full resource name use `projects/my-project/locations/us-central1/...`, a region, but deployments are zonal: '
     'the other `create` examples on this page pass `--location=us-central1-a` ("in project my-project and zone us-central1-a"), and the `list` command describes its location as '
     '"Zone of the deployment"; the runnable form uses `locations/us-central1-a`'),
    (re.compile(r'^network-security-firewall-endpoint-associations\.md$'), re.compile(r'--network=projects/my-project/networks/global/myNetwork'), '--network=projects/my-project/global/networks/myNetwork',
     'the `create` example writes the network as `projects/my-project/networks/global/myNetwork`; `--network` is a `compute.networks` resource, whose path is '
     '`projects/{project}/global/networks/{network}` (gcloud 593.0.0 `association_flags.py` and the compute v1 resource registry), so the runnable form uses '
     '`projects/my-project/global/networks/myNetwork`'),
    (re.compile(r'^network-security-address-groups\.md$'), re.compile(r'--source=projects/other/locations/global/other-address-group'), '--source=projects/other/locations/global/addressGroups/other-address-group',
     'the `clone-items` example passes `--source=projects/other/locations/global/other-address-group`, which lacks the `addressGroups` collection segment; an address group is identified as '
     '`<containerType>/<containerId>/locations/<location>/addressGroups/<address-group-name>` (https://docs.cloud.google.com/firewall/docs/address-groups-firewall-policies, retrieved 2026-11-17), '
     'so the runnable form uses `projects/other/locations/global/addressGroups/other-address-group`'),
    (re.compile(r'^network-security-address-groups\.md$'), re.compile(r'^(gcloud network-security address-groups (?:add-items|clone-items|create|describe|remove-items|update) my-address-group)(?!.*--location)'),
     r'\1 --location=global', _net_req('`add-items`, `clone-items`, `create`, `describe`, `remove-items` and `update`', '--location=global', 'location',
                                       'the location of the `delete` and `list` examples on this page')),
    (re.compile(r'^network-security-org-address-groups\.md$'), re.compile(r'^(gcloud network-security org-address-groups (?:add-items|clone-items|create|describe|remove-items|update) my-address-group)(?!.*--location)'),
     r'\1 --location=global', _net_req('`add-items`, `clone-items`, `create`, `describe`, `remove-items` and `update`', '--location=global', 'location',
                                       'the location of the `delete` and `list` examples on this page')),
    (re.compile(r'^network-(?:security|services)-operations\.md$'), re.compile(r'^(gcloud network-(?:security|services) operations (?:cancel|describe|wait) OPERATION_NAME)$'), r'\1 --location=global',
     _net_req('`cancel`, `describe` and `wait`', '--location=global', 'location', 'the location of the `list` example on this page')),
    (re.compile(r'^network-services-service-lb-policies\.md$'), re.compile(r'^(gcloud network-services service-lb-policies update my-service-lb-policy)(?!.*--location)'), r'\1 --location=global',
     _net_req('`update`', '--location=global', 'location', 'the location of the other examples on this page')),
    (re.compile(r'^service-extensions-wasm-plugin-versions\.md$'), re.compile(r'^(gcloud service-extensions wasm-plugin-versions (?:delete|describe) my-plugin-version)$'), r'\1 --wasm-plugin=my-plugin',
     _net_req('`delete` and `describe`', '--wasm-plugin=my-plugin', 'wasm-plugin', 'the plugin of the `create` example on this page (the location falls back to `global`: "use global location")')),
    (re.compile(r'^network-security-firewall-endpoint-associations\.md$'), re.compile(r' OR$'), '',
     'the first `delete` and `describe` examples end with `OR`, which introduces the fully specified form that follows; gcloud 593.0.0 rejects it as an argument ("unrecognized arguments: OR"), '
     'so the runnable form drops it'),
    (re.compile(r'^network-security-intercept-endpoint-groups\.md$'), re.compile(r'--mirroring-deployment-group=(?=projects/my-project/locations/global/interceptDeploymentGroups/)'), '--intercept-deployment-group=',
     'the last `create` example passes `--mirroring-deployment-group`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --mirroring-deployment-group=... '
     '(did you mean \'--intercept-deployment-group\'?)"); the runnable form uses `--intercept-deployment-group`, the flag in the SYNOPSIS'),
    (re.compile(r'^network-security-intercept-endpoint-groups\.md$'), re.compile(r'^(gcloud network-security intercept-endpoint-groups list) projects/my-project/locations/global/interceptEndpointGroups$'), r'\1',
     _NET_POS_DROP.format(coll='interceptEndpointGroups')),
    (re.compile(r'^network-security-mirroring-endpoint-groups\.md$'), re.compile(r'^(gcloud network-security mirroring-endpoint-groups list) projects/my-project/locations/global/mirroringEndpointGroups$'), r'\1',
     _NET_POS_DROP.format(coll='mirroringEndpointGroups')),
    (re.compile(r'^network-security-intercept-deployments\.md$'), re.compile(r'--deployment-group-location='), '--intercept-deployment-group-location=',
     'the first `create` example passes `--deployment-group-location=global`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --deployment-group-location=global '
     '(did you mean \'--intercept-deployment-group-location\'?)"); the runnable form uses `--intercept-deployment-group-location`, the flag in the SYNOPSIS'),
    (re.compile(r'^network-security-mirroring-deployments\.md$'), re.compile(r'--deployment-group-location='), '--mirroring-deployment-group-location=',
     'the first `create` example passes `--deployment-group-location=global`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --deployment-group-location=global '
     '(did you mean \'--mirroring-deployment-group-location\'?)"); the runnable form uses `--mirroring-deployment-group-location`, the flag in the SYNOPSIS'),
    (re.compile(r'^network-security-security-profiles-(?:custom-intercept|custom-mirroring|threat-prevention|url-filtering|wildfire-analysis-1)\.md$'), _NET_SP,
     r'\1 --organization=1234 --location=global', _NET_SP_WHY),
    (re.compile(r'^network-security-security-profiles-custom-(?:intercept|mirroring)\.md$'), re.compile(r'--delete-labels='), '--remove-labels=',
     'the label `update` example passes `--delete-labels=key3,key4`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --delete-labels=key3,key4 '
     '(did you mean \'--update-labels\'?)"); the SYNOPSIS flag that removes labels is `--remove-labels`, which the runnable form uses'),
    (re.compile(r'^network-security-security-profiles-custom-(?:intercept|mirroring)\.md$'), re.compile(r'--location=glob$'), '--location=global',
     'the same example ends with `--location=glob`, while the other examples on this page use `--location=global`; the runnable form uses `--location=global`'),
    (re.compile(r'^service-directory-locations\.md$'), re.compile(r'^(gcloud service-directory locations describe) location (us-east1)$'), r'\1 \2',
     'the `describe` example passes `location us-east1`, but the SYNOPSIS takes a single positional `LOCATION` (gcloud 593.0.0: "unrecognized arguments: us-east1"); '
     'the runnable form passes only `us-east1`'),
]
PRE.update({
    'storage-insights-dataset-configs.md': (
        [('$gcloud storage insights dataset-configs delete projects/foo/locations/us-central1/datasetConfigs/my_config\n',
          '$ gcloud storage insights dataset-configs delete projects/foo/locations/us-central1/datasetConfigs/my_config\n')],
        'the `delete` example by full resource name starts with `$gcloud` (no space after the prompt), which a shell expands as the empty variable `gcloud`; the runnable form drops the prompt'),
    'managed-kafka-consumer-groups.md': (
        [('$gcloud managed-kafka consumer-groups update myconsumergroup |\n', '$ gcloud managed-kafka consumer-groups update myconsumergroup \\\n')],
        'the two `update` examples start with `$gcloud` (no space after the prompt) and end their first line with `|` instead of the continuation `\\`, so a shell pipes '
        '`gcloud managed-kafka consumer-groups update myconsumergroup` into a separate `--cluster=mycluster ...` command and the update gets none of the required flags; '
        'the runnable form drops the prompt and joins the lines'),
    'network-security-intercept-deployments.md': (
        [('run:        $ gcloud network-security intercept-deployments create', 'run:\n        $ gcloud network-security intercept-deployments create')], _NET_DEPLOY_PRE),
    'network-security-mirroring-deployments.md': (
        [('run:        $ gcloud network-security mirroring-deployments create', 'run:\n        $ gcloud network-security mirroring-deployments create')], _NET_DEPLOY_PRE),
    'network-services-route-views.md': (
        [('meshes/mesh1 List Route Views \\\n            for a gateway.\n', 'meshes/mesh1\n\n    List Route Views for a gateway.\n')],
        'the help joins the sentence "List Route Views for a gateway." to the end of the second mesh `list` example, so gcloud 593.0.0 receives it as arguments '
        '("unrecognized arguments: List Route Views for a gateway."); the runnable form ends the command after `--mesh projects/-/locations/-/meshes/mesh1`'),
})
WARN.update({
    'dns-record-sets-changes.md': 'Incomplete example: the `gcloud dns record-sets changes describe` and `gcloud dns record-sets changes list` examples omit `--zone`, which the SYNOPSIS requires '
        '(gcloud 593.0.0: "argument --zone: Must be specified."). Add the required flag (see FLAGS on this page)',
    'edge-cloud-container-clusters-upgrade.md': 'Incomplete example: the `gcloud edge-cloud container clusters upgrade` example omits `--location`, which the SYNOPSIS requires for the cluster '
        '(`(CLUSTER : --location=LOCATION)`; no property sets it, and gcloud 593.0.0 fails with "Failed to find attribute [location]"). Add the required flag (see FLAGS on this page)',
    'network-security-security-profiles-delete.md': 'Incomplete example: the `gcloud network-security security-profiles delete` example gives only the profile name; the SYNOPSIS is '
        '`(SECURITY_PROFILE : --location=LOCATION --organization=ORGANIZATION)`, and gcloud 593.0.0 fails with "[security_profile] resource missing required data". '
        'Add `--location` and `--organization` (see FLAGS on this page)',
})
PROSE.update({
    'edge-cloud-networking-routers.md': ('the `--peer-asn` description of `add-bgp-peer` ends with "for example --asn=64512", but `add-bgp-peer` has no `--asn` flag '
        '(gcloud 593.0.0: "unrecognized arguments: --asn=64512 (did you mean \'--async\'?)"); use `--peer-asn=64512`'),
    'service-extensions-wasm-plugins.md': ('the `--log-config` description of `create` and `update` gives "--log_config=enable=False" as example usage, but the flag is `--log-config` '
        '(gcloud 593.0.0: "unrecognized arguments: --log_config=enable=False (did you mean \'--log-config\'?)"); use `--log-config=enable=False`'),
})


FILE_FIXES += [
    (re.compile(r'^dns-record-sets-create\.md$'), re.compile(r'(["\'])us-centra1='), r'\1us-central1=',
     'the routing policy examples use the location `us-centra1`; the Cloud DNS routing policy guide writes the location of this value as `us-central1` in its examples ("such as `asia-east1=198.51.100.1;us-central1=203.0.113.1`", https://docs.cloud.google.com/dns/docs/configure-routing-policies), so the runnable form uses `us-central1`'),
]

# ---- gcp-security（access-approval / access-context-manager / assured / beyondcorp / certificate-manager / compliance-manager / iap / kms /
#      model-armor / parametermanager / scc / secrets）----
# 2026-11-18 の実行監査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した例の訂正。ファイル名はすべて gcp-security にだけ存在する。
# scc-findings.md は再生成で scc-findings-1.md / -2.md に分かれるため、FILE_FIXES はファイル名の正規表現を ^scc-findings(?:-\d+)?\.md$ にし、
# PRE は 3 つのキーに同じ項目を登録する（WARN / PROSE は scc-findings に置かない）。
# 秘密値・鍵素材を扱う例（secrets create --data-file、kms encrypt / decrypt / raw-encrypt / raw-decrypt、kms keys versions destroy）は書き換えない
_SEC_FINDING_WHY = ('the `create`, `list-marks`, `update` and `update-marks` examples wrap the finding ID in backticks (`` `testFinding` ``), which the shell runs as a command substitution; '
                    'gcloud 593.0.0 then fails with "Finding must match either the full resource name or only the finding id." The runnable form passes `testFinding`')
_SEC_FINDINGS_PRE = ([('1546304400000""', '1546304400000"')],
                     'the `list` example with `--filter` ends the value with `1546304400000""`; the second `"` opens a quotation that is never closed, so the shell keeps reading '
                     'into the next example. The runnable form closes the value with a single `"`')
_SEC_RUN_PRE = 'the {ex} put `$ gcloud` on the same line as the preceding sentence; the runnable form starts each command on its own line'
FILE_FIXES += [
    (re.compile(r'^access-context-manager-cloud-bindings\.md$'), re.compile(r'--session-length=0$'), '--session-length=0s',
     'the `update` example that disables session settings passes `--session-length=0`; gcloud 593.0.0 rejects it ("Duration must end with time part character."). '
     'The `--session-length` description asks for "an ISO 8601 duration string. Must be at least one hour or zero seconds", so the runnable form passes zero seconds as `0s`'),
    (re.compile(r'^access-context-manager-policies\.md$'), re.compile(r'^(gcloud access-context-manager policies list)$'), r'\1 --organization=organizations/123',
     'the `list` example omits `--organization`, which the SYNOPSIS requires (`gcloud access-context-manager policies list --organization=ORGANIZATION`; gcloud 593.0.0: '
     '"argument --organization: Must be specified."), so the runnable form adds `--organization=organizations/123`, the organization of the `create` examples on this page'),
    (re.compile(r'^assured-operations\.md$'), re.compile(r'^(gcloud assured operations list) organizations/123/locations/us-central1 '), r'\1 --organization=123 --location=us-central1 ',
     'the `list` example passes `organizations/123/locations/us-central1` as a positional argument, but the SYNOPSIS (`gcloud assured operations list --location=LOCATION --organization=ORGANIZATION`) '
     'takes no positional arguments (gcloud 593.0.0: "unrecognized arguments: organizations/123/locations/us-central1"); the runnable form passes the organization (ID 123) and region '
     '(us-central1) the example describes as `--organization=123 --location=us-central1`'),
    (re.compile(r'^beyondcorp-security-gateways-applications-1\.md$'),
     re.compile(r'^(gcloud beyondcorp security-gateways applications (?:get|set)-iam-policy my-security-gateway-application (?!.*--security-gateway).*)$'), r'\1 --security-gateway=my-security-gateway',
     _net_req('`get-iam-policy` and `set-iam-policy`', '--security-gateway=my-security-gateway', 'security-gateway',
              'the security gateway of the `add-iam-policy-binding` and `remove-iam-policy-binding` examples on this page')),
    (re.compile(r'^compliance-manager-frameworks\.md$'), re.compile(r'--controls='), '--cloud-control-details=',
     'the `create` examples pass `--controls=...`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --controls=... (did you mean \'--account\'?)"); '
     'the SYNOPSIS flag that takes this JSON list is `--cloud-control-details` (FLAGS example: '
     '`--cloud-control-details=\'[{"majorRevisionId": int, "name": "string", "parameters": [{"name": "string"}]}]\'`), which the runnable form uses'),
    (re.compile(r'^iap-(?:tcp-dest-groups|web)\.md$'), re.compile(r'(--condition=\'[^\']*?,) (description=)'), r'\1\2',
     'the help wraps the `--condition` value after `title=expires_end_of_2018,`, so the joined value has a space before `description=`; gcloud 593.0.0 rejects it '
     '("argument --condition: valid keys are [None, description, expression, title]; received: description"). The runnable form removes the space'),
    (re.compile(r'^iap-tcp-dest-groups\.md$'), re.compile(r'--dest-group==\'my-group\''), "--dest-group='my-group'",
     'the `set-iam-policy` example writes `--dest-group==\'my-group\'` with a doubled `=`, while the other examples on this page write `--dest-group=\'my-group\'`; '
     'the runnable form uses the single `=`'),
    (re.compile(r'^kms-ekm-config\.md$'), re.compile(r'^(gcloud kms ekm-config remove-iam-policy-binding) laplace '), r'\1 ',
     'the `remove-iam-policy-binding` example with `--all` passes `laplace` as a positional argument, but the SYNOPSIS (`gcloud kms ekm-config remove-iam-policy-binding --location=LOCATION '
     '--member=PRINCIPAL --role=ROLE ...`) takes no positional arguments (gcloud 593.0.0: "unrecognized arguments: laplace"); the runnable form drops it'),
    (re.compile(r'^kms-keys-versions\.md$'), re.compile(r'^gcloud kms keys versions update (?=.*--(?:protection-level|crypto-key-backend)=)'), 'gcloud beta kms keys versions update ',
     'the external-key `update` examples pass `--protection-level` (and `--crypto-key-backend`), which the GA SYNOPSIS does not list (gcloud 593.0.0: "--protection-level flag is available '
     'in one or more alternate release tracks. Try: gcloud alpha kms keys versions update --protection-level gcloud beta kms keys versions update --protection-level"); the '
     '`gcloud beta kms keys versions update` SYNOPSIS on this page lists both flags, so the runnable form runs the beta command'),
    (re.compile(r'^kms-single-tenant-hsm-proposal\.md$'), re.compile(r'singleTenantHsmInstances/ (?=my_sthi/)'), 'singleTenantHsmInstances/',
     'the `approve`, `delete` and `execute` examples write the proposal name as `projects/my-project/locations/.../singleTenantHsmInstances/ my_sthi/proposals/my_proposal`, with a space '
     'that splits it into two arguments (gcloud 593.0.0: "unrecognized arguments: my_sthi/proposals/my_proposal"); the runnable form removes the space'),
    (re.compile(r'^kms-single-tenant-hsm-proposal\.md$'), re.compile(r' proposal_id=my_proposal$'), '',
     'the `execute` example that gives the proposal ID with `--location` and `--single_tenant_hsm_instance` ends with `proposal_id=my_proposal`, an extra positional argument '
     '(gcloud 593.0.0: "unrecognized arguments: proposal_id=my_proposal"); the proposal is already given as `my_proposal`, so the runnable form drops it'),
    (re.compile(r'^scc-assets\.md$'), re.compile(r'^(gcloud scc assets describe (?:projects/example-project|folders/456))/assets/(5678)$'), r'\1 --asset=\2',
     'the project and folder `describe` examples pass `projects/example-project/assets/5678` and `folders/456/assets/5678` without `--asset` or `--resource-name`; '
     'gcloud 593.0.0 fails with "Exactly one of (--asset | --resource-name) must be specified." (SYNOPSIS: `[PARENT] (--asset=ASSET | --resource-name=RESOURCE_NAME)`), '
     'so the runnable form passes the parent and the asset ID 5678 as `--asset=5678`'),
    (re.compile(r'^scc-assets\.md$'), re.compile(r'= "\\78910\\""$'), r'= \\"//cloudresourcemanager.googleapis.com/projects/78910\\""',
     'the `list` example for "projects: 5678 OR 78910" writes the second value as `"\\78910\\""`, which leaves a quotation open, so the shell keeps reading; the runnable form '
     'writes it like the first value of the same filter: `\\"//cloudresourcemanager.googleapis.com/projects/78910\\"`'),
    (re.compile(r'^scc-assets\.md$'), re.compile(r'^(gcloud scc assets list-marks (?:projects/example-project|folders/456)/assets/8910) --organization=123456$'), r'\1',
     'the project and folder `list-marks` examples pass both a full asset name and `--organization=123456`; gcloud 593.0.0 rejects the combination ("Only provide a full resouce name '
     '(organizations/123/assets/456) or an --organization flag, not both."), so the runnable form drops `--organization`'),
    (re.compile(r'^scc-findings(?:-\d+)?\.md$'), re.compile(r'^(gcloud scc findings (?:create|list-marks|update|update-marks)) `testFinding` '), r'\1 testFinding ', _SEC_FINDING_WHY),
    (re.compile(r'^scc-manage-custom-modules-sha\.md$'), re.compile(r'^(gcloud scc manage custom-modules sha (?:list|simulate)) 123456 (?=.*--(?:organization|folder|project|parent)=)'), r'\1 ',
     'the `list` example with `--parent` and the `simulate` examples pass `123456` as a positional argument, but the `list` and `simulate` SYNOPSES take no positional arguments '
     '(gcloud 593.0.0: "unrecognized arguments: 123456"); the parent is given by the flag, so the runnable form drops `123456`'),
    (re.compile(r'^scc-manage-custom-modules-sha\.md$'), re.compile(r'^(gcloud scc manage custom-modules sha (?:list|simulate)) organizations/123/locations/global/(?:effective)?[sS]ecurityHealthAnalyticsCustomModules/123456(?= |$)'), r'\1 --parent=organizations/123',
     'the `list` and `simulate` examples that pass a fully qualified module name (`organizations/123/locations/global/securityHealthAnalyticsCustomModules/123456`, '
     '`.../effectiveSecurityHealthAnalyticsCustomModules/123456`) as a positional argument fail (the SYNOPSES take no positional arguments); the parent is given with '
     '`--parent=organizations/123`, which makes them identical to the preceding `--parent` examples, so the runnable form lists those commands only once'),
    (re.compile(r'^scc-findings(?:-\d+)?\.md$'), re.compile(r'--update-mask="?marks\.markKey1"?(?= |$)'), '--update-mask=marks.key1',
     'the first `update-marks` example sets `--security-marks="key1=v1"` but passes `--update-mask="marks.markKey1"`, a mask for a different key, so `key1` is not updated '
     '(and an existing `markKey1` mark would be cleared); the runnable form uses `--update-mask=marks.key1`, the key that the example sets'),
    (re.compile(r'^scc-posture-deployments\.md$'), re.compile(r'--posture-name=organizations/123/locations/global/foo-posture(?= |$)'), '--posture-name=organizations/123/locations/global/postures/foo-posture',
     'the `create` example passes `--posture-name=organizations/123/locations/global/foo-posture` (and its description says `organizations/123/locations/foo-posture`), but `--posture-name` takes '
     '"organizations/<organizationID>/locations/<location>/postures/<postureID>" (REQUIRED FLAGS); the runnable form adds the missing `postures/` segment'),
    (re.compile(r'^scc-posture-deployments\.md$'), re.compile(r'^(gcloud scc posture-deployments create .*)--target-resource=projects/456$'), r'\1--target-resource=folders/456',
     'the `create` example is described as deploying the posture "on resource folders/456" but passes `--target-resource=projects/456`; the runnable form uses `folders/456`, the resource the description names'),
    (re.compile(r'^scc-posture-deployments\.md$'), re.compile(r'--posture-id=foo-posture(?= |$)'), '--posture-id=organizations/123/locations/global/postures/foo-posture',
     'the `update` examples pass `--posture-id=foo-posture`, but `--posture-id` is the "Relative name of the posture to be updated, like '
     'organizations/<organizationID>/locations/<location>/postures/<postureID>"; the runnable form passes the relative name of `foo-posture` in `organizations/123/locations/global`'),
    (re.compile(r'^scc-posture-deployments\.md$'), re.compile(r'--update-mask=posture_id,posture_revision-id(?= |$)'), '--update-mask=posture_id,posture_revision_id',
     'the `update` example passes `--update-mask=posture_id,posture_revision-id`; `posture_revision-id` mixes `_` and `-` and is not a field name. The `PostureDeployment` fields are '
     '`postureId` and `postureRevisionId` (securityposture v1 Discovery document), written `posture_id` and `posture_revision_id` in a field mask, so the runnable form uses '
     '`--update-mask=posture_id,posture_revision_id`'),
    # EKM の条件付きバインディング例は基本ロール roles/editor を使うため、追加・削除とも EKM 接続の管理ロールにそろえる
    (re.compile(r'^kms-ekm-(?:config|connections)\.md$'), re.compile(r"--role='roles/editor'(?= --condition=)"), "--role='roles/cloudkms.ekmConnectionsAdmin'",
     "the conditional binding examples grant `roles/editor`, but the `--condition` description on this page says that with a condition `--role cannot be a basic role` "
     "(`roles/editor`, `roles/owner`, `roles/viewer`), and gcloud 593.0.0 rejects the `add-iam-policy-binding` example (\"Binding with a condition and a basic role is not allowed\"); "
     "the runnable forms of `add-iam-policy-binding` and the matching `remove-iam-policy-binding` use `roles/cloudkms.ekmConnectionsAdmin` (Cloud KMS EkmConnections Admin, "
     "which includes `cloudkms.ekmConfigs.get`, `cloudkms.ekmConfigs.update` and the `cloudkms.ekmConnections.*` permissions; see `iam/cloudkms.md`)"),
    # help が値の途中（`/` の直後）で折り返すため、行を結合すると EkmConnection のリソース名に空白が入る
    (re.compile(r'^kms-keys-create\.md$'), re.compile(r'(--crypto-key-backend="projects/\$\(gcloud config get project\)/) (locations/)'), r'\1\2',
     'the `external-vpc` example wraps the `--crypto-key-backend` value after `projects/$(gcloud config get project)/`, so joining the lines puts a space before `locations/` '
     'inside the quoted value, which is not a valid EkmConnection resource name; the runnable form removes the space '
     '(`projects/$(gcloud config get project)/locations/us-central1/ekmConnections/eagles`)'),
    # インスタンス ID は [a-zA-Z0-9-]{1,63}（create の --single-tenant-hsm-instance-id）で `_` を含めない
    (re.compile(r'^kms-single-tenant-hsm-proposal\.md$'), re.compile(r'\bmy_sthi\b'), 'my-sthi',
     'the examples use the instance ID `my_sthi`, but the `--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` says the ID must '
     '"match the regular expression [a-zA-Z0-9-]{1,63}", which does not allow `_`; the runnable forms use `my-sthi`'),
    (re.compile(r'^scc-manage-services-describe\.md$'), re.compile(r'--module-list=\[ABC, DEF\]'), '--filter-modules=ABC,DEF',
     'the `describe` example passes `--module-list=[ABC, DEF]`, which is not a flag of this command (gcloud 593.0.0: "unrecognized arguments: --module-list=[ABC, '
     '(did you mean \'--filter-modules\'?) DEF]"); the SYNOPSIS flag is `--filter-modules`, a "comma separated list of module names", so the runnable form passes `--filter-modules=ABC,DEF`'),
    (re.compile(r'^scc-notifications\.md$'), re.compile(r'^gcloud scc notifications update scc notifications update '), 'gcloud scc notifications update ',
     'the `update` examples repeat the command (`gcloud scc notifications update scc notifications update test-config ...`); gcloud 593.0.0 fails with '
     '"unrecognized arguments: notifications update test-config", so the runnable form gives the command once'),
    (re.compile(r'^model-armor-templates\.md$'), re.compile(r'^(gcloud model-armor templates list) list '), r'\1 ',
     'the `list` example repeats `list` (`gcloud model-armor templates list list --location=us-central1`; gcloud 593.0.0: "unrecognized arguments: list"); the runnable form gives it once'),
    (re.compile(r'^model-armor-templates\.md$'), re.compile(r'--(model-response|user-prompt)-data='), r'--\1-data-text=',
     'the `sanitize-model-response` and `sanitize-user-prompt` examples pass `--model-response-data` and `--user-prompt-data`, which are not flags of these commands (gcloud 593.0.0: '
     '"unrecognized arguments: --model-response-data=test-model-response (did you mean \'--model-response-data-text\'?)" and the same for `--user-prompt-data-text`); '
     'the runnable form uses `--model-response-data-text` and `--user-prompt-data-text`'),
    (re.compile(r'^scc-postures\.md$'), re.compile(r' update_mask=(?=[a-z_,]+$)'), ' --update-mask=',
     'the `update` examples end with `update_mask=state` and `update_mask=description,policy_sets` as positional arguments (gcloud 593.0.0: "unrecognized arguments: update_mask=state '
     '(did you mean \'--update-mask\'?)"); the SYNOPSIS lists `[--update-mask=UPDATE_MASK]`, so the runnable form passes `--update-mask=...`'),
]
_SEC_NEW = {
    'PRE': {
        'scc-findings.md': _SEC_FINDINGS_PRE,
        'scc-findings-1.md': _SEC_FINDINGS_PRE,
        'scc-findings-2.md': _SEC_FINDINGS_PRE,
        'model-armor-templates.md': (
            [(f'{s}        $ gcloud model-armor templates', f'{s}\n        $ gcloud model-armor templates')
             for s in ('To create a Template, run:', 'To delete a Template, run:', 'To get a Template, run:', 'To list Templates in a given project and location, run:',
                       'To sanitize a model response, run:', 'To sanitize a user prompt, run:', 'To update a Template, run:')],
            _SEC_RUN_PRE.format(ex='`create`, `delete`, `describe`, `list`, `sanitize-model-response`, `sanitize-user-prompt` and `update` examples')),
        'scc-posture-deployments.md': (
            [('organizations/123/locations/global:        $ gcloud scc posture-deployments update', 'organizations/123/locations/global:\n        $ gcloud scc posture-deployments update')],
            _SEC_RUN_PRE.format(ex='two `update` examples')),
        'scc-postures.md': (
            [('Change State to ACTIVE.        $ gcloud scc postures update', 'Change State to ACTIVE.\n        $ gcloud scc postures update'),
             ('mentioned in update_posture.yaml        $ gcloud scc postures update', 'mentioned in update_posture.yaml\n        $ gcloud scc postures update')],
            _SEC_RUN_PRE.format(ex='two `update` examples')),
    },
    'WARN': {
        'access-approval-service-account.md': 'Example error: the `--folder=f1` and `--organization=org1` examples pass values that gcloud 593.0.0 rejects '
            '("Invalid value for [folder]: f1", "Invalid value for [organization]: org1"); the FLAGS describe `--folder` as "Folder number." and `--organization` as '
            '"Organization number.", so pass the numbers',
        'access-approval-settings.md': 'Example error: the `--folder=f1` and `--organization=org1` examples of `delete`, `get` and `update` pass values that gcloud 593.0.0 rejects '
            '("Invalid value for [folder]: f1", "Invalid value for [organization]: org1"); the FLAGS describe `--folder` as "Folder number." and `--organization` as '
            '"Organization number.", so pass the numbers',
        'access-context-manager-authorized-orgs.md': 'Incomplete example: the `gcloud access-context-manager authorized-orgs create` example omits the `AUTHORIZED_ORGS_DESC` '
            'positional argument and `--asset_type`, `--authorization_direction` and `--authorization_type`, which the SYNOPSIS requires (gcloud 593.0.0: '
            '"argument --policy: AUTHORIZED_ORGS_DESC must be specified."). Add the required arguments (see FLAGS on this page)',
        'access-context-manager-perimeters-create.md': 'Incomplete example: the `gcloud access-context-manager perimeters create` example omits the `PERIMETER` positional argument, '
            'which the SYNOPSIS requires (`(PERIMETER : --policy=POLICY)`; gcloud 593.0.0: "argument --policy: PERIMETER must be specified."). Add the perimeter ID',
        'iap-oauth-clients.md': 'Incomplete example: the first `describe` and `reset-secret` examples pass only `NAME`; the brand is set only by "the argument `name` on the command line '
            'with a fully specified name" or `--brand` (no property sets it), and gcloud 593.0.0 fails with "Failed to find attribute [brand]" when `NAME` is an ID. '
            'Pass the fully qualified identifier or add `--brand`, as in the second examples',
        'beyondcorp-operations.md': 'Incomplete example: the `describe` and `list` examples give only the command; gcloud 593.0.0 fails with '
            '"argument (OPERATION : --location=LOCATION): Must be specified." and "argument --location: Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-applications-1.md': 'Incomplete example: the `create`, `delete`, `describe` and `list` examples give only the command; gcloud 593.0.0 fails with '
            '"argument (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY): Must be specified." (`list`: "argument (--security-gateway : --location): Must be specified."). '
            'Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-applications-2.md': 'Incomplete example: the `update` example gives only the command; gcloud 593.0.0 fails with '
            '"argument (APPLICATION : --location=LOCATION --security-gateway=SECURITY_GATEWAY): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-create.md': 'Incomplete example: the example gives only the command; gcloud 593.0.0 fails with '
            '"argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-delete.md': 'Incomplete example: the example gives only the command; gcloud 593.0.0 fails with '
            '"argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-describe.md': 'Incomplete example: the example gives only the command; gcloud 593.0.0 fails with '
            '"argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'beyondcorp-security-gateways-list.md': 'Incomplete example: the example gives only the command; gcloud 593.0.0 fails with '
            '"argument --location: Must be specified.". Add the required flag (see FLAGS on this page)',
        'beyondcorp-security-gateways-update.md': 'Incomplete example: the example gives only the command; gcloud 593.0.0 fails with '
            '"argument (SECURITY_GATEWAY : --location=LOCATION): Must be specified.". Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'certificate-manager-maps-entries.md': 'Incomplete example: the `gcloud certificate-manager maps entries create simple-entry` example omits `--hostname` and `--set-primary`, '
            'one of which the SYNOPSIS requires (gcloud 593.0.0: "Exactly one of (--hostname | --set-primary) must be specified."). Add one of them (see FLAGS on this page)',
        'compliance-manager-operations.md': 'Incomplete example: the `cancel`, `delete`, `describe`, `list` and `wait` examples give only the command; gcloud 593.0.0 fails with '
            '"argument (OPERATION : --location=LOCATION --organization=ORGANIZATION): Must be specified." (`list`: "argument (--location : --organization): Must be specified."). '
            'Add the required arguments (see SYNOPSIS and FLAGS on this page)',
        'kms-ekm-connections.md': 'Example error: the `add-iam-policy-binding` example with `--condition` uses `--role=\'roles/editor\'`; gcloud 593.0.0 rejects it ("Binding with a '
            'condition and a basic role is not allowed. Basic roles are `roles/editor`, `roles/owner`, and `roles/viewer`."), and the `--condition` description says "When the condition '
            'is specified and is not None, --role cannot be a basic role". Use a role that is not a basic role',
        'kms-key-handles.md': 'Incomplete example: the first `gcloud kms key-handles list` example omits `--resource-type`, which the SYNOPSIS requires (gcloud 593.0.0: '
            '"argument --resource-type: Must be specified."). Add the required flag, as in the second example',
        'kms-raw-decrypt.md': 'Incomplete example: the example omits `--version`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --version: Must be specified."). '
            'Add the required flag (see FLAGS on this page)',
        'kms-raw-encrypt.md': 'Incomplete example: the examples omit `--version`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --version: Must be specified."). '
            'Add the required flag (see FLAGS on this page)',
        'parametermanager-parameters-versions.md': 'Incomplete example: the `gcloud parametermanager parameters versions create` example omits `--payload-data` and '
            '`--payload-data-from-file`, one of which the SYNOPSIS requires (gcloud 593.0.0: "Exactly one of (--payload-data | --payload-data-from-file) must be specified."). '
            'Add one of them (see FLAGS on this page)',
        'scc-manage-custom-modules-sha.md': 'Example error: the `list` and `simulate` examples that pass only a fully qualified module name '
            '(`organizations/123/locations/global/securityHealthAnalyticsCustomModules/123456`, `.../effectiveSecurityHealthAnalyticsCustomModules/123456`) as a positional argument '
            'fail in gcloud 593.0.0 ("unrecognized arguments: organizations/123/locations/global/..."); the `list` and `simulate` SYNOPSES take no positional arguments and require one of '
            '`--folder`, `--organization`, `--parent` or `--project`',
    },
    'PROSE': {
        'scc-manage-custom-modules-etd.md': ('the `describe` description says to use "gcloud scc manage custom-modules etd get-effective" to retrieve a custom module with its effective enablement state, '
            'but this group has no `get-effective` command; the command on this page that does this is `gcloud scc manage custom-modules etd describe-effective` '
            '(`get-effective` is a command of the separate `gcloud scc custom-modules sha` and `gcloud alpha scc custom-modules etd` groups)'),
        'access-context-manager-cloud-bindings.md': ('the `update` EXAMPLES say "To disable session settings on a Google Group binding, set --session-length=0", and the '
            '`--session-length` descriptions of `create` and `update` say "When --session-length=0, ..."; gcloud 593.0.0 rejects `--session-length=0` for both commands '
            '("Duration must end with time part character."), while `--session-length=0s` parses. The flag takes "an ISO 8601 duration string", so write zero seconds as `0s`'
            '. In addition, the `list` output examples for `principal:serviceAccount` and `principal:serviceAccountProjectNumber` print `serviceAccount` and '
            '`serviceAccountProjectNumber` at the same level as `principal`, which leaves `principal` empty; both are fields of `principal` (Discovery document `Principal`: '
            '`federatedPrincipal`, `serviceAccount`, `serviceAccountProjectNumber`), as the `federatedPrincipal` example on the same page shows. Indent `serviceAccount: service_account@project.iam.gserviceaccount.com` '
            '(or `serviceAccountProjectNumber: 123456789`) by two spaces under `principal:`'),
        'access-context-manager-levels.md': ('the `describe` EXAMPLES say "To show the details of the access policy my-policy, run: $ gcloud access-context-manager levels describe my-policy", '
            'but the positional argument of `levels describe` is LEVEL (SYNOPSIS: `(LEVEL : --policy=POLICY)`), so `my-policy` is read as an access level name; to show an access level, run '
            '`gcloud access-context-manager levels describe my-level --policy=my-policy` (access policies are shown with `gcloud access-context-manager policies describe`). '
            'In addition, the `replace-all` `--source-file` example writes `- members` without a colon and the member `user1:user1@example.com`; `members` is a list field of the '
            'condition (Discovery document `Condition`), and members use the `user:` prefix as in the `create` and `update` examples on this page. Write the condition as `- members:` followed by the list item `- user:user1@example.com`, '
            'indented two spaces further than `members`'),
        'beyondcorp-security-gateways-describe.md': ('the positional argument says "The resource name of the PartnerTenant using the form: '
            'projects/{project_id}/locations/{location_id}/securityGateway/{security_gateway_id}"; the resource is a security gateway, not a PartnerTenant, and the collection is plural: '
            '`projects/{project_id}/locations/{location_id}/securityGateways/{security_gateway_id}` '
            '(Discovery document `beyondcorp` v1: `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`; the `create`, `delete` and `update` pages of this group also use `securityGateways`)'),
        'beyondcorp-security-gateways-applications-1.md': ('the `applications describe` positional argument gives the form '
            '`projects/{project_id}/locations/global/securityGateway/{security_gateway_id}/applications/{application_id}`; the collection is plural: '
            '`projects/{project_id}/locations/global/securityGateways/{security_gateway_id}/applications/{application_id}` '
            '(Discovery document `beyondcorp` v1: `projects/{projectsId}/locations/{locationsId}/securityGateways/{securityGatewaysId}`; the `create`, `delete` and `update` pages of this group also use `securityGateways`)'),
        'iap-tcp-dest-groups.md': ('the `remove-iam-policy-binding` example introduced as "To remove all IAM policy bindings regardless of the condition" omits `--all`; '
            'the flag that does this is `--all` ("Remove all bindings with this role and principal, irrespective of any conditions."). '
            'Adapted (not in the official docs): `gcloud iap tcp dest-groups remove-iam-policy-binding --member=\'user:test-user@gmail.com\' '
            '--role=\'roles/iap.tunnelResourceAccessor\' --dest-group=\'my-group\' --region=\'us-west1\' --all`'),
        'kms-decrypt.md': ('the `--key` description says "For asymmetric keys, the encryption key version can\'t be detected automatically. You must keep track of this information and '
            'provide the key version in the decryption request", but `gcloud kms decrypt` has no flag for a key version (the SYNOPSIS lists none) and decrypts with symmetric keys. '
            'Decrypt with an asymmetric key with `gcloud kms asymmetric-decrypt --version=VERSION` (see [kms-asymmetric-decrypt.md](./kms-asymmetric-decrypt.md))'),
        'kms-import-jobs.md': ('the `list` example is introduced as listing "a maximum of five import jobs" but passes no `--limit`, whose default on this page is unlimited, so it lists '
            'every import job. Adapted (not in the official docs): `gcloud kms import-jobs list --keyring=fellowship --location=global --limit=5`, as in the `list` examples of '
            '`gcloud kms keyrings` and `gcloud kms ekm-connections`. The `hsm-single-tenant` `create` example passes `--single-tenant-hsm-instance=my_sthi`, but the '
            '`--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` says the instance ID must "match the regular expression [a-zA-Z0-9-]{1,63}", '
            'which does not allow `_`, so no instance can have that ID; use an ID such as `my-sthi`'),
        'kms-raw-decrypt.md': ('the DESCRIPTION says "If --plaintext-file or --additional-authenticated-data-file or --initialization-vector-file is set to \'-\', that file is read from stdin. '
            'Similarly, if --ciphertext-file is set to \'-\', the ciphertext is written to stdout."; for decryption the direction is the reverse: `--ciphertext-file` (with '
            '`--additional-authenticated-data-file` and `--initialization-vector-file`) is the input, so `-` reads it from stdin, and `--plaintext-file` is the output, so `-` writes the '
            'plaintext to stdout (REQUIRED FLAGS on this page: "File path of the ciphertext file to decrypt." and "File path of the plaintext file to store the decrypted data.")'),
        'kms-single-tenant-hsm-proposal.md': ('the `proposal create` example omits `--operation-type`, which the SYNOPSIS requires in every release track (REQUIRED FLAGS), and it also has no `\\` '
            'after `create`. The example passes `--required-approver-count` and `--two-factor-public-key-pems`, which this page says are required for the `register_2fa_keys` operation type '
            '(in Google Cloud CLI 593.0.0, `gcloud kms single-tenant-hsm proposal create` accepts `register_2fa_keys`, `disable_sthi`, `enable_sthi`, `delete_sthi`, `add_quorum_member`, '
            '`remove_quorum_member`, `upgrade_key_trust` and `refresh_sthi`, per its error message "The operation type must be one of ..."; the release notes that added the command list '
            'the same types without `upgrade_key_trust`). The instance ID `my_stchi` contains `_`, which the `--single-tenant-hsm-instance-id` description of `gcloud kms single-tenant-hsm create` does not allow '
            '(`[a-zA-Z0-9-]{1,63}`), so the corrected form uses `my-stchi`. Adapted (not in the official docs): `gcloud kms single-tenant-hsm proposal create my-stchi --location=us-central1 '
            '--operation-type=register_2fa_keys --required-approver-count=1 --two-factor-public-key-pems=public_key_1.pem,public_key_2.pem`'),
        'kms-keys-versions.md': ('the `destroy` DESCRIPTION says "Schedules the given version for destruction in 24 hours."; the version stays in the scheduled for destruction state for '
            'the scheduled for destruction duration of its key, not a fixed 24 hours. "The default scheduled for destruction duration is 30 days", and a custom duration can be set at key '
            'creation (`--destroy-scheduled-duration` of `gcloud kms keys create`); the version can be restored with `gcloud kms keys versions restore` until then '
            '(https://docs.cloud.google.com/kms/docs/destroy-restore)'),
        'kms-single-tenant-hsm-create.md': ('the second `create` example passes `--single-tenant-hsm-instance-id=my_stchi`, but the `--single-tenant-hsm-instance-id` description on this page says '
            'the ID must "match the regular expression [a-zA-Z0-9-]{1,63}", which does not allow `_`. Adapted (not in the official docs): `gcloud kms single-tenant-hsm create '
            '--location=us-central1 --total-approver-count=3 --single-tenant-hsm-instance-id=my-stchi`'),
        'privateca-certificates.md': ('the `revoke` example writes `--reason=key_compromise`, while the `--reason` description lists the value as `key-compromise`. gcloud 593.0.0 accepts '
            'both spellings, because it converts `_` to `-` in choice values (with `--reason=bogus_value` it reports "Invalid choice: \'bogus-value\'"); `--reason=key-compromise` is the '
            'spelling the flag description documents'),
        'parametermanager-parameters-update.md': ('the `--key-ring` description of `update` says to set the key-ring attribute by "provide the argument --current on the command line with '
            'a fully specified name", but `update` has no `--current` flag (the SYNOPSIS does not list it, and gcloud 593.0.0 rejects it as an unrecognized argument); the CryptoKey resource '
            'description on this page says "provide the argument --kms-key on the command line with a fully specified name"'),
        'secrets-replication.md': ('the `update` description says "The --remove-kms-key flag is only valid for Secrets that have an automatic replication policy ...", but `update` has no '
            '`--remove-kms-key` flag (gcloud 593.0.0: "unrecognized arguments: --remove-kms-key (did you mean \'--set-kms-key\'?)"); the SYNOPSIS flag that removes the key is '
            '`--remove-cmek` ("Remove customer managed encryption key so that future versions will be encrypted by a Google managed encryption key.")'),
    },
}
for _t, _d in (('PRE', PRE), ('WARN', WARN), ('PROSE', PROSE)):
    _dup = set(_SEC_NEW[_t]) & set(_d)
    assert not _dup, (_t, _dup)
    _d.update(_SEC_NEW[_t])


# gcp-observability: help の例が SYNOPSIS の必須引数を欠く・シェルで壊れる箇所（gcloud 593.0.0 で確認）
_OBS_WHY = ('the `{verb}` example gives only the command, without the {what} that the SYNOPSIS requires '
            '(`{syn}`; gcloud 593.0.0: "Must be specified"); the runnable form adds the SYNOPSIS placeholders{extra}')
def _obs(cmd, args, syn, what, extra=''):
    verb = cmd.rsplit(' ', 1)[1]
    return (re.compile(r'^(' + re.escape(cmd) + r')$'), r'\1 ' + args,
            _OBS_WHY.format(verb=verb, what=what, syn=syn, extra=extra))
_OBS_B = [
    ('gcloud observability buckets list', '--location=LOCATION', 'gcloud observability buckets list --location=LOCATION', '`--location`'),
    ('gcloud observability buckets describe', 'BUCKET --location=LOCATION', 'gcloud observability buckets describe (BUCKET : --location=LOCATION)', 'bucket and `--location`'),
    ('gcloud observability buckets datasets list', '--bucket=BUCKET --location=LOCATION', 'gcloud observability buckets datasets list (--bucket=BUCKET : --location=LOCATION)', '`--bucket` and `--location`'),
    ('gcloud observability buckets datasets describe', 'DATASET --bucket=BUCKET --location=LOCATION', 'gcloud observability buckets datasets describe (DATASET : --bucket=BUCKET --location=LOCATION)', 'dataset, `--bucket` and `--location`'),
    ('gcloud observability buckets datasets links list', '--dataset=DATASET --bucket=BUCKET --location=LOCATION', 'gcloud observability buckets datasets links list (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)', '`--dataset`, `--bucket` and `--location`'),
    ('gcloud observability buckets datasets views list', '--dataset=DATASET --bucket=BUCKET --location=LOCATION', 'gcloud observability buckets datasets views list (--dataset=DATASET : --bucket=BUCKET --location=LOCATION)', '`--dataset`, `--bucket` and `--location`'),
    ('gcloud observability buckets datasets views describe', 'VIEW --bucket=BUCKET --dataset=DATASET --location=LOCATION', 'gcloud observability buckets datasets views describe (VIEW : --bucket=BUCKET --dataset=DATASET --location=LOCATION)', 'view, `--bucket`, `--dataset` and `--location`'),
] + [('gcloud observability buckets datasets links ' + v, 'LINK --bucket=BUCKET --dataset=DATASET --location=LOCATION' + x,
      'gcloud observability buckets datasets links ' + v + ' (LINK : --bucket=BUCKET --dataset=DATASET --location=LOCATION)', 'link, `--bucket`, `--dataset` and `--location`')
     for v, x in (('create', ''), ('delete', ''), ('describe', ''), ('update', ' --description=DESCRIPTION'))]
_OBS_S = [
    ('gcloud observability scopes describe', 'SCOPE --location=LOCATION', 'gcloud observability scopes describe (SCOPE : --location=LOCATION)', 'scope and `--location`', ''),
    ('gcloud observability scopes update', 'SCOPE --location=LOCATION --log-scope=LOG_SCOPE', 'gcloud observability scopes update (SCOPE : --location=LOCATION)', 'scope and `--location`',
     ', and `--log-scope` (one of the optional change flags `--log-scope` / `--trace-scope`), since an update without a change flag has nothing to apply'),
]
_OBS_T = [
    ('gcloud observability trace-scopes list', '--location=LOCATION', 'gcloud observability trace-scopes list --location=LOCATION', '`--location`', ''),
    ('gcloud observability trace-scopes create', 'TRACE_SCOPE --location=LOCATION --resource-names=RESOURCE_NAMES', 'gcloud observability trace-scopes create (TRACE_SCOPE : --location=LOCATION) --resource-names=[RESOURCE_NAMES,...]', 'trace scope, `--location` and `--resource-names`', ''),
    ('gcloud observability trace-scopes delete', 'TRACE_SCOPE --location=LOCATION', 'gcloud observability trace-scopes delete (TRACE_SCOPE : --location=LOCATION)', 'trace scope and `--location`', ''),
    ('gcloud observability trace-scopes describe', 'TRACE_SCOPE --location=LOCATION', 'gcloud observability trace-scopes describe (TRACE_SCOPE : --location=LOCATION)', 'trace scope and `--location`', ''),
    ('gcloud observability trace-scopes update', 'TRACE_SCOPE --location=LOCATION --description=DESCRIPTION', 'gcloud observability trace-scopes update (TRACE_SCOPE : --location=LOCATION)', 'trace scope and `--location`',
     ', and `--description` (the only optional change flag), since an update without a change flag has nothing to apply'),
]
FILE_FIXES += [
    (re.compile(r'^app-topology-resources-graph\.md$'), re.compile(r"(--pattern='\{\"starting_node\": \{\"label_matcher_expr\": \"AppHub\"\})(')"), r'\1}\2',
     'the inline `--pattern` value `{"starting_node": {"label_matcher_expr": "AppHub"}` opens two JSON objects and closes one, so it is not valid JSON; '
     'the runnable form adds the closing `}`'),
]
FILE_FIXES += [(re.compile(r'^observability-buckets\.md$'),) + _obs(c, a, s, w, ', and `--description` for `update` (the update needs a change flag)' if c.endswith(' update') else '') for c, a, s, w in _OBS_B]
FILE_FIXES += [(re.compile(r'^observability-scopes\.md$'),) + _obs(*x) for x in _OBS_S]
FILE_FIXES += [(re.compile(r'^observability-trace-scopes\.md$'),) + _obs(*x) for x in _OBS_T]
FILE_FIXES += [
    (re.compile(r'^logging-buckets\.md$'), re.compile(r'^(gcloud logging buckets create my-bucket --index=\S+)$'), r'\1 --location=global',
     'the `--index` example omits `--location`, which the SYNOPSIS requires (`gcloud logging buckets create BUCKET_ID --location=LOCATION`; '
     'gcloud 593.0.0: "argument --location: Must be specified"); the runnable form adds `--location=global`, the location of the other examples on this page'),
    (re.compile(r'^logging-links\.md$'), re.compile(r'^(gcloud logging links list)$'), r'\1 --bucket=my-bucket --location=global',
     'the `list` example omits `--bucket` and `--location`, which the SYNOPSIS requires (`gcloud logging links list --bucket=BUCKET --location=LOCATION`; '
     'gcloud 593.0.0: "argument --bucket --location: Must be specified"); the runnable form adds `--bucket=my-bucket --location=global`'),
    (re.compile(r'^logging-views\.md$'), re.compile(r'^(gcloud logging views list)$'), r'\1 --bucket=my-bucket --location=global',
     'the `list` example omits `--bucket` and `--location`, which the SYNOPSIS requires (`gcloud logging views list --bucket=BUCKET --location=LOCATION`; '
     'gcloud 593.0.0: "argument --bucket --location: Must be specified"); the runnable form adds `--bucket=my-bucket --location=global`, the bucket and location of the other examples on this page'),
    (re.compile(r'^logging-read\.md$'), re.compile(r'(--bucket=<bucket-id> --location=\[LOCATION\])(?! --view)'), r'\1 --view=VIEW_ID',
     'the "global log bucket" example passes `--bucket` and `--location` without `--view`; the `--bucket` description says "If this argument is provided then '
     '--location and --view must also be specified" (gcloud 593.0.0: "argument --view: Must be specified"), so the runnable form adds `--view=VIEW_ID` '
     '(for example `_AllLogs` or `_Default`, as in the other bucket examples on this page)'),
    (re.compile(r'^logging-scopes\.md$'), re.compile(r'(?<=,)\s+(?=projects/)|,$'), '',
     'the multi-resource example writes `--resource-names` as a comma list with spaces after the commas and a trailing comma; the shell splits it at the spaces '
     '(gcloud 593.0.0: "unrecognized arguments"), so the runnable form writes the list without spaces or the trailing comma'),
    (re.compile(r'^logging-settings\.md$'),
     re.compile(r'^gcloud logging settings update (.*)--disable-default-sink=false --analytics-mode=required$'),
     r'gcloud beta logging settings update \1--no-disable-default-sink --analytics-mode=required',
     'the analytics example passes `--analytics-mode`, which the GA command does not have in 593.0.0 ("unrecognized arguments"); '
     '`gcloud beta logging settings update` has it, so the runnable form uses the beta command. In addition, `--disable-default-sink` is a boolean flag that '
     'takes no value (gcloud 593.0.0: "ignored explicit argument \'false\'"); the flag description says to specify `--no-disable-default-sink` to enable a disabled `_Default` sink'),
    (re.compile(r'^logging-settings\.md$'), re.compile(r'--disable-default-sink=true\b'), '--disable-default-sink',
     '`--disable-default-sink` is a boolean flag that takes no value (gcloud 593.0.0: "ignored explicit argument \'true\'"); the runnable form passes '
     '`--disable-default-sink` to disable the `_Default` sink and `--no-disable-default-sink` (as the flag description says) to enable it'),
    (re.compile(r'^logging-settings\.md$'), re.compile(r'--disable-default-sink=false\b'), '--no-disable-default-sink',
     '`--disable-default-sink` is a boolean flag that takes no value (gcloud 593.0.0: "ignored explicit argument \'true\'"); the runnable form passes '
     '`--disable-default-sink` to disable the `_Default` sink and `--no-disable-default-sink` (as the flag description says) to enable it'),
    (re.compile(r'^monitoring-alerts\.md$'), re.compile(r'--filter="policy\.display_name="My Policy""'), '--filter=\'policy.display_name="My Policy"\'',
     'the "specific policy" example nests double quotes (`--filter="policy.display_name="My Policy""`), so the shell ends the quoting before `Policy` '
     '(gcloud 593.0.0: "unrecognized arguments: Policy"); the runnable form single-quotes the filter: `--filter=\'policy.display_name="My Policy"\'`'),
    (re.compile(r'^monitoring-policies-list\.md$'), re.compile(r'--sort-by "-display_name"'), '--sort-by=-display_name',
     'the reverse-order example passes `--sort-by "-display_name"` as a separate argument, which gcloud reads as a flag because it starts with `-` '
     '(gcloud 593.0.0: "argument --sort-by: expected one argument"); the runnable form attaches the value with `=`: `--sort-by=-display_name`'),
    (re.compile(r'^monitoring-snoozes\.md$'), re.compile(r'^gcloud monitoring snoozes update --snooze-from-file='), 'gcloud monitoring snoozes update MY-SNOOZE --snooze-from-file=',
     'the `--snooze-from-file` update example omits the `SNOOZE` positional argument, which the SYNOPSIS requires (`gcloud monitoring snoozes update SNOOZE`; '
     'gcloud 593.0.0: "argument SNOOZE: Must be specified"); the runnable form adds `MY-SNOOZE`, the snooze of the other examples on this page'),
]

# gcp-messaging-workflows: help の例が SYNOPSIS / フラグ説明と食い違う・シェルで壊れる箇所（gcloud 593.0.0 で確認）
_MW_SA = ('the example service account `example-service-account@example-project.gserviceaccount.iam.com` uses the domain `gserviceaccount.iam.com`; '
          'service account emails end in `iam.gserviceaccount.com` (`SA_NAME@PROJECT_ID.iam.gserviceaccount.com`), so the runnable form uses '
          '`example-service-account@example-project.iam.gserviceaccount.com`')
FILE_FIXES += [
    (re.compile(r'^eventarc-pipelines\.md$'), re.compile(r'@example-project\.gserviceaccount\.iam\.com'), '@example-project.iam.gserviceaccount.com', _MW_SA),
    (re.compile(r'^eventarc-pipelines\.md$'), re.compile(r"(?<=')--mediations="), ' --mediations=',
     "the mediation example joins `--destinations=http_endpoint_uri='https://example-endpoint.com'` and `--mediations=...` without a space, so `--mediations` becomes part of the "
     "`--destinations` value; the runnable form passes `--mediations` as its own flag"),
    (re.compile(r'^eventarc-pipelines\.md$'), re.compile(r'''(--mediations=transformation_template='message\.removeFields\(\["data\.credit_card_number","data\.ssn"\]\)')(?! --input-payload-format)'''),
     r'\1 --input-payload-format-json=',
     "the mediation example reads `data.credit_card_number` and `data.ssn` but sets no input payload format; the `--destinations` description says that when none of "
     "`input_payload_format_json`, `input_payload_format_avro_schema_definition` or `input_payload_format_protobuf_schema_definition` is set, the message data is treated as opaque "
     "binary and \"Any mediations on the pipeline that involve access to the data field will fail as persistent errors\"; the runnable form adds `--input-payload-format-json=`"),
    (re.compile(r'^eventarc-pipelines\.md$'), re.compile(r"(?<=')--logging_config="), ' --logging-config=',
     "the logging example joins `--destinations=http_endpoint_uri='https://example-endpoint.com'` and `--logging_config=INFO` without a space, so the setting becomes part of the "
     "`--destinations` value, and the flag in the SYNOPSIS is `--logging-config` (gcloud 593.0.0 rejects `--logging_config`: \"did you mean '--logging-config'?\"); "
     "the runnable form passes `--logging-config=INFO` as its own flag"),
    (re.compile(r'^managed-kafka-connect-clusters\.md$'), re.compile(r'--kafka-cluster=my-kafka-cluster OR (?=--kafka-cluster=)'), '',
     'the `create` example lists two alternatives for `--kafka-cluster` joined by `OR` (`--kafka-cluster=my-kafka-cluster OR --kafka-cluster=projects/PROJECT_ID/locations/us-central1/clusters/my-kafka-cluster`), '
     'which cannot be run as one command; the runnable form keeps the fully qualified cluster name (the cluster ID alone is also accepted)'),
    (re.compile(r'^managed-kafka-connect-clusters\.md$'), re.compile(r'--configs=KEY1=VALUE1,KEY2=VALUE2\.\.\. OR --config-file=my-config-file\.yaml'), '--configs=KEY1=VALUE1,KEY2=VALUE2',
     'the `update` example lists `--configs=KEY1=VALUE1,KEY2=VALUE2... OR --config-file=my-config-file.yaml`, but the SYNOPSIS allows only one of `--configs` and `--config-file`, and `...` is not part of the value; '
     'the runnable form keeps `--configs=KEY1=VALUE1,KEY2=VALUE2` (use `--config-file=FILE` instead to read the configs from a JSON or YAML file)'),
    (re.compile(r'^managed-kafka-connect-clusters\.md$'), re.compile(r'(--primary-subnet=projects/my-project/regions/us-central1/subnetworks/default)/1\b'), r'\1',
     'the `update` example passes `--primary-subnet=projects/my-project/regions/us-central1/subnetworks/default/1`, but the `--primary-subnet` description says the value is "Structured like: '
     'projects/{project}/regions/{region}/subnetworks/{subnet_id}"; the runnable form drops the trailing `/1`'),
    (re.compile(r'^managed-kafka-connect-clusters\.md$'), re.compile(r'(--dns-name=bootstrap\.myconnectorCluster\.us-central1\.managedkafka\.my-project\.cloud\.goog):9092\b'), r'\1',
     'the `update` example passes `--dns-name=bootstrap.myconnectorCluster.us-central1.managedkafka.my-project.cloud.goog:9092`, but `--dns-name` takes a "DNS domain name from the subnet\'s network to be made visible to the Connect Cluster", '
     'and the matching REST field `dnsDomainNames` gives the example `my-kafka-cluster.us-central1.managedkafka.my-project.cloud.goog` (no port); the runnable form drops the `:9092` port'),
    (re.compile(r'^managed-kafka-connect-clusters\.md$'), re.compile(r'--labels=KEY1=VALUE1,KEY2=VALUE2\.\.\.'), '--labels=key1=value1,key2=value2',
     'the `update` example passes `--labels=KEY1=VALUE1,KEY2=VALUE2...`, but the `--labels` description says keys and values may contain only hyphens, underscores, lowercase characters and numbers; '
     'the runnable form uses `--labels=key1=value1,key2=value2`'),
    (re.compile(r'^managed-kafka-connectors\.md$'), re.compile(r' OR$'), '',
     'the `create` and `update` examples end the `--configs` form with `OR` before the `--config-file` form; the runnable forms show the two alternatives as separate commands without `OR`'),
    (re.compile(r'^managed-kafka-connectors\.md$'), re.compile(r',\.\.\.(?=\s|$)|(?<=VALUE2)\.\.\.(?=\s|$)'), '',
     'the `--configs` values end with `...` (`cps.subscription="my-subscription",...` and `KEY1=VALUE1,KEY2=VALUE2...`) to mean "more keys"; gcloud 593.0.0 rejects `...` ("Bad syntax for dict arg"), '
     'so the runnable forms drop it'),
    (re.compile(r'^managed-kafka-connectors\.md$'), re.compile(r'\[?--task-retry-disabled=true\]?'), '--task-retry-disabled',
     'the examples pass `--task-retry-disabled=true`, but `--task-retry-disabled` is a boolean flag that takes no value (gcloud 593.0.0: "argument --task-retry-disabled: ignored explicit argument \'true\'"); '
     'the runnable forms pass `--task-retry-disabled`'),
    (re.compile(r'^pubsub-schemas\.md$'), re.compile(re.escape("""--definition="{ 'type': 'record', 'namespace': 'my.ns', 'name': 'KeyMsg', 'fields': [ { 'name': 'key', 'type': 'string' } ] }\"""")),
     """--definition='{ "type": "record", "namespace": "my.ns", "name": "KeyMsg", "fields": [ { "name": "key", "type": "string" } ] }'""",
     'the AVRO `commit` example quotes the keys and strings of `--definition` with single quotes (`{ \'type\': \'record\', ... }`), which is not valid JSON; '
     'the runnable form uses the double-quoted JSON of the AVRO `validate-schema` example on this page, inside single shell quotes'),
    (re.compile(r'^pubsub-schemas\.md$'), re.compile(r' To commit an equivalent AVRO schema revision, run:$'), '',
     'in the `commit` examples `gcloud help` runs the sentence "To commit an equivalent AVRO schema revision, run:" into the first command, so it would be passed as arguments; the runnable form ends the command at `--type=protocol-buffer`'),
    (re.compile(r'^pubsub-schemas\.md$'), re.compile(r'^(gcloud pubsub schemas validate-message) (--definition=\'\{ "type": "record".*--type=AVRO)$'),
     r"""\1 --message='{"key": "my-key"}' --message-encoding=JSON \2""",
     'the AVRO `validate-message` example omits `--message` and `--message-encoding`, which the SYNOPSIS requires (`--message=MESSAGE --message-encoding=MESSAGE_ENCODING`; gcloud 593.0.0: "Must be specified"); '
     'the runnable form adds the same message and encoding as the PROTOCOL_BUFFER example above it (`--message="{\\"key\\": \\"my-key\\"}" --message-encoding=JSON`)'),
    (re.compile(r'^pubsub-topics-update\.md$'), re.compile(r'--update-labels=KEY1=VAL1,KEY2=VAL2'), '--update-labels=key1=val1,key2=val2',
     'the `--update-labels` example uses the keys `KEY1` and `KEY2`, but label keys may contain only lowercase characters, numbers, hyphens and underscores (gcloud 593.0.0: "Bad value [KEY1]: Only hyphens (-), underscores (_), '
     'lowercase characters, and numbers are allowed"); the runnable form uses `key1=val1,key2=val2`'),
    (re.compile(r'^workflows-(?:describe|run)\.md$'), re.compile(r'`(--[a-z-]+=[^`\s]+)`'), r'\1',
     'the example wraps the flag in backticks (for example `` `--revision-id=000001-dc1` ``), which a shell runs as command substitution; the runnable form passes the flag without backticks'),
    (re.compile(r'^workflows-(?:run|execute)\.md$'), re.compile(r'--data=my-data\b'), "--data='{\"message\":\"my-data\"}'",
     'the example passes `--data=my-data`, but the `--data` description says the value is a "JSON string with data that will be passed to the workflow as an argument", '
     'and `my-data` is not valid JSON; the runnable form passes a JSON object in single shell quotes (`--data=\'{"message":"my-data"}\'`)'),
]


# --- gcp-devops（apphub / artifacts / builds / design-center / developer-connect）: help の例が SYNOPSIS と食い違うもの ---
_DV_REQ = ('the example gives only the command, without the {what} that the SYNOPSIS requires (gcloud 593.0.0: "{err}"); the runnable form adds sample values{extra}')
_DV_LOC = _DV_REQ.format(what='`--location`', err='argument --location: Must be specified', extra='')
_DV_OP = _DV_REQ.format(what='operation name and `--location`', err='argument (OPERATION : --location=LOCATION): Must be specified', extra='')
_DV_AC = _DV_REQ.format(what='account connector name and `--location`', err='argument ACCOUNT_CONNECTOR: Must be specified', extra='')
_DV_IC = _DV_REQ.format(what='insights config name and `--location`', err='argument (INSIGHTS_CONFIG : --location=LOCATION): Must be specified', extra='')
_DV_AR_REPO = ('the example relies on a repository (and location) that is set already ("under the current project, repository, and location"); without them gcloud 593.0.0 fails '
               '("Error parsing [repository] ... Failed to find attribute [repository]"); the runnable form passes `--repository=my-repo --location=us`, the repository and location of the paths in the examples on this page')
_DV_PS = ('the example relies on the `artifacts/repository` and `artifacts/location` properties, which `gcloud help` describes as set already ("the repository set in the artifacts/repository property in the default location"); '
          'without them gcloud 593.0.0 fails ("Failed to find attribute [repository]" and "Failed to find attribute [location]"); the runnable form passes `--repository=my-repository --location=us`, '
          'using the repository name of the other examples on this page and the `us` location used elsewhere in the Artifact Registry help')
FILE_FIXES += [
    (re.compile(r'^apphub-operations\.md$'), re.compile(r'^gcloud apphub operations list$'), 'gcloud apphub operations list --location=us-central1', _DV_LOC),
    (re.compile(r'^artifacts-attachments\.md$'), re.compile(r'^(gcloud artifacts attachments create) (--target=projects/[^/\s]+/locations/[^/\s]+/)(packages/\S+ --files=\S+)$'),
     r'\1 my-attachment \2repositories/my-repo/\3 --attachment-type=ATTACHMENT_TYPE --repository=my-repo --location=us-central1',
     'the example omits `--attachment-type`, the attachment name and the repository, which the SYNOPSIS requires (gcloud 593.0.0: "argument ... --attachment-type: Must be specified"); '
     'the help gives no value for `--attachment-type` ("Type of the attachment"), so the runnable form uses the placeholder `ATTACHMENT_TYPE`, `my-attachment` (the name used by the `delete` example) and `my-repo` / `us-central1` (from the target and the other examples); '
     'the example\'s `--target` also lacks the `repositories/REPOSITORY/` segment of an Artifact Registry version name (`projects/PROJECT/locations/LOCATION/repositories/REPOSITORY/packages/PACKAGE/versions/VERSION`, as in the `download` and `list` examples on this page), so the runnable form inserts `repositories/my-repo/`'),
    (re.compile(r'^artifacts-attachments\.md$'), re.compile(r'^(gcloud artifacts attachments list)(?= |$)(?!.*--repository)'),
     r'\1 --repository=my-repo --location=us', _DV_AR_REPO),
    (re.compile(r'^artifacts-rules\.md$'), re.compile(r'^gcloud artifacts rules delete my-repo$'),
     'gcloud artifacts rules delete my-rule --repository=my-repo --location=us',
     'the example says it deletes "a rule named my-rule" but passes `my-repo` as the RULE argument, which would delete a rule named `my-repo`; the runnable form passes `my-rule`. '
     'It also relies on a repository (and location) that is set already ("under the current project, repository, and location"); without them gcloud 593.0.0 fails ("Failed to find attribute [repository]"), so the runnable form passes `--repository=my-repo --location=us`, the repository and location of the other examples on this page'),
    (re.compile(r'^artifacts-rules\.md$'), re.compile(r'^(gcloud artifacts rules list)(?= |$)(?!.*--repository)'),
     r'\1 --repository=my-repo --location=us', _DV_AR_REPO),
    (re.compile(r'^artifacts-print-settings\.md$'), re.compile(r'^(gcloud artifacts print-settings (?:gradle|mvn|npm|python))(?= |$)(?!.*--repository)'),
     r'\1 --repository=my-repository --location=us', _DV_PS),
    (re.compile(r'^artifacts-print-settings\.md$'), re.compile(r'^(gcloud artifacts print-settings (?:gradle|mvn|npm|python) --repository=\S+)(?!.*--location)'),
     r'\1 --location=us', _DV_PS),
    (re.compile(r'^artifacts-versions\.md$'), re.compile(r'^(gcloud artifacts versions list)(?= |$)(?!.*--package)'),
     r'\1 --package=my_pkg',
     'the example omits `--package`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --package: Must be specified"); the runnable form adds `--package=my_pkg`, the package named by the other examples on this page'),
    (re.compile(r'^artifacts-repositories-create\.md$'), re.compile(r'^(gcloud artifacts repositories create my-repo --repository-format=docker --kms-key=projects/my-project/locations/(us)/\S+)$'),
     r'\1 --location=\2',
     'the `--kms-key` example omits `--location` (gcloud 593.0.0: "Error parsing [repository] ... Failed to find attribute [location]"); the runnable form adds `--location=us`, the location of the key in the example'),
    (re.compile(r'^artifacts-docker\.md$'), re.compile(r'^(gcloud artifacts docker images scan \S*)sha256:abcxyz\b'), r'\1sha256:' + '0' * 64,
     'the `images scan ... --remote` example passes the digest `sha256:abcxyz`, which is not a SHA-256 digest; gcloud 593.0.0 rejects it before scanning ("Extraction failed: could not parse the resource URI"); '
     'the runnable form uses a 64-digit placeholder digest (replace it with the digest of your image). The scan itself still needs the image, credentials and, for local images, Docker'),
    (re.compile(r'^builds-repositories\.md$'), re.compile(r'^gcloud builds repositories describe --region=us-central1$'),
     'gcloud builds repositories describe my-repo --connection=my-conn --region=us-central1',
     'the `describe` example (introduced as "To list all the Cloud Build connections") gives only `--region`, without the repository and `--connection` that the SYNOPSIS requires (gcloud 593.0.0: "REPOSITORY must be specified"); '
     'the runnable form adds `my-repo` and `--connection=my-conn`, the names used by the `delete` example on this page'),
    (re.compile(r'^builds-triggers-(?:create|update)-\d+\.md$'), re.compile(r'^(gcloud builds triggers (?:create|update) (?!.*--region).*--repository=projects/[^/\s]+/locations/([^/\s]+)/connections/\S+.*)$'), r'\1 --region=\2',
     'the 2nd gen repository examples name a repository in `us-west1` but omit `--region`; without it (and without the `builds/region` property) the trigger is created in, or looked up in, `global`, and the `--region` description of `triggers create` says that a region must be specified for 2nd gen repositories ("global is not supported"); the runnable form adds `--region=us-west1`, the location in the repository name'),
    (re.compile(r'^builds-log\.md$'), re.compile(r'`([0-9-]+)`'), r"'\1'",
     'the examples wrap the build ID in backticks (`` `123-456-789` ``), which a shell runs as command substitution, so no BUILD argument reaches gcloud; the runnable form quotes the ID with single quotes'),
    (re.compile(r'^builds-cancel\.md$'), re.compile(r"^(gcloud builds cancel '[^']+'), ('[^']+')$"), r'\1 \2',
     "the multiple-builds example separates the IDs with a comma (`'123-456-789', '987-654-321'`); BUILDS is a space-separated list (SYNOPSIS `BUILDS [BUILDS ...]`), so the comma would become part of the first ID; the runnable form drops it"),
    (re.compile(r'^builds-connections-create\.md$'), re.compile(r'(--service-directory-service=projects/[^/\s]+/)(namespaces/)'), r'\1locations/us-central1/\2',
     'the `--service-directory-service` value `projects/myproj/namespaces/x/services/mysds` lacks the `locations/LOCATION/` segment of a Service Directory service name (`projects/*/locations/*/namespaces/*/services/*` in the Service Directory API, servicedirectory.v1 `projects.locations.namespaces.services`; see the `gcp-networking` skill); the runnable form inserts `locations/us-central1/`, the `--region` of the same example'),
    (re.compile(r'^builds-connections-create\.md$'), re.compile(r'^(gcloud builds connections create github-enterprise .*?) --app-slug=gcb-app( .*--app-slug=myapp)'), r'\1\2',
     'the complete-connection example passes `--app-slug` twice (`gcb-app` and `myapp`); gcloud keeps the last value, so the runnable form drops the first one'),
    (re.compile(r'^builds-submit\.md$'), re.compile(r'^(gcloud builds submit "?projects/[^/\s]+/locations/([^/\s]+)/connections/\S+ --revision=\S+)$'), r'\1 --region=\2',
     'the repository examples omit `--region`; the `--region` description on this page says that without it (and without the `builds/region` property) the region is `global`, and that a region must be specified for 2nd gen repositories ("global is not supported"); the runnable form adds `--region=us-west1`, the location in the resource name'),
    (re.compile(r'^builds-connections-create\.md$'), re.compile(r'^(gcloud builds connections create github-enterprise \S+)(?!.*--host-uri)'),
     r'\1 --host-uri=https://my.ghe-server.net',
     'the complete-connection example omits `--host-uri`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --host-uri: Must be specified"); the runnable form adds `--host-uri=https://my.ghe-server.net`, the host of the first example on this page'),
    (re.compile(r'^builds-triggers-create-2\.md$'), re.compile(r'^(gcloud builds triggers create (?:pubsub|webhook)) (?!.*--(?:build-config|inline-config|dockerfile))'),
     r'\1 --build-config=cloudbuild.yaml ',
     'the examples omit the build configuration, which the SYNOPSIS requires (one of `--build-config`, `--inline-config` or `--dockerfile`; gcloud 593.0.0: "(--build-config | --inline-config | [--dockerfile ...]) must be specified"); '
     'the runnable form adds `--build-config=cloudbuild.yaml`, the value used by the other `builds triggers create` examples'),
    (re.compile(r'^builds-triggers-create-2\.md$'), re.compile(r'^(gcloud builds triggers create pubsub) (?!.*--topic)'),
     r'\1 --topic=projects/my-project/topics/my-topic ',
     'the second Pub/Sub example ("listens to topic my-topic") omits `--topic`, which the SYNOPSIS requires (gcloud 593.0.0: "--topic must be specified"); the runnable form adds `--topic=projects/my-project/topics/my-topic`, the topic of the first example on this page'),
    (re.compile(r'^design-center-operations\.md$'), re.compile(r'^gcloud design-center operations (cancel|delete|describe)$'), r'gcloud design-center operations \1 my-operation --location=us-central1', _DV_OP),
    (re.compile(r'^design-center-operations\.md$'), re.compile(r'^gcloud design-center operations list$'), 'gcloud design-center operations list --location=us-central1', _DV_LOC),
    (re.compile(r'^design-center-spaces-application-templates-revisions-generate\.md$'), re.compile(r'--gcs-uri=gs://my-bucket'), '--artifact-location-gcs-uri=gs://my-bucket',
     'the Cloud Storage example passes `--gcs-uri=gs://my-bucket`, but the flag in the SYNOPSIS is `--artifact-location-gcs-uri` (gcloud 593.0.0: "unrecognized arguments: --gcs-uri=gs://my-bucket"); the runnable form uses `--artifact-location-gcs-uri=gs://my-bucket`'),
    (re.compile(r'^design-center-spaces-application-templates-components-connections\.md$'), re.compile(r'--(add-|remove-|clear-)?parameters\b'), r'--\1source-component-parameters',
     'the `connections create` and `connections update` examples use `--parameters`, `--add-parameters`, `--clear-parameters` and `--remove-parameters`, which these commands do not have '
     '(gcloud 593.0.0: "unrecognized arguments: --parameters=..."; for `update` it suggests `--add-source-component-parameters`); the SYNOPSIS has `--source-component-parameters` and `--destination-component-parameters` '
     'with `--add-` / `--clear-` / `--remove-` forms. The help does not say which side the examples mean; the runnable form uses the `source-component` flags, and the `destination-component` flags are the alternative (see FLAGS on this page)'),
    (re.compile(r'^design-center-spaces-catalogs-shares-sync\.md$'), re.compile(r'^gcloud design-center spaces catalogs shares sync (--catalog=my-catalog --space=my-space --location=us-central1 --async)$'),
     r'gcloud design-center spaces catalogs shares sync my-share \1',
     'the asynchronous example omits the share, which the SYNOPSIS requires (gcloud 593.0.0: "argument --catalog --location --space: SHARE must be specified"); the runnable form adds `my-share`, the share named in the text of the example'),
    (re.compile(r'^design-center-spaces-catalogs-shares-create\.md$'), re.compile(r'^(gcloud design-center spaces catalogs shares create projects/(?P<p>[^/\s]+)/locations/(?P<l>[^/\s]+)/\S+ --destination-space=)my-destination-space$'),
     r'\1projects/\g<p>/locations/\g<l>/spaces/my-destination-space',
     'the second example passes the share as a full resource name and the destination space as the bare ID `my-destination-space`; the project and location of the destination space then come only from `--project` / `core/project` and `--location`, '
     'and without them gcloud 593.0.0 fails ("Error parsing [destination_space] ... Failed to find attribute [location]"), while a different `core/project` would select a destination space in another project; '
     'the runnable form passes the destination space as a full name in the project and location of the share (`projects/my-project/locations/us-central1/spaces/my-destination-space`, the same space as the first example)'),
    (re.compile(r'^developer-connect-account-connectors\.md$'), re.compile(r'^gcloud developer-connect account-connectors (create|update)$'), r'gcloud developer-connect account-connectors \1 my-account-connector --location=us-central1', _DV_AC),
    (re.compile(r'^developer-connect-account-connectors\.md$'), re.compile(r'^gcloud developer-connect account-connectors (delete|describe)$'), r'gcloud developer-connect account-connectors \1 my-account-connector --location=us-central1', _DV_AC),
    (re.compile(r'^developer-connect-account-connectors\.md$'), re.compile(r'^gcloud developer-connect account-connectors list$'), 'gcloud developer-connect account-connectors list --location=us-central1', _DV_LOC),
    (re.compile(r'^developer-connect-insights-configs\.md$'), re.compile(r'^(gcloud developer-connect insights-configs update insights-config-name) --artifact-uri=us-\{location\}-docker\.pkg\.dev/(\S+) --build-project=\{build_project\}$'),
     r'\1 --artifact-uri=us-central1-docker.pkg.dev/\2 --build-project=my-project',
     'the `update` example writes the artifact URI host as `us-{location}-docker.pkg.dev` and the build project as `{build_project}`, template placeholders that are not valid values; '
     'the runnable form uses `us-central1-docker.pkg.dev` (an Artifact Registry host is `LOCATION-docker.pkg.dev`; `us-central1` is the location of the other examples on this page) and `my-project`, the project in the artifact URI'),
    (re.compile(r'^developer-connect-insights-configs\.md$'), re.compile(r'^(gcloud developer-connect insights-configs (?:create|update) insights-config-name)((?: --(?!location)\S+)+)$'),
     r'\1\2 --location=us-central1',
     'the `create` and `update` examples pass the short insights config name `insights-config-name` without `--location`, which the SYNOPSIS requires with a short name (`INSIGHTS_CONFIG : --location=LOCATION`); '
     'the location inside the `--app-hub-application` / artifact names is not used for the insights config; the runnable form adds `--location=us-central1`, the location of the other examples on this page'),
    (re.compile(r'^developer-connect-insights-configs\.md$'), re.compile(r'^gcloud developer-connect insights-configs (delete|describe)$'), r'gcloud developer-connect insights-configs \1 my-insights-config --location=us-central1', _DV_IC),
    (re.compile(r'^developer-connect-insights-configs\.md$'), re.compile(r'^gcloud developer-connect insights-configs list$'), 'gcloud developer-connect insights-configs list --location=us-central1', _DV_LOC),
    (re.compile(r'^developer-connect-insights-configs\.md$'), re.compile(r'^gcloud developer-connect insights-configs deployment-events list$'),
     'gcloud developer-connect insights-configs deployment-events list --insights-config=my-insights-config --location=us-central1',
     _DV_REQ.format(what='`--insights-config` and `--location`', err='argument (--insights-config : --location): Must be specified', extra='')),
    (re.compile(r'^developer-connect-operations\.md$'), re.compile(r'^gcloud developer-connect operations (cancel|delete|describe|wait)$'), r'gcloud developer-connect operations \1 my-operation --location=us-central1', _DV_OP),
    (re.compile(r'^developer-connect-operations\.md$'), re.compile(r'^gcloud developer-connect operations list$'), 'gcloud developer-connect operations list --location=us-central1', _DV_LOC),
    (re.compile(r'^developer-connect-connections-git-repository-links\.md$'), re.compile(r'\b(fetch-read(?:-write)?-token) \1\b'), r'\1',
     'the `fetch-read-token` and `fetch-read-write-token` examples repeat the command name (`fetch-read-token fetch-read-token`), so the second word is taken as GIT_REPOSITORY_LINK and the real link name as an extra argument '
     '(gcloud 593.0.0: "unrecognized arguments: my-git-repository-link"); the runnable form drops the repeated word'),
    (re.compile(r'^developer-connect-connections-git-repository-links\.md$'), re.compile(r'--location=us-central1-a$'), '--location=us-central1',
     'the `describe` example passes `--location=us-central1-a`, a zone, while its text says the location is `us-central1`; the runnable form uses `--location=us-central1`'),
]
PRE.update({
    'artifacts-packages.md': (
        [('packages/my-pkg"\n', 'packages/my-pkg"\'\n')],
        'the first `--filter` example opens `\'` before `name="` but never closes it after `my-pkg"`, so the shell keeps waiting for input and swallows the following text; the runnable form closes the quote'),
})
WARN.update({
    'builds-worker-pools.md': 'Incomplete example: the `--worker-disk-size=64GB` example is rejected by gcloud 593.0.0 ("argument --worker-disk-size: value must be greater than or equal to 100GB; received: 64GB"); '
        'the minimum is not stated in the help text, so the examples are kept as written. Use a size of at least 100GB',
})


def file_fixes(path):
    b = path.rsplit('/', 1)[-1]
    return [(rx, rp, why) for frx, rx, rp, why in FILE_FIXES if frx.search(b)]


_NESTED_WHY = ('the help text writes a single-quoted value that contains single-quoted words (`--filter=\'... = \'mycluster\' ...\'`), which the shell reads as '
               'the end and the start of the quoted value and drops the inner quotes (the filter then compares with a bare word); the runnable form '
               'writes the inner quotes as double quotes')


def _nested_single(cmd):
    """単一引用符で囲んだ値（`--filter='a = 'x' AND b'`）の中に help が単一引用符の語を入れたものを、内側だけ二重引用符にする
    （#2168 dataproc jobs list: そのままではシェルが引用を閉じて開き直し、内側の引用符が消える）。直した cmd と、直したか。"""
    did = False
    for t in tokens(cmd):
        m = re.fullmatch(r"((?:--[a-z0-9-]+=)?)'(.*)'", t, re.S)
        if not m or "'" not in m.group(2) or '"' in m.group(2) or "\\'" in m.group(2) or "''" in m.group(2):
            continue
        # 内側の引用符は、前が空白・`=`・`(`、後ろが空白・`)` の語だけ（`'a','b'` のように `,` でつなぐ値は、シェルの正しい連結なので触れない）
        inner = re.sub(r"(?<=[\s=(])'([^'\s][^']*)'(?=[\s)])", r'"\1"', m.group(2))
        if "'" in inner:
            continue
        cmd = cmd.replace(t, m.group(1) + "'" + inner + "'", 1)
        did = True
    return cmd, did


def fix(cmd, notes, extra=()):
    # ページ固有の訂正を先に当てる（汎用の置換で形が変わった後では一致しない・汎用の Notes が残るため）
    for rx, rp, why in list(extra) + list(FIXES):
        if rx.search(cmd):
            cmd = rx.sub(rp, cmd)
            notes.add(why)
    cmd, _nd = _nested_single(cmd)
    if _nd:
        notes.add(_NESTED_WHY)
    m = EXPIRY.search(cmd)
    if m and int(m.group(1)) != int(m.group(2)) + 1:
        y = int(m.group(2)) + 1
        cmd = EXPIRY.sub(f'timestamp("{y}-01-01T00:00:00Z"),title=expires_end_of_{m.group(2)}', cmd)
        notes.add(f'the condition expression `timestamp("{m.group(1)}-01-01T00:00:00Z")` contradicts its title and '
                  f'description (end of {m.group(2)}), so the runnable form uses `timestamp("{y}-01-01T00:00:00Z")`')
    return cmd


def needs(cmd, broken, extra=()):
    if broken:
        return True
    if any(rx.search(cmd) for rx, _, _ in list(FIXES) + list(extra)):
        return True
    m = EXPIRY.search(cmd)
    if m and int(m.group(1)) != int(m.group(2)) + 1:
        return True
    if _nested_single(cmd)[1]:
        return True
    return any(VAR.search(t) and "'" not in t and '"' not in t for t in tokens(cmd))


def process(path, check=False):
    s = open(path).read()
    if MARK in s or 'Corrected from the official docs (the help text above is verbatim)' in s:
        return False
    pat = re.compile(r'(^### (gcloud (?!alpha |beta )[^\n]+)\n\n```text\n(.*?)\n```\n)', re.S | re.M)
    changed = False
    notes = set()
    pre = PRE.get(path.rsplit('/', 1)[-1])
    ff = file_fixes(path)

    def rep(m):
        nonlocal changed
        block, body = m.group(1), m.group(3)
        ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        if not ex:
            return block
        text = ex.group(1)
        orig = text
        if pre:
            for old, new in pre[0]:
                if old in text:
                    text = text.replace(old, new)
                    notes.add(pre[1])
        # PRE で書き換えた例は折り返しが無くても runnable form に載せる（訂正済みの形を示すため）
        before = {c for c, _ in parse_examples(orig)} if text != orig else None
        sel = [(c, b) for c, b in parse_examples(text)
               if c.startswith('gcloud') and (needs(c, b, ff) or (before is not None and c not in before))]
        if not sel:
            return block
        # 訂正も変数のクォートも無く、行を結合しただけで help の例（parse_examples で結合した形）と同じになる runnable form は作らない。
        # 後の iam_note() が「help の例と同じ runnable form」として外すため、作ると再実行のたびに作っては外し、--check が変更ありと報告していた
        _hc = {' '.join(c.split()) for c, _ in parse_examples(text)} - quote_wrapped_examples(text)
        if text == orig and all(fix(c, set(), ff) == c and ' '.join(render(c).replace(' \\\n', ' ').split()) in _hc for c, _ in sel):
            return block
        changed = True
        # Adapted 行には実際に行った変更だけを書く（行わないクォートを主張すると Codex / 点検で指摘される）
        # 訂正の結果、同じブロック内の別の例と同一になったコマンドは 1 回だけ載せる
        cmds = list(dict.fromkeys(render(fix(c, notes, ff)) for c, b in sel))
        what = []
        if any(b for _, b in sel):
            what.append('lines wrapped by `gcloud help` are joined')
        if any(VAR.search(t) and "'" not in t and '"' not in t for c, _ in sel for t in tokens(fix(c, set(), ff))):
            what.append('`$VARIABLE` placeholders are quoted')
        if any(fix(c, set(), ff) != c for c, _ in sel) or (before is not None and any(c not in before for c, _ in sel)):
            what.append('the corrections listed in Notes are applied')
        if not what:
            what.append('the commands are rewritten so that they run as described (see Notes)')
        add = (f'\n{MARK}(s) above: ' + ', '.join(what[:-1]) + (' and ' if len(what) > 1 else '') + what[-1] + '.\n\n'
               '```bash\n' + '\n\n'.join(cmds) + '\n```\n')
        return block + add

    ns = pat.sub(rep, s)
    extra = EXTRA.get(path.rsplit('/', 1)[-1])
    if extra:
        # 3 要素目があれば、その見出し（GA の ### gcloud ...）のブロックの後ろに置く。無ければ最初の GA ブロック
        m0 = (next(m for m in pat.finditer(ns) if m.group(2).strip() == extra[2]) if len(extra) > 2 else pat.search(ns))
        add = (f'\n{MARK}(s) above: the commands are rewritten so that they run as described (see Notes).\n\n'
               '```bash\n' + '\n\n'.join(extra[0]) + '\n```\n')
        ns = ns[:m0.end()] + add + ns[m0.end():]
        notes.add(extra[1]); changed = True
    prose = PROSE.get(path.rsplit('/', 1)[-1])
    dep = DEPRECATED.get(path.rsplit('/', 1)[-1])
    # DESCRIPTION / フラグ説明の DEPRECATED は dep_note() が別途（冪等に）Notes へ書く
    warn = WARN.get(path.rsplit('/', 1)[-1])
    if warn and warn.startswith('Not in the help text: '):
        # help の版が上がって DESCRIPTION が同じ文を持つようになった警告は、書き出しを合わせる（機械照合。先頭の動詞は活用が違うので除く）
        _body = re.sub(r'\s+', ' ', ns.split('\n## Notes')[0]).lower()
        _q = [re.sub(r'\s+', ' ', q).lower().split('. ')[0].rstrip('.').split(' ', 1)[-1] for q in re.findall(r'"([^"]{20,})"', warn)]
        if _q and all(q in _body for q in _q):
            warn = 'Same as the DESCRIPTION in the help text above: ' + warn[len('Not in the help text: '):]
    if changed or prose or dep or warn:
        note = '' if not changed else ('- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves '
                '`$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted '
                'follows the help text.\n')
        if prose:
            note += f'- Corrected from the official docs (the help text above is verbatim): {prose}.\n'
            changed = True
        if dep:
            note += f'- {dep}.\n'
            changed = True
        if warn:
            note += f'- {warn}.\n'
            changed = True
        for why in sorted(notes):
            why = _ANGLE_PAGE_WHY if (why == _ANGLE_GENERIC_WHY and path.rsplit('/', 1)[-1] in ANGLE_CAUTION_PAGES) else why
            note += f'- Corrected from the official docs (runnable form only; the help text above is verbatim): {why}.\n'
        # PROSE / DEPRECATED / WARN の行は例の書き換えと違って MARK を残さないため、再実行のたびに同じ行が重なる。
        # 既に Notes にある行は足さず、足す行が無く例も書き換えていなければ変更なしとする（冪等）
        note = ''.join(ln for ln in note.splitlines(keepends=True) if ln not in ns)
        if not note and ns == s:
            return False
        i = ns.index('## Notes\n') + len('## Notes\n\n')
        ns = ns[:i] + note + ns[i:]
        if check:
            print(path)
        else:
            open(path, 'w').write(ns)
    return changed


GA_BLOCK = re.compile(r'^### (gcloud (?!alpha |beta )[^\n]+)\n\n```text\n(.*?)\n```\n', re.S | re.M)
AUTO_DEP = re.compile(r'^- Deprecated(?: \(quoted from the 59[36]\.0\.[01] help[^)]*\))?: (?:the 59[36]\.0\.[01] help marks th(?:is|ese) command|`).*\n', re.M)


# dep_note の行に足すページ固有の補足（同梱 gcloud 593.0.0 で確認した事実）。ファイル名 → 文
DEP_EXTRA = {
    'sql-instances-restore-backup.md': 'the help names the beta command as the replacement, but the GA command '
        '`gcloud sql backups restore` also exists in 593.0.0 (see `sql-backups.md`)',
}


def _para(text, start):
    """start から次の空行までの段落を 1 行に畳む"""
    return ' '.join(text[start:].split('\n\n', 1)[0].split())


# 列挙値・文中の非推奨表記の拾い上げ（2026-11-17 追加）を適用するスキル。収録済みスキルへは別 PR で広げる
DEP_V2_SKILLS = {'gcp-compute', 'gcp-foundation', 'gcp-cli', 'gcp-run', 'gcp-storage', 'gcp-databases-relational', 'gcp-databases-nosql', 'gcp-gke', 'gcp-networking', 'gcp-security', 'gcp-security-compliance'}


# gcp-observability: help の本文の誤記と、help に無い提供状況（公式ガイドで確認）
# gcp-messaging-workflows: enrollments の help 例は Advanced が直接受け取れない Pub/Sub のイベント種別を CEL に使う
PROSE['eventarc-enrollments.md'] = (
    'the `create` and `update` examples match `message.type == \'google.cloud.pubsub.topic.v1.messagePublished\'`, but Eventarc Advanced does not support '
    'direct events from Cloud Pub/Sub (https://docs.cloud.google.com/eventarc/docs/event-types, retrieved 2026-11-18), so an enrollment with this expression '
    'matches no Google-sourced Pub/Sub events; use an event type that Eventarc Advanced supports, for example `google.cloud.dataflow.job.v1beta3.statusChanged` '
    '(the example of https://docs.cloud.google.com/eventarc/advanced/docs/receive-events/create-enrollment), or a type that your own publisher sends to the bus')
PROSE['service-health-organization-events.md'] = (
    'the positional argument description gives the form '
    '`organizations/{organization_id}/locations/locations/global/organizationEvents/{event_id}`, which repeats `locations`; '
    'the resource name is `organizations/{organization_id}/locations/global/organizationEvents/{event_id}` '
    '(the `locations/{location}` segment, with `global` as the location used in the example)')
PROSE['pubsub-schemas.md'] = (
    'the `delete-revision` example says `To roll back to an existing schema revision called "key-schema" with revision_id: "0a0b0c0d", run:`, '
    'but `gcloud pubsub schemas delete-revision key-schema@0a0b0c0d` deletes that revision ("delete a Pub/Sub schema revision"); to roll back to the revision, run '
    '`gcloud pubsub schemas rollback key-schema --revision-id=0a0b0c0d` (the `rollback` example on this page)')
PROSE['pubsub-lite-subscriptions.md'] = (
    'the `--partition` description of `ack-up-to` says to run `gcloud pubsub lite-topic describe TOPIC --location=ZONE`; the command group is `lite-topics`, '
    'so run `gcloud pubsub lite-topics describe TOPIC --location=ZONE`')
EXTRA['pubsub-lite-operations.md'] = (['gcloud pubsub lite-operations describe operation-id --location=us-central1-a'],
    'the `list` DESCRIPTION says "To describe a listed operation, run:" and gives `gcloud pubsub lite-operations list operation-id --location=us-central1-a`, '
    'but `list` takes no positional argument (SYNOPSIS: `gcloud pubsub lite-operations list --location=LOCATION ...`); the runnable form uses `describe` '
    '(SYNOPSIS: `gcloud pubsub lite-operations describe (OPERATION : --location=LOCATION)`)',
    'gcloud pubsub lite-operations list')
_GRPC = ('GCLOUD_PY="$(gcloud info --format=\'value(basic.python_location)\')"\n'
         '"$GCLOUD_PY" -m venv "$HOME/.venvs/gcloud-grpc"\n'
         '"$HOME/.venvs/gcloud-grpc/bin/python" -m pip install grpcio \'setuptools<81\'\n'
         'export CLOUDSDK_PYTHON="$HOME/.venvs/gcloud-grpc/bin/python"\n'
         'export CLOUDSDK_PYTHON_SITEPACKAGES=1')
for _p, _c in (('pubsub-lite-subscriptions.md', 'gcloud pubsub lite-subscriptions subscribe'), ('pubsub-lite-topics.md', 'gcloud pubsub lite-topics publish')):
    EXTRA[_p] = ([_GRPC],
        'the DESCRIPTION of `' + _c + '` installs the gRPC client library with `sudo pip3 install grpcio`, which installs a third-party package into the system Python as root; '
        'the runnable form installs it into a virtual environment created from the interpreter that gcloud already uses (`gcloud info --format=\'value(basic.python_location)\'`, '
        'so the Python version matches, as `gcloud topic startup` requires for `CLOUDSDK_PYTHON` on macOS archived installs) and points gcloud at it with `CLOUDSDK_PYTHON`. '
        'Tested with gcloud 593.0.0 on macOS (Python 3.14): `grpcio` alone was not enough, because the bundled Pub/Sub Lite library imports `pkg_resources`, which setuptools 81 and later '
        'no longer provide (its warning says "Refrain from using this package or pin to Setuptools<81"), so the runnable form also installs `setuptools<81`. '
        '`gcloud topic startup` says that configuring the interpreter is only supported in specific scenarios; on installs where gcloud manages its own Python, follow that topic',
        _c)
EXTRA['workflows-deploy.md'] = ([
    'workflow_name=my-workflow',
    'gcloud workflows deploy "${workflow_name}" --clear-env-vars',
    "cat > env_vars.yaml <<'EOF'\npolicy: global\nretry_count: 5\nEOF\ngcloud workflows deploy \"${workflow_name}\" --env-vars-file=env_vars.yaml",
    'gcloud workflows deploy "${workflow_name}" --remove-env-vars=policy,retry_count',
    'gcloud workflows deploy "${workflow_name}" --set-env-vars=policy=global,retry_count=5',
    'gcloud workflows deploy "${workflow_name}" --update-env-vars=policy=regional,retry_count=2'],
    'the `Example:` lines of the environment-variable flags expand `${workflow_name}` unquoted, which splits a value that contains spaces and expands glob characters; '
    'the runnable form sets `workflow_name` and quotes it (`"${workflow_name}"`). The `--remove-env-vars` example ends its list with `...` (`policy,retry_count...`), '
    'which would be taken as part of the key `retry_count...`; the runnable form drops it. The `--env-vars-file` example writes the `env_vars.yaml` content shown under '
    '"Inside env_vars.yaml" to a file first',
    'gcloud workflows deploy')
for _p in ('pubsub-lite-operations.md', 'pubsub-lite-reservations.md', 'pubsub-lite-subscriptions.md', 'pubsub-lite-topics.md'):
    WARN[_p] = 'Deprecated: '+'the Pub/Sub Lite documentation says "Pub/Sub Lite is deprecated. Effective January 31, 2027, Pub/Sub Lite will be turned down.", "Pub/Sub Lite is no longer available for new customers after September 24, 2024." and that projects that did not use Pub/Sub Lite between April 15, 2025 and July 15, 2025 cannot access it starting on July 15, 2025; it recommends migrating to Google Cloud Managed Service for Apache Kafka (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-managed-service-for-apache-kafka) or Pub/Sub (https://docs.cloud.google.com/pubsub/lite/docs/migrate-pubsub-lite-to-pubsub) (https://docs.cloud.google.com/pubsub/lite/docs, retrieved 2026-11-18). The `gcloud pubsub lite-*` commands are still in the gcloud 593.0.0 help'
for _p in ('source-repos.md', 'source-project-configs.md'):
    WARN[_p] = 'Deprecated (End of Sale): ' + 'the Cloud Source Repositories documentation says "Effective June 17, 2024, Cloud Source Repositories isn\'t available to new customers. If your organization hasn\'t previously used Cloud Source Repositories, you can\'t enable the API or use Cloud Source Repositories." and "Cloud Source Repositories is End of Sale. In preparation for the deprecation of this service, this page outlines migration options for multiple use cases. A shutdown date will be communicated at least one year before the shutdown occurs to provide time for you to successfully migrate to an alternative product." (https://docs.cloud.google.com/source-repositories/docs/enable-disable-cloud-source-repositories, https://docs.cloud.google.com/source-repositories/docs/migration-guides, retrieved 2026-11-19). Migration to Secure Source Manager is covered in the `secure-source-manager` category'
WARN['trace-sinks.md'] = (
    'Deprecated: the Cloud Trace guide says that as of February 18, 2026 export of span data to BigQuery by using Cloud Trace sinks is deprecated, '
    'that you cannot create or modify trace sinks, and that sinks used to export spans to BigQuery will be removed on or after February 18, 2027 '
    '(https://docs.cloud.google.com/trace/docs/trace-export-overview, retrieved 2026-11-18). The `create` and `update` commands are still in the gcloud 593.0.0 alpha help; '
    'use Observability Analytics instead (https://docs.cloud.google.com/trace/docs/analytics-migrate)')

# Infra Manager: フラグ説明（--gcs-source / --git-source-* / --local-source / --input-values / --inputs-file）の例は
# `projects/p1/location/...`（正しくは `locations`）で、previews create はリソース名が `deployments/my-deployment`、
# git の例は `--git-source-repo` 行末の `\` が欠けている。EXAMPLES 節の正しい例に合わせた実行可能形を置く
for _kind, _verb, _name in (('deployments', 'apply', 'deployments/my-deployment'), ('previews', 'create', 'previews/my-preview')):
    _r = f'gcloud infra-manager {_kind} {_verb} \\\n    projects/p1/locations/us-central1/{_name} \\\n    '
    EXTRA[f'infra-manager-{_kind}.md'] = ([
        _r + '--gcs-source="gs://my-bucket"',
        _r + '--git-source-repo="https://github.com/examples/repository.git" \\\n    --git-source-directory="staging/compute" --git-source-ref="mainline"',
        _r + '--local-source="./path/to/blueprint"',
        _r + '--gcs-source="gs://my-bucket" \\\n    --input-values=projects=p1,region=r',
        _r + '--gcs-source="gs://my-bucket" \\\n    --inputs-file=path-to-tfvar-file.tfvar'],
        f'the examples in the `--gcs-source`, `--git-source-directory`, `--git-source-ref`, `--git-source-repo`, `--local-source`, `--input-values` and '
        f'`--inputs-file` descriptions write the resource name as `projects/p1/location/us-central1/deployments/my-deployment`; the collection is `locations` '
        f'(as in the EXAMPLES section: `projects/p1/locations/us-central1/{_name}`)'
        + ('' if _kind == 'deployments' else ', and a preview is named `previews/PREVIEW_ID`, not `deployments/...`')
        + '. The three git examples also have no `\\` after `--git-source-repo=...`, so the shell ends the command there and runs '
        '`--git-source-directory=... --git-source-ref=...` as a separate command; the runnable forms use the corrected names and add the `\\`',
        f'gcloud infra-manager {_kind} {_verb}')


def dep_note(path, check=False):
    """help 本文の非推奨表記（コマンドの DESCRIPTION 冒頭・フラグ説明の "Flag --x is deprecated"）を、移行先の文まで
    verbatim で引用した Notes 行にする。GA ブロックのみ対象。手書きの DEPRECATED 表があるページは触らない。冪等"""
    b = path.rsplit('/', 1)[-1]
    if b in DEPRECATED:
        return False
    s = open(path).read()
    items = []
    for m in GA_BLOCK.finditer(s):
        cmd, body = m.group(1).strip(), m.group(2)
        d = re.search(r'^DESCRIPTION\n( +)((?:\([A-Z]+\) )*(?:\(DEPRECATED\) |DEPRECATED: ))', body, re.M)
        if d:
            desc = body[d.end(2):]
            first = _para(desc, 0)
            rest = desc.split('\n\n', 1)[1] if '\n\n' in desc else ''
            second = _para(rest, 0) if rest else ''
            q = first if 'deprecated' in first.lower() or not second or 'deprecated' not in second.lower() else f'{first} {second}'
            items.append(f'`{cmd}`: "{q}"')
        seen = set()
        for f in re.finditer(r'Flag (--[a-z0-9-]+) is deprecated|The (--[a-z0-9-]+) argument is deprecated|Argument ([A-Z][A-Z0-9_]*) is deprecated', body):
            q = re.split(r' [A-Z][A-Z0-9_]* must be one of:', _para(body, f.start()))[0]
            fl = f.group(1) or f.group(2) or f.group(3)
            it = f'`{cmd} {fl}`: "{q}"'
            # 位置引数が必須の X と非推奨の追加 [X ...] に分かれている場合、非推奨なのは追加分だけ
            if f.group(3) and re.search(r'^ +%s\n' % fl, body, re.M) and re.search(r'^ +\[%s \.\.\.\]\n' % fl, body, re.M):
                it = (f'`{cmd} [{fl} ...]`: "{q}" (this applies only to the additional `[{fl} ...]` arguments; '
                      f'the first `{fl}` in the SYNOPSIS is still required)')
            seen.add(fl)
            if it not in items:
                items.append(it)
        # フラグ説明の冒頭が "(DEPRECATED)" のもの・"Flag --x has been removed." のもの。説明の範囲（次の同じか浅い
        # インデントの行まで）から、移行先を述べる段落（"(DEPRECATED)" 以外で deprecated / removed を含む最後の段落）を引用する
        for f in re.finditer(r'^( +)(--[a-z0-9-]+)[^\n]*\n\1 +\(DEPRECATED\) |^( +)Flag (--[a-z0-9-]+) has been removed\.', body, re.M):
            fl = f.group(2) or f.group(4)
            if fl in seen:
                continue
            seen.add(fl)
            if f.group(4):
                q = _para(body, f.start(3) + len(f.group(3)))
            else:
                ind = len(f.group(1))
                end = re.compile(r'^ {0,%d}\S' % ind, re.M).search(body, f.end())
                desc = body[f.end() - len('(DEPRECATED) '):end.start() if end else len(body)]
                paras = [' '.join(x.split()) for x in desc.split('\n\n') if x.strip()]
                mig = [x for x in paras[1:] if re.search(r'deprecated|removed', x, re.I)]
                q = mig[-1] if mig else paras[0]
            q = re.split(r' [A-Z][A-Z0-9_]* must be one of:', q)[0]
            it = f'`{cmd} {fl}`: "{q}"'
            if it not in items:
                items.append(it)
        # フラグ説明の冒頭が "DEPRECATED, use --y." のもの（compute の forwarding-rules / target-pools）
        for f in re.finditer(r'^( +)(--[a-z0-9-]+)[^\n]*\n\1 +(DEPRECATED, use --[a-z0-9-]+\.)', body, re.M):
            fl = f.group(2)
            if fl in seen:
                continue
            seen.add(fl)
            it = f'`{cmd} {fl}`: "{f.group(3)}"'
            if it not in items:
                items.append(it)
        # 列挙値の非推奨 "Value x is deprecated. Use --flag y instead."（直前のフラグ定義行に紐づける）
        for f in re.finditer(r'^ +(Value (\S+) is deprecated\.[^\n]*)', body, re.M):
            fls = re.findall(r'^ {5,7}(--[a-z0-9-]+)', body[:f.start()], re.M)
            if not fls:
                continue
            it = f'`{cmd} {fls[-1]} {f.group(2)}`: "{f.group(1).strip()}"'
            if it not in items:
                items.append(it)
        # フラグ説明の文中の "DEPRECATED: Use x instead."（#1274 r1 の Codex P1: gemini-gcp-enablement-settings の --disable-web-grounding）。
        # フラグの見出しは `--[no-]flag` の形もある。DESCRIPTION 冒頭の DEPRECATED は上で扱うので、FLAGS / POSITIONAL ARGUMENTS の節だけを見る
        for sec in re.finditer(r'^((?:[A-Z ]*FLAGS|POSITIONAL ARGUMENTS)\n)(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M):
            if sec.group(1).startswith('GCLOUD WIDE'):
                continue
            stxt = sec.group(2)
            for f in re.finditer(r'(?<=[.\s])DEPRECATED: [^.]*\.', stxt):
                hs = re.findall(r'^ {5,11}--(?:\[no-\])?([a-z0-9-]+)', stxt[:f.start()], re.M)
                if not hs:
                    continue
                fl = '--' + hs[-1]
                if fl in seen:
                    continue
                seen.add(fl)
                it = f'`{cmd} {fl}`: "{" ".join(f.group(0).split())}"'
                if it not in items:
                    items.append(it)
        if not any(f'/{sk}/' in path for sk in DEP_V2_SKILLS):
            continue
        def _flag_before(pos):
            fls = re.findall(r'^ {5,11}(--[a-z0-9-]+)', body[:pos], re.M)
            return fls[-1] if fls else None
        # 列挙値の説明が "(DEPRECATED)" / "[Deprecated]" / "Deprecated:" で始まるもの（値と直前のフラグに紐づける）
        for f in re.finditer(r'^( +)([a-z0-9][a-z0-9-]*)\n\1 +(?=\(DEPRECATED\) |\[Deprecated\] |Deprecated: )', body, re.M):
            fl = _flag_before(f.start())
            if not fl:
                continue
            if any(x.startswith(f'`{cmd} {fl} {f.group(2)}`') for x in items):
                continue
            # 値の説明は値名より深いインデントの行だけ（列挙値の間に空行が無いため段落では区切れない）
            lines = []
            for ln in body[f.end() - len(f.group(1)) - 2 if False else body.index('\n', f.start() + len(f.group(1))) + 1:].split('\n'):
                if len(ln) - len(ln.lstrip()) <= len(f.group(1)) or not ln.strip():
                    break
                lines.append(ln.strip())
            q = ' '.join(lines)
            it = f'`{cmd} {fl} {f.group(2)}`: "{q}"'
            if it not in items:
                items.append(it)
        # フラグ説明の途中の "DEPRECATED, use --y."、"DEPRECATION WARNING: ..."、"... is **DEPRECATED** ..." の段落
        for f in re.finditer(r'DEPRECATED, use\s+--[a-z0-9-]+\.|^ +DEPRECATION WARNING: |\*\*DEPRECATED\*\*', body, re.M):
            fl = _flag_before(f.start())
            if not fl or fl in seen:
                continue
            if f.group(0).startswith('DEPRECATED, use'):
                q = ' '.join(f.group(0).split())
            else:
                q = _para(body, body.rfind('\n\n', 0, f.start()) + 2)
            it = f'`{cmd} {fl}`: "{q}"'
            if it not in items:
                items.append(it)
    if not items:
        return False
    line = ('- Deprecated (quoted from the 596.0.1 help; the migration target is the one the help names): '
            + '; '.join(items))
    old = [v for v in re.findall(r'removed (?:by release|in version) (\d+)\.\d+\.\d+', ' '.join(items)) if int(v) < 596]
    if old:
        line += ('; the removal release named in the help is older than 596.0.1, but '
                 + ('it is' if len(items) == 1 else 'they are') + ' still in the 596.0.1 help')
    if b in DEP_EXTRA:
        line += '; ' + DEP_EXTRA[b]
    line += '.\n'
    # 同じ行が 1 行だけ既にあれば動かさない（後の iam_note() が Notes の先頭に行を足すため、2 回目の実行で順序だけが変わっていた）
    if AUTO_DEP.findall(s) == [line]:
        return False
    ns = AUTO_DEP.sub('', s)
    i = ns.index('## Notes\n') + len('## Notes\n\n')
    ns = ns[:i] + line + ns[i:]
    if ns == s:
        return False
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


# gcp-devops: Cloud Deploy の help の誤記（2026-11-19、PR #1136 の Codex 指摘）
FILE_FIXES += [
    (re.compile(r'^deploy-deploy-policies\.md$'), re.compile(r"--role='roles/roles/"), "--role='roles/",
     'the `remove-iam-policy-binding` example (and its introduction) writes the role as `roles/roles/clouddeploy.policyAdmin`, with `roles/` twice; '
     'the role ID is `roles/clouddeploy.policyAdmin`, as in the `add-iam-policy-binding` example on this page, so the runnable form uses that'),
]
FILE_FIXES += [
    (re.compile(r'^design-center-spaces-application-templates-components-update\.md$'), re.compile(r'(--parameters=key=\S+) --add-parameters='), r'\1 --parameters=',
     'the shorthand example passes both `--parameters` and `--add-parameters`, which the SYNOPSIS puts in mutually exclusive alternatives (`--parameters | --add-parameters --clear-parameters | --remove-parameters`), so gcloud rejects it; '
     'the runnable form repeats `--parameters` for the second pair, the shorthand form shown in the `--parameters` flag description ("--parameters=key=string,value={...} --parameters=key=string,value={...}")'),
]
FILE_FIXES += [
    (re.compile(r'^design-center-spaces-applications-(?:deploy|preview)\.md$'), re.compile(r'(--create-sa --service-account=)([^@\s]+)@\S+'), r'\1\2',
     'the example that creates "a specific service account" passes `--create-sa` with an email address (`my-service-account@my-project.iam.gserviceaccount.com`); '
     'the `--service-account` description on this page says that with `--create-sa` "this value is the ID of a new service account to be created (e.g., my-new-sa)", and the email format applies only "when not using --create-sa"; '
     'the runnable form passes the ID `my-service-account`'),
]
# gcp-devops: Application Design Center の App Hub 属性フラグの非推奨（help 本文は "Deprecated: Please refer to type instead."。dep_note() の型に一致しないため WARN で出す）
_DC_DEP = ('Deprecated flags: the help text marks `--criticality-level`, `--criticality-mission-critical` (`--[no-]criticality-mission-critical` in `update`) and `--environment` as deprecated ("Deprecated: Please refer to type instead."); '
           'use `--criticality-type` (`high`, `low`, `medium` or `mission-critical`) and `--environment-type` instead')
WARN.update({
    'design-center-spaces-applications-create.md': _DC_DEP + '. In `--component-parameters` (and its `--add-` / `--remove-` forms), the nested `applicationInfo.attributes.criticality.level`, `criticality.missionCritical` and `environment.environment` are deprecated the same way; use `criticality.type` and `environment.type`',
    'design-center-spaces-applications-update.md': _DC_DEP + '. In `--component-parameters` (and its `--add-` / `--remove-` forms), the nested `applicationInfo.attributes.criticality.level`, `criticality.missionCritical` and `environment.environment` are deprecated the same way; use `criticality.type` and `environment.type`',
    'design-center-spaces-application-templates-components-create.md': _DC_DEP,
    'design-center-spaces-application-templates-components-update.md': _DC_DEP,
})
PROSE['deploy-delivery-pipelines.md'] = (
    'the `delete` examples call targets sub-resources of the delivery pipeline ("sub-resources (targets, releases or rollouts)") that `--force` deletes. '
    'A target is a separate resource that several delivery pipelines can share (see the Cloud Deploy configuration pages of this skill); '
    'the `force` parameter of `projects.locations.deliveryPipelines.delete` deletes "all child resources under this pipeline" (releases and their rollouts), '
    'and the targets remain; delete them with `gcloud deploy targets delete` if they are no longer needed')


# gcp-iac: Deployment Manager のサポート終了（2026-04-01）と停止（2027-06-30）。help に告知が無いため WARN で出す
_DM_DEP = 'Deprecated: ' + 'the Deployment Manager documentation says "Support for Google Cloud Deployment Manager was discontinued on April 1, 2026.", "After June 30, 2027, you won\'t be able to use the Deployment Manager service, and it will be turned down. All related APIs and functions will no longer be supported." and "As of June 30, 2026, new users are blocked from enabling Google Cloud Deployment Manager V2 API or creating their first deployment."; it recommends Infrastructure Manager (https://docs.cloud.google.com/deployment-manager/docs/deprecations, retrieved 2026-11-19)'
FILE_FIXES += [
    (re.compile(r'^deployment-manager-deployments\.md$'), re.compile(r'\.\{jinja\|py\}'), '.jinja',
     'the `template.{jinja|py}` / `new_config.{jinja|py}` values are placeholders for a file name ending in `.jinja` or `.py` (the `--template` description: "Filename of a top-level jinja or python config template."); gcloud rejects the literal value with "The --template flag should only be used when using a template as your config file.", so the runnable form uses `.jinja`'),
]
# gcp-bigquery / gcp-knowledge-catalog: help の例の誤り（gcloud 593.0.0 のパース検査で確認）
FILE_FIXES += [
    (re.compile(r'^dataplex-entries-1\.md$'), re.compile(r'--entry_group='), '--entry-group=',
     'the `create` examples use `--entry_group=my-entry-group`; the flag is `--entry-group` (SYNOPSIS: `(ENTRY : --entry-group=ENTRY_GROUP --location=LOCATION)`) and gcloud 593.0.0 rejects the underscore form with "unrecognized arguments: --entry_group=my-entry-group (did you mean \'--entry-group\'?)"'),
    (re.compile(r'^dataplex-metadata-jobs\.md$'), re.compile(r'", "projects/'), '","projects/',
     'the `create` examples separate the values of `--import-entry-types`, `--import-aspect-types`, `--export-entry-types` and `--export-aspect-types` with `", "` (comma and space); the flags take a comma-separated list (`--import-entry-types=[IMPORT_ENTRY_TYPES,...]`) and gcloud 593.0.0 rejects the second value as an unrecognized argument, so the runnable form removes the space'),
    (re.compile(r'^dataplex-metadata-jobs\.md$'), re.compile(r'--location=us-central '), '--location=us-central1 ',
     'the `create` examples say "in location us-central1" and use entry groups in `locations/us-central1`, but pass `--location=us-central`; the runnable form uses `--location=us-central1`'),
]
# Data Catalog: 検索・カタログ機能は廃止（2026-06-01 停止）、Policy Tag Manager（taxonomies）は存続
_DC_Q = 'the Data Catalog deprecations page lists Data Catalog with deprecated date "February 3, 2025" and shutdown date "June 1, 2026", and says "This deprecation applies to Data Catalog metadata search and cataloging features (such as custom entries, entry groups, and tag templates). The Policy Tag Manager service (taxonomies and policy tags), which is used for column-level access control and dynamic data masking in BigQuery, isn\'t deprecated and continues to be served under the `datacatalog.googleapis.com` API endpoint. The `datacatalog.googleapis.com` API must remain enabled for projects that use BigQuery policy tags."; for metadata search and cataloging it points to Knowledge Catalog (https://docs.cloud.google.com/dataplex/docs/transition-to-dataplex-catalog) (https://docs.cloud.google.com/data-catalog/docs/deprecations, retrieved 2026-11-19)'
for _p in ('data-catalog-crawler-runs.md', 'data-catalog-crawlers.md'):
    WARN[_p] = 'Deprecated: ' + _DC_Q + '. The commands on this page belong to the deprecated metadata search and cataloging features; they are still in the gcloud 593.0.0 help'
for _p in ('data-catalog-taxonomies-add-iam-policy-binding.md', 'data-catalog-taxonomies-describe.md', 'data-catalog-taxonomies-export.md',
           'data-catalog-taxonomies-get-iam-policy.md', 'data-catalog-taxonomies-import.md', 'data-catalog-taxonomies-list.md',
           'data-catalog-taxonomies-policy-tags.md', 'data-catalog-taxonomies-remove-iam-policy-binding.md', 'data-catalog-taxonomies-set-iam-policy.md'):
    WARN[_p] = 'Not deprecated: the commands on this page manage Policy Tag Manager taxonomies and policy tags; ' + _DC_Q
for _p in ('deployment-manager-deployments.md', 'deployment-manager-manifests.md', 'deployment-manager-operations.md', 'deployment-manager-resources.md', 'deployment-manager-type-providers.md', 'deployment-manager-types.md'):
    WARN[_p] = _DM_DEP
WARN['deployment-manager-deployments.md'] += ('. In the `stop`, `cancel-preview` and `update` examples, `deployment-fingerprint` stands for a real fingerprint value '
    '(gcloud rejects the literal with "fingerprint cannot be decoded"); the `--fingerprint` description says "If not specified, a get deployment request will be made to fetch the latest fingerprint."')

FILE_FIXES += [
    (re.compile(r'^dataplex-(assets-create|lakes|zones)\.md$'), re.compile(r'--location=us-central(?![0-9a-z-])'), '--location=us-central1',
     'the examples say "in location us-central1" but pass `--location=us-central`, which is not a region ID; the runnable form passes `--location=us-central1`'),
]

_LAKE_MS = ('the `--metastore-service` flag takes `projects/{project_number}/locations/{location_id}/services/{service_id}` "where the location matches the location of the lake", '
            'but the `create` example omits `locations/{location_id}` and the `update` example writes `service/` for `services/`; the runnable form uses `projects/my-project/locations/us-central1/services/service-123abc` '
            'and `projects/test-lake/locations/us-central1/services/test-service`')
FILE_FIXES += [
    (re.compile(r'^dataplex-lakes\.md$'), re.compile(r'--metastore-service=projects/my-project/services/service-123abc'),
     '--metastore-service=projects/my-project/locations/us-central1/services/service-123abc', _LAKE_MS),
    (re.compile(r'^dataplex-lakes\.md$'), re.compile(r'(--metastore-service="projects/test-lake/locations/us-central1/)service/(test-service")'),
     r'\1services/\2', _LAKE_MS),
]

FILE_FIXES += [
    (re.compile(r'^dataplex-zones\.md$'), re.compile(r'(gcloud dataplex zones delete )test-lake( )'), r'\1test-zone\2',
     'the `delete` example says "To delete a Dataplex zone test-zone within lake test-lake" but passes `test-lake` as the `ZONE` positional argument, which would delete a zone named `test-lake`; the runnable form passes `test-zone`'),
]

# ---- agent-platform（gcp-agent-platform: ai / ai-platform / gemini / agent-registry）----
# 2026-11-21 のパース検査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した help 例の訂正。ファイル名はすべて gcp-agent-platform にだけ存在する。
# 値を help 自身（SYNOPSIS・フラグ定義・例の文）で決められるものだけ FILE_FIXES にし、location / region を推測で補う必要があるものは WARN に回す
# local-run の --requirements の未クォートの `>` は、#1267 r2 で help 本文の EXAMPLES もクォートする（HELP_TEXT_FIXES）ことにしたため、
# runnable form だけを直す FILE_FIXES から外した。durable/bak1265 に残る旧い Notes 行（「runnable form only; the help text above is verbatim」）は
# drop_stale() が _STALE_LINES から消す
_CJ_REQ_WHY = ('the `local-run` example passes `--requirements=pandas,scipy>=1.3.0` unquoted; the shell reads `>=1.3.0` as an output redirection, so gcloud '
               'receives only `--requirements=pandas,scipy` and the output goes to a file named `=1.3.0`; the runnable form single-quotes the value')
_IX_UPD_WHY = ('the `update` example ("To update index 123 under project example in region us-central1") omits the `INDEX` positional argument, '
               'which the SYNOPSIS requires (`(INDEX : --region=REGION)`; gcloud 593.0.0: "argument --region: INDEX must be specified."); the runnable form adds `123`, the index named in the text of the example')
_IE_UPD_WHY = ('the `update` example ("To update display name of index endpoint 123 under project example in region us-central1") omits the `INDEX_ENDPOINT` '
               'positional argument, which the SYNOPSIS requires (`(INDEX_ENDPOINT : --region=REGION)`; gcloud 593.0.0: "argument --region: INDEX_ENDPOINT must '
               'be specified."); the runnable form adds `123`, the index endpoint named in the text of the example')
# index-endpoints update は #1268 r2 で help 本文の例も直した（HELP_TEXT_FIXES）。runnable form だけを直す FILE_FIXES と旧い Notes 行は外す
_STALE_LINES = {'ai-custom-jobs.md': ['- Corrected from the official docs (runnable form only; the help text above is verbatim): ' + _CJ_REQ_WHY + '.\n'],
                'ai-index-endpoints.md': ['- Corrected from the official docs (runnable form only; the help text above is verbatim): ' + _IE_UPD_WHY + '.\n'],
                'ai-indexes.md': ['- Corrected from the official docs (runnable form only; the help text above is verbatim): ' + _IX_UPD_WHY + '.\n']}
_AP_DEVCONNECT = r'resource=developerconnect\.googleapis\.com/projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>(?=\s|$)'
FILE_FIXES += [
    (re.compile(r'^ai-persistent-resources\.md$'), re.compile(r'^(gcloud ai persistent-resources create )(?!.*--persistent-resource-id)'), r'\1--persistent-resource-id=PERSISTENT_RESOURCE_ID ',
     'the `create` example omits `--persistent-resource-id`, a required flag (SYNOPSIS and REQUIRED FLAGS: "User-specified ID of the Persistent Resource"; '
     'gcloud 593.0.0: "argument --persistent-resource-id: Must be specified."); the help gives no sample ID, so the runnable form uses the SYNOPSIS placeholder `PERSISTENT_RESOURCE_ID`'),
    (re.compile(r'^gemini-code-repository-indexes(?:-\d+)?\.md$'), re.compile(r'--repositories=(branchPattern=[^\s,]+),' + _AP_DEVCONNECT),
     r"--repositories='\1,resource=developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'",
     'the `repository-groups create` and `update` examples write the Developer Connect repository as `projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>` '
     'in an unquoted `--repositories` value; the angle-bracket placeholders are shell redirections when pasted into bash (and `branchPattern=.*` is a glob pattern), so the runnable form '
     'writes them as upper-case placeholders (`PROJECT`, `LOCATION`, `CONNECTION`, `REPOSITORY`) and single-quotes the value'),
    (re.compile(r'^gemini-code-repository-indexes(?:-\d+)?\.md$'), re.compile(r'--repositories=@/path/to/repositories\.json(?=\s|$)'), '--repositories=/path/to/repositories.json',
     'the file example passes `--repositories=@/path/to/repositories.json`; the flag description gives the file form as `--repositories=path_to_file.(yaml|json)`, without `@`, '
     'and gcloud 593.0.0 takes the `@` as part of the path ("Unable to read file [@/path/to/repositories.json]"); the runnable form drops the `@`'),
    # repository-groups delete の --location=us-central1 は #1271 r9 から help の例そのものに入る（説明文のロケーション、_attr_val）ため、runnable form だけの訂正から外した
    (re.compile(r'^gemini-code-repository-indexes(?:-\d+)?\.md$'), re.compile(r'^(gcloud gemini code-repository-indexes repository-groups (?:get|set)-iam-policy .*)--region=(us-central1)(?=\s|$)'), r'\1--location=\2',
     'the `repository-groups get-iam-policy` example passes `--region=us-central1`, but this command takes the location with `--location` '
     '(SYNOPSIS `(REPOSITORY_GROUP : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)`) and has no `--region` (gcloud 593.0.0: "unrecognized arguments: --region=us-central1"); '
     'the runnable form uses `--location=us-central1`'),
    (re.compile(r'^gemini-code-repository-indexes(?:-\d+)?\.md$'), re.compile(r'`(my-instance)`'), r"'\1'",
     'the `update` example wraps the instance ID in backticks (`` `my-instance` ``), which a shell runs as command substitution, so no `CODE_REPOSITORY_INDEX` argument reaches gcloud; '
     'the runnable form quotes the ID with single quotes'),
]
# help の EXAMPLES がコマンド名だけ（SYNOPSIS の必須のリソース名・--location 等が無い）のページ。値を推測で補わず WARN で必須引数を示す
_AP_BARE_T = ('Incomplete example{s}: {cmds} give{v} only the command, without the arguments that the SYNOPSIS requires ({req}); gcloud 593.0.0 rejects {it} '
              '({eg}"{err}"). Complete {it} from the SYNOPSIS and flags on this page')


def _ap_bare(cmds, req, err, one=False):
    return _AP_BARE_T.format(cmds=cmds, req=req, err=err, s='' if one else 's', v='s' if one else '', it='it' if one else 'them', eg='' if one else 'for example ')
_AP_CRUD = '`create`, `delete`, `describe`, `list` and `update`'


def _ap_settings(group, res, flag, extra=''):
    attrs = ' '.join(sorted(['--location=LOCATION', f'--{flag}={res}']))
    req = (f'`(RES : --location=LOCATION)` for `create`, `delete`, `describe` and `update`{extra}, `--location=LOCATION` for `list`; '
           f'`(SETTING_BINDING : {attrs})` for the `setting-bindings` `delete`, `describe` and `update` and, with `--target=TARGET`, `create`; '
           f'`(--{flag}={res} : --location=LOCATION)` for `setting-bindings list`').replace('RES', res)
    return _ap_bare(cmds=f'the `gcloud gemini {group}` {_AP_CRUD} examples and the `setting-bindings` {_AP_CRUD} examples',
                           req=req, err=f'argument ({res} : --location=LOCATION): Must be specified.')


def _ap_ops(group):
    return _ap_bare(cmds=f'the `gcloud {group} operations` `cancel`, `delete`, `describe`, `list` and `wait` examples',
                           req='`(OPERATION : --location=LOCATION)`; `--location=LOCATION` for `list`', err='argument (OPERATION : --location=LOCATION): Must be specified.')


WARN.update({
    'gemini-code-tools-settings.md': _ap_settings('code-tools-settings', 'CODE_TOOLS_SETTING', 'code-tools-setting',
        extra=' (`create` also requires `--enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]`)'),
    'gemini-data-sharing-with-google-settings.md': _ap_settings('data-sharing-with-google-settings', 'DATA_SHARING_WITH_GOOGLE_SETTING', 'data-sharing-with-google-setting'),
    'gemini-gda-observability-settings.md': _ap_settings('gda-observability-settings', 'GDA_OBSERVABILITY_SETTING', 'gda-observability-setting'),
    'gemini-gemini-gcp-enablement-settings.md': _ap_settings('gemini-gcp-enablement-settings', 'GEMINI_GCP_ENABLEMENT_SETTING', 'gemini-gcp-enablement-setting'),
    'gemini-gibq-observability-settings.md': _ap_settings('gibq-observability-settings', 'GIBQ_OBSERVABILITY_SETTING', 'gibq-observability-setting'),
    'gemini-logging-settings.md': _ap_settings('logging-settings', 'LOGGING_SETTING', 'logging-setting'),
    'gemini-release-channel-settings.md': _ap_settings('release-channel-settings', 'RELEASE_CHANNEL_SETTING', 'release-channel-setting'),
    'gemini-operations.md': _ap_ops('gemini'),
    'agent-registry-operations.md': _ap_ops('agent-registry'),
    'agent-registry-publishers.md': _ap_bare(cmds='the `gcloud agent-registry publishers` `describe` and `list` examples',
        req='`(PUBLISHER : --location=LOCATION)`; `--location=LOCATION` for `list`', err='argument (PUBLISHER : --location=LOCATION): Must be specified.'),
    'agent-registry-bindings.md': _ap_bare(cmds='the `gcloud agent-registry bindings fetch-available` example ("To fetch all bindings")',
        req='`--location=LOCATION`', err='argument --location: Must be specified.', one=True),
    'agent-registry-skills-list.md': _ap_bare(cmds='the `gcloud agent-registry skills list` example', req='`--location=LOCATION`', err='argument --location: Must be specified.', one=True),
    'agent-registry-skills-search.md': _ap_bare(cmds='the `gcloud agent-registry skills search` example', req='`--location=LOCATION`', err='argument --location: Must be specified.', one=True),
    'agent-registry-skills-delete.md': _ap_bare(cmds='the `gcloud agent-registry skills delete` example', req='`(SKILL : --location=LOCATION)`', err='argument (SKILL : --location=LOCATION): Must be specified.', one=True),
    'agent-registry-skills-describe.md': _ap_bare(cmds='the `gcloud agent-registry skills describe` example', req='`(SKILL : --location=LOCATION)`', err='argument (SKILL : --location=LOCATION): Must be specified.', one=True),
    'agent-registry-skills-create.md': _ap_bare(cmds='the `gcloud agent-registry skills create` example',
        req='`SKILL`; `--location` is optional in the SYNOPSIS, but with a short skill ID gcloud 593.0.0 fails with "Failed to find attribute [location]" unless `--location` or a fully qualified skill name is given',
        err='argument SKILL: Must be specified.', one=True),
    'agent-registry-skills-update.md': _ap_bare(cmds='the `gcloud agent-registry skills update` example',
        req='`SKILL`; `--location` is optional in the SYNOPSIS, but with a short skill ID gcloud 593.0.0 fails with "Failed to find attribute [location]" unless `--location` or a fully qualified skill name is given',
        err='argument SKILL: Must be specified.', one=True),
    'agent-registry-skills-revisions.md': _ap_bare(cmds='the `gcloud agent-registry skills revisions` `create`, `delete`, `describe` and `list` examples',
        req='`(REVISION : --location=LOCATION --skill=SKILL)`; `(--skill=SKILL : --location=LOCATION)` for `list`', err='argument (REVISION : --location=LOCATION --skill=SKILL): Must be specified.'),
    'ai-tensorboards.md': ('Incomplete examples: the `create` examples with `--description` and with `--labels` ("You may also provide a description" / "labels") omit `--display-name`, '
        'which the SYNOPSIS requires (gcloud 593.0.0: "argument --display-name: Must be specified."), and the `create`, `list` and short-ID `delete 12345` / `describe 12345` ("Or with flags") examples '
        'give no `--region`; without `--region` or the `ai/region` property, gcloud 593.0.0 fails with "Error parsing [region]" (`create`, `list`) or "Error parsing [tensorboard]" (`delete`, `describe`), '
        'or asks for a region when prompts are enabled ("choose one from the prompted list of available regions"). Add `--display-name` and `--region` (see FLAGS on this page)'),
    'ai-hp-tuning-jobs.md': ('Incorrect example: the `stream-logs` example repeats the command name (`stream-logs stream-logs HP_TUNING_JOB`), so `stream-logs` is taken as the job and '
        '`HP_TUNING_JOB` as an extra argument (gcloud 593.0.0: "unrecognized arguments: HP_TUNING_JOB"); the SYNOPSIS is `gcloud ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)`, '
        'and the example gives no `--region` (without it or the `ai/region` property, gcloud 593.0.0 fails with "Error parsing [hptuning_job]"). Pass the job ID and `--region` (see FLAGS on this page)'),
})
# 上の WARN のうち、例そのものに SYNOPSIS の必須部分を足した（_adapt_examples の synopsis_required）ページの Incomplete example 行は外す。
# durable/bak1265 の生成物には旧い行が残っているため、drop_stale() がその行を消す（WARN から外すだけでは process() が再追記しないだけで残る）
_STALE_WARN = {k: WARN.pop(k) for k in (
    'gemini-data-sharing-with-google-settings.md', 'gemini-gda-observability-settings.md', 'gemini-gemini-gcp-enablement-settings.md',
    'gemini-gibq-observability-settings.md', 'gemini-logging-settings.md', 'gemini-release-channel-settings.md', 'gemini-operations.md',
    'agent-registry-operations.md', 'agent-registry-publishers.md', 'agent-registry-bindings.md', 'agent-registry-skills-list.md',
    'agent-registry-skills-create.md', 'agent-registry-skills-update.md',
    'agent-registry-skills-search.md', 'agent-registry-skills-delete.md', 'agent-registry-skills-describe.md', 'agent-registry-skills-revisions.md')}
# hp-tuning-jobs stream-logs は #1268 r1 で例そのものを直した（HELP_TEXT_FIXES）。旧い Incorrect example 行は外す
_STALE_WARN['ai-hp-tuning-jobs.md'] = WARN.pop('ai-hp-tuning-jobs.md')
# tensorboards の delete の短い ID の例は、#1268 後続で既存リソースの ID と --region を補うようになったため、Incomplete の行から delete を外す
_STALE_WARN['ai-tensorboards.md'] = WARN['ai-tensorboards.md']
# 残りの create / list / describe も、例そのものに --display-name / --region を足した（HELP_TEXT_FIXES、ユーザー判断）ため WARN から外す
del WARN['ai-tensorboards.md']
# code-tools-settings の create は --enabled-tool の値の書式（[accountConnector=...],...）が一通りに決まらないため、create だけ Incomplete のまま
_STALE_WARN['gemini-code-tools-settings.md'] = WARN['gemini-code-tools-settings.md']
WARN['gemini-code-tools-settings.md'] = _ap_bare(
    cmds='the `gcloud gemini code-tools-settings create` example',
    req='`(CODE_TOOLS_SETTING : --location=LOCATION) --enabled-tool=[accountConnector=ACCOUNTCONNECTOR],[config=CONFIG],[handle=HANDLE],[tool=TOOL],[uriOverride=URIOVERRIDE]`',
    err='argument (CODE_TOOLS_SETTING : --location=LOCATION) --enabled-tool: Must be specified.', one=True)


def drop_stale(path, check=False):
    """_STALE_WARN / _STALE_LINES の旧い Notes 行をページから消す（冪等）。"""
    b = path.rsplit('/', 1)[-1]
    olds = ([f'- {_STALE_WARN[b]}.\n'] if b in _STALE_WARN else []) + _STALE_LINES.get(b, [])
    if not olds:
        return False
    s = open(path).read()
    ns = s
    for old in olds:
        ns = ns.replace(old, '')
    if ns == s:
        return False
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


WARN['ai-platform-models.md'] = ('Broad access: the third `add-iam-policy-binding` example ("for all authenticated users on a model with identifier my_model") grants `roles/ml.admin` to `allAuthenticatedUsers`, '
    'which the `--member` description defines as anyone who is authenticated with a Google account or a service account; for real models grant the role to a specific `user:` or `serviceAccount:` principal as in the first two examples')


# 変更系に加え、参照系（get-iam-policy / test-iam-permissions）も別プロジェクトの結果を取り違えないよう対象を明示する（#1265 の Codex P2）
IAM_SUB = re.compile(r'\b(add-iam-policy-binding|remove-iam-policy-binding|set-iam-policy|get-iam-policy|test-iam-permissions)\b')
# 予約済みの例示ドメイン（RFC 2606）とサービスアカウントのドメイン以外のメールアドレスを持つ principal
MEMBER = re.compile(r"(user|group|serviceAccount):([A-Za-z0-9._%+-]+@([A-Za-z0-9.-]+))")
SAFE_DOMAIN = re.compile(r'(^|\.)(example\.(com|org|net)|[a-z0-9-]+\.example)$|\.gserviceaccount\.com$')
PLACEHOLDER = {'user': 'PRINCIPAL_EMAIL', 'group': 'GROUP_EMAIL', 'serviceAccount': 'SERVICE_ACCOUNT_EMAIL'}
ANY_BLOCK = re.compile(r'^### (gcloud [^\n]+)\n\n```text\n(.*?)\n```\n', re.S | re.M)
RUN_AFTER = re.compile(r'\n' + re.escape(MARK) + r'\(s\) above: [^\n]*\n\n```bash\n(.*?)\n```\n', re.S)


# `--role` に渡すロール ID（トークン全体）。`roles/my-role` の `-` 以降を残して `ROLE_ID-role` にしていた（#1335 の Codex P0）ため、
# `-` もロール ID の文字として扱い、直後が区切り文字（ロール ID の文字でも `.` + 英数字でもない）のときだけ一致させる。
# 文末の `.` はロール ID に含めない。値を backtick で囲む help の例（bigtable の `--role=`roles/editor``）も同じく扱う
ROLE_ARG = re.compile(r"(--role[= ]['\"`]?)(roles/[A-Za-z0-9_.-]*[A-Za-z0-9_])(?![/A-Za-z0-9_-]|\.[A-Za-z0-9])")


def _role_tok(r):
    """ロール ID `r` のトークン全体だけに一致する正規表現（`roles/my` が `roles/my-role` の先頭に一致しないように）"""
    return re.compile(r'(?<![A-Za-z0-9_./-])' + re.escape(r) + r'(?![/A-Za-z0-9_-]|\.[A-Za-z0-9])')


def _role_sub(t):
    """`--role` に渡すロール ID のうち、gcp-* の IAM ロール一覧に無いものを `ROLE_ID` にする（help 本文の行と runnable form の両方で使う）。"""
    return ROLE_ARG.sub(lambda x: x.group(1) + ('ROLE_ID' if x.group(2) not in _known_roles() else x.group(2)), t)


# コマンド行の単独の `--`（gcloud の引数とアプリケーションへ渡す引数の区切り。`local-run ... -- --my-arg bar` 等）
_DASHDASH = re.compile(r'(?<!\S)--(?!\S)')


_SCOPE_RX = re.compile(r'(?<![\w-])--(?:folder|organization|billing-account)(?:[= ]|$)')


# resource-manager のこれらのグループは、`--project` を quota と billing のプロジェクトとして足す（QUOTA_PAGE の文面で説明する）ので、_names_org の対象にしない
_QUOTA_GROUP = re.compile(r'gcloud (?:(?:alpha|beta) )?resource-manager (?:tags|folders|boundaries|capabilities|capability-configs|semantic-tags|org-policies)\b')


def _names_org(cmd):
    """例（1 行に結合済み）が、位置引数か `--parent` で組織・フォルダーの完全名（`organizations/...` / `folders/...`）を渡すか。作用先はその名前で
    決まるので `--project=PROJECT_ID` を足さない（help の例にも無い。#4563）。ほかのフラグの値（`--endpoint=organizations/...`・`--compliance-framework=...` 等）は別のリソースを
    指し、作用先のプロジェクトは `--project` で決まるため数えない。"""
    if _QUOTA_GROUP.match(cmd):
        return False
    prev = ''
    for t in tokens(cmd):
        if t == '--':
            break
        val = prev.startswith('--') and '=' not in prev and prev != '--parent'  # `--flag value` の値かもしれないものは数えない
        if not val and re.match(r'''(?:--parent=)?["']?(?:organizations|folders)/''', t):
            return True
        prev = t
    return False


def _add_flag(cmd, flag):
    """1 行に結合済みのコマンドにフラグを足す。単独の `--` があればその前に入れる（後ろに入れると gcloud ではなくアプリケーションの
    引数になる。#1267 の Codex P1 / Bugbot: local-run の `-- --my-arg bar` の後ろに --project=PROJECT_ID が入っていた）。"""
    if flag.startswith('--project=') and (_SCOPE_RX.search(cmd) or _names_org(cmd)):
        return cmd  # `--folder` / `--organization` と排他のコマンド（gcloud が拒否する）と、組織・フォルダーの完全名を渡す例（作用先は名前で決まる）に --project を足さない
    if flag.startswith('--project=') and _block_mode(cmd) in ('noproj', 'norewrite'):
        return cmd  # block_modes.json（収録済み main が --project を足していないグループ）
    m = _DASHDASH.search(cmd)
    return (cmd[:m.start()] + flag + ' ' + cmd[m.start():]) if m else cmd + ' ' + flag


_SCOPE_CTX = {'full': '', 'syn': '', 'help': ''}  # 処理中のコマンド名と SYNOPSIS（_adapt_examples が設定）。_insert_flag_lines が `--project` を足してよいか決めるために使う


def _no_project_scope(cmd, full, syn):
    """例が、`--project` ではない対象（組織・フォルダー・access policy）で作用先を決めるか。そうなら `--project=PROJECT_ID` を足さない
    （`--folder` / `--organization` と排他のコマンドに併用すると gcloud が拒否し、`organizations/...` の完全修飾名や access policy で対象が決まるコマンドでは
    project は作用先ではない。#2372〜#2420 の再生成で、レビューが直した型が戻った: scc・assured・access-approval・access-context-manager）。"""
    if re.match(r'gcloud (?:(?:alpha|beta) )?access-context-manager\b', full or ''):
        return True
    if _block_mode(full) in ('noproj', 'norewrite'):
        return True
    if _names_org(cmd):
        return True
    toks = tokens(cmd)
    for t in toks:
        if t == '--':
            break
        if re.match(r'--(?:organization|folder)(?:=|$)', t):
            return True
        # `--parent` 以外のフラグの値が `organizations/...` / `folders/...` で始まる例は、
        # help が「このリソースは複数の型のどれか」と書き、その型に組織・フォルダー版がある（`networksecurity.organizations.locations.firewallEndpoints` と
        # `networksecurity.projects.locations.firewallEndpoints`）ときだけ対象にする
        if (re.match(r'''(?:--[a-z][a-z0-9-]*=)?["']?(?:organizations|folders)/''', t) and 'can be one of the following types' in ' '.join(_SCOPE_CTX.get('help', '').split())
                and re.search(r'\.(?:organizations|folders)\.', _SCOPE_CTX.get('help', ''))):
            return True
    return _excl_scope(cmd, syn)


def _insert_flag_lines(lines, i, j, flag):
    """help の EXAMPLES の lines[i..j]（1 例）にフラグを足し、新しい j を返す。単独の `--` がある行ではその前に入れ、
    無ければ末尾に `\\` で続く行として足す。"""
    if flag.startswith('--project=') and _no_project_scope(_joined(lines, i, j), _SCOPE_CTX['full'], _SCOPE_CTX['syn']):
        return j
    for q in range(i, j + 1):
        m = _DASHDASH.search(lines[q])
        if m:
            lines[q] = lines[q][:m.start()] + flag + ' ' + lines[q][m.start():]
            return j
    if _dangling_quote(lines, i, j):
        # 最後の行の引用符が閉じていない例（help の誤記）は、その行の後ろに足すと引用値の中に入るため、最後の行の前に入れる
        # （ページ別の訂正 HELP_TEXT_FIXES が最後の行の引用符を閉じる）
        ind = len(lines[j]) - len(lines[j].lstrip())
        lines.insert(j, ' ' * ind + flag + ' \\')
        return j + 1
    ind = _flag_indent(lines, i, j)
    # help の例の最後の行がすでに `\` で終わっている（help の誤記で続きの行が無い）ときは重ねない（#1320 の Codex P1: `2 \ \`）
    if not lines[j].rstrip().endswith('\\'):
        lines[j] = lines[j].rstrip() + ' \\'
    lines.insert(j + 1, ' ' * ind + flag)
    return j + 1


def _names_project(cmd):
    """例（1 行に結合済み）が対象のプロジェクトを自分で決めているか: `--project` があるか、位置引数が `projects/...` の完全修飾名か。
    `--location` / `--region` / `--zone` / `--parent` の完全修飾名（`--region=projects/p/locations/l` 等）も、help が「fully specified name」で
    project 属性を決めると書く親リソースの指定なので数える。別のリソースを指すフラグの値（`--auth-provider-binding=projects/...`、
    `--member=principal://.../projects/...` 等）の `projects/` は対象のプロジェクトを決めないため数えない
    （#1266 の Codex P0: bindings create が core/project に作られる例を、別フラグの値の `projects/` で見逃していた）。"""
    toks = tokens(cmd)
    prev = ''
    for t in toks:
        if t == '--':  # 以降はアプリケーションへ渡す引数
            break
        if t == '--project' or t.startswith('--project='):
            return True
        # help が任意の指定として書く `[--project=my-project]`（network-connectivity regional-endpoints describe）も、すでに project を名指している
        # （足すと `[--project=PROJECT_ID] --project=PROJECT_ID` の重複になる。ブラケットは HELP_TEXT_FIXES で外す）
        if re.match(r'\[--project(?:=|\])', t):
            return True
        if re.match(r"--(?:location|region|zone|parent)=['\"]?projects/", t):
            return True
        # `--flag value` の value は位置引数と区別できないため、`=` の無いフラグの直後の語は位置引数として数えない
        if not t.startswith('-') and not (prev.startswith('--') and '=' not in prev) and t.strip('\'"').startswith('projects/'):
            return True
        prev = t
    return False


def _iam_rewrite(c, mails, kinds):
    """IAM 変更コマンド（1 行に結合済み）を、対象プロジェクトと principal を明示する形に書き換える（それ以外はそのまま返す）。"""
    k = IAM_SUB.search(c)
    if not (c.startswith('gcloud') and k):
        return c
    kinds.add('cmd:' + k.group(1))
    for _rm in ROLE_ARG.finditer(c):
        kinds.add('role:' + _rm.group(2))
    # gcp-* の IAM ロール一覧に無いロール ID は例に固定値で残さず ROLE_ID にする（#1265 r16 の Codex P2、ユーザー判断）。元の ID と確認方法は Notes に出す
    c = _role_sub(c)

    def sub(m):
        if SAFE_DOMAIN.search(m.group(3).lower()):
            return m.group(0)
        kinds.add(k.group(1))
        mails.setdefault(m.group(2), PLACEHOLDER[m.group(1)])
        return m.group(1) + ':' + PLACEHOLDER[m.group(1)]
    c = MEMBER.sub(sub, c)
    if not _names_project(c) and not NARROW:
        kinds.add('project:' + k.group(1))
        c = _add_flag(c, '--project=PROJECT_ID')
    return c


# 公式例の `--api-key=<値>`（大文字のプレースホルダー以外）。実キーがシェル履歴・プロセス一覧に残るため、flags file から読む形にする（#1265 の Codex P1）
API_KEY = re.compile(r'--api-key=(?![A-Z_]+(?:\s|$))\S+')
API_KEY_FILE = '--flags-file=api-key-flags.yaml'


# 1 ブロックの EXAMPLES から外した set-iam-policy の例（1 行に結合済み）。代わりに同じリソースの読み取り専用の get-iam-policy の例を置く（#1265 r12）
_REMOVED_SET = []
_POLICY_ARG = re.compile(r'\s(?:\S+\.(?:json|ya?ml)|POLICY[-_]FILE\S*)(?=\s|$)')


# 読み取り例のリソース名に、そのリソースの命名規則に合わない help の名前（`my_instance`: Workbench / Notebooks のインスタンス名は小文字・数字・
# ハイフンのみ）がそのまま入る組み合わせ。プレースホルダーに置き換え、Notes に書く（#1370 r2 の Codex P0）
READONLY_NAME_FIXES = {
    ('workbench instances', 'my_instance'): ('INSTANCE_ID', 'the `gcloud workbench instances create` help says the instance name \"must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes\"'),
    ('notebooks instances', 'my_instance'): ('INSTANCE_ID', 'the `gcloud notebooks instances create` help says the instance name \"must be 1 to 63 characters long and contain only lowercase letters, numeric characters, and dashes\"'),
}


def _readonly_get_pf(cmd, full, syn, helptext, kinds, gsyn=''):
    """_readonly_get の結果に、事前確認の例の規則（変更系の例があるグループでは PROJECT_ID と既存リソースのプレースホルダー）を当てる（#1272 r1）。"""
    c = _readonly_get(cmd)
    if not NARROW:
        for (_grp, _old), (_new, _why) in READONLY_NAME_FIXES.items():
            if re.search(r'\bgcloud (?:(?:alpha|beta) )?' + re.escape(_grp) + r' ', c) and re.search(r'(?<![\w-])' + re.escape(_old) + r'(?![\w-])', c):
                c = re.sub(r'(?<![\w-])' + re.escape(_old) + r'(?![\w-])', _new, c)
                kinds.add('roname:' + _old + '\t' + _new + '\t' + _why)
    # help が任意のフラグを SYNOPSIS の書き方の `[--namespace=NAMESPACE]` で例に書くことがある（data-fusion set-iam-policy の namespace の例）。
    # そのままだと位置引数に数えられて _syn_positionals() がリソース名（`my-instance`）を落とし、角括弧も実行できない形で残るため、フラグとして渡す（#1344 r1）
    _ob = re.findall(r'(?<!\S)\[(--[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*)\](?!\S)', c)
    if _ob and not NARROW:
        c = re.sub(r'(?<!\S)\[(--[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*)\](?!\S)', r'\1', c)
        for _o in _ob:
            kinds.add('optbracket:' + _o)
    gfull = full.replace(' set-iam-policy', ' get-iam-policy')
    # set-iam-policy が主リソースを `--zone=ZONE` のフラグで取り、get-iam-policy は位置引数 `ZONE` で取るコマンド（edge-cloud zones）は、
    # 値を位置引数に戻す。存在しないフラグ（`get-iam-policy --zone=...`）を残すと、実行できない例になる
    c = _flag_to_positional(c, gfull, gsyn)
    c2 = _syn_positionals(c, gfull, (syn or '').replace(full, gfull))
    if c2 != c:
        c = c2
        kinds.add('readonly-syn')
    if _preflight('get-iam-policy', gfull):
        c0 = c
        c = _proj_sub(c)
        reps = id_replacements(c, gfull, 'get-iam-policy', (syn or '').replace(full, gfull).replace(' POLICY_FILE', ''), helptext)
        if reps:
            c = apply_id_replacements(c, gfull, reps)
        if c != c0:
            kinds.add('preflight:get-iam-policy')
    # 短い ID の読み取り例にも、SYNOPSIS が求める --region / --location を足す（IAM の例と同じ。#1342 の Codex P2 の同型）
    if not NARROW:
        for a in missing_resource_attrs(c, gfull, (syn or '').replace(full, gfull), helptext):
            c = _add_flag(c, a)
            kinds.add('iamattr:' + a)
            kinds.add('iamattrcmd:' + gfull + '\t' + a)
    if any(x.startswith('preflight:') for x in kinds) and re.search(r'--project=PROJECT_ID\b|projects/PROJECT_ID/', c):
        kinds.add('pfproj')
    return c


def _has_get_iam(page, full):
    """`full`（set-iam-policy）と同じグループに get-iam-policy があるか（ページの見出しか help のキャッシュで確かめる）。"""
    import os as _os
    gfull = full.replace(' set-iam-policy', ' get-iam-policy')
    if re.search(r'^### ' + re.escape(gfull) + r'$', page, re.M) or _prevhelp(gfull):
        return True
    h = _os.environ.get('HELP', '')
    return bool(h) and _os.path.isfile(_os.path.join(h, *gfull.split()[1:]))


def _page_get_syn(page, full):
    """ページにある、`full`（set-iam-policy）と同じグループの get-iam-policy のブロックの SYNOPSIS（無ければ ''）。"""
    gfull = full.replace(' set-iam-policy', ' get-iam-policy')
    for mm in ANY_BLOCK.finditer(page):
        if mm.group(1) == gfull:
            sy = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', mm.group(2), re.S | re.M)
            if sy:
                return sy.group(1)
    return ''


def _flag_to_positional(cmd, gfull, gsyn):
    """get-iam-policy の SYNOPSIS（ページの get-iam-policy のブロックから取る）が最初の位置引数 `NAME`（`(ZONE : --location=LOCATION)` の ZONE）を取り、
    例がそれを `--name=値` のフラグで渡しているときは、値を位置引数にする。get-iam-policy の SYNOPSIS が無ければ変えない。"""
    t = ' '.join((gsyn or '').split())
    t = t[len(gfull):].strip() if t.startswith(gfull) else ''
    m = re.match(r'\(?([A-Z][A-Z0-9_]*)(?= :|\)|$| )', t)
    if not m or m.group(1) in ('GCLOUD_WIDE_FLAG', 'POLICY_FILE') or not cmd.startswith(gfull):
        return cmd
    fl = '--' + m.group(1).lower().replace('_', '-')
    mf = re.search(r'(?<!\S)' + re.escape(fl) + r'=(\S+)', cmd)
    if not mf:
        return cmd
    rest = (cmd[len(gfull):mf.start()] + cmd[mf.end():])
    rest = re.sub(r'\s+', ' ', rest).strip()
    return gfull + ' ' + mf.group(1) + (' ' + rest if rest else '')


def _syn_positionals(cmd, full, syn):
    """get-iam-policy の例の位置引数を、SYNOPSIS が取る数（POLICY_FILE を除く）にそろえる。help の set-iam-policy の例に余分な語がある
    （`set-iam-policy autoscaling-policies set-iam-policy example-autoscaling-policy policy.json`）と、置き換えた例にもその語が残っていた。
    位置引数はポリシーファイルの直前にあるので、後ろから数える。フラグの値が空白区切りで判別できないときは変えない。"""
    if not cmd.startswith(full + ' '):
        return cmd
    t = ' '.join((syn or '').split())
    t = t[len(full):] if t.startswith(full) else ''
    need = [x for x in re.findall(r'(?:(?<=\s)|(?<=\())([A-Z][A-Z0-9_]*)(?=[\s)]|$)', _strip_optional(t))
            if x not in ('POLICY_FILE', 'GCLOUD_WIDE_FLAG') and not x.startswith('POLICY')]
    toks = cmd[len(full) + 1:].split(' ')
    pos = [k for k, x in enumerate(toks) if x and not x.startswith('-')]
    if any(x.startswith('--') and '=' not in x for x in toks) or not need or len(pos) <= len(need):
        return cmd
    drop = set(pos[:len(pos) - len(need)])
    return full + ' ' + ' '.join(x for k, x in enumerate(toks) if k not in drop)


def _readonly_get(cmd):
    """外した set-iam-policy の例から、ポリシーファイルの引数を除いた get-iam-policy のコマンドを作る（対象プロジェクトも明示する）。"""
    c = _POLICY_ARG.sub('', cmd.replace(' set-iam-policy ', ' get-iam-policy ', 1), count=1)
    # help が長い値を `/` の直後で折り返した箇所（`investigations/\` + 次行）は、結合時に入った空白を詰めて 1 つの値に戻す
    c = re.sub(r'/ (?=[A-Za-z0-9])', '/', c)
    if not _names_project(c):
        c = _add_flag(c, '--project=PROJECT_ID')
    return c


# 読み取り専用の動詞。これ以外（作成・変更・有効化・復元・削除・取り消し・認可の解決など）の例は、help の例が有効な形式の
# プロジェクト ID（`my-project`）や core/project のまま実行でき、権限があれば同名のリソースを作成・変更・削除してしまうため、
# 対象プロジェクトをプレースホルダーにする（#1265 r23 の Codex P0 が削除・無効化・取り消しを、r24 の P1 が作成・有効化・復元・更新を指摘）
# query 系は GET の参照（#1265 r25 の Bugbot）、predict / explain 系は推論の呼び出しでリソースを変えないため読み取り専用に含める
# #1269 r13: `list-version` / `list-deployment-config` / `fetch-available` / `answer-query` が変更系に入っていたため、`list-*` / `describe-*` /
# `fetch-*` と `answer-query` も読み取り専用にした
READONLY_VERB = re.compile(r'^(describe(?:-[a-z-]+)?|list(?:-[a-z-]+)?|fetch-[a-z-]+|answer-query|get-[a-z-]+|search[a-z-]*|batch-search|query[a-z-]*|lookup|print-[a-z-]+|read|tail|wait|show[a-z-]*|check[a-z-]*|validate[a-z-]*|test-iam-permissions|stream-logs|explain|(?:stream-)?(?:direct-)?(?:raw-)?predict)$')
# `--project=projects/123`（scc の例）は `projects/` を残して値だけ置き換える。`projects` 自体を ID とみなして `PROJECT_ID/123` にしない（#2372 〜 の再生成の後退）。
# 数値の ID は `--project=projects/<数値>` の形だけを置き換える（収録済み main は `--project=123` / `--project=789` / `projects/12345/...`（audit-manager・access-approval・
# scc muteconfigs・settings・bqexports）を help のまま残している）
_PROJ_VAL = re.compile(r'--project[= ](?:projects/(?=\d{2,30}\b)|(?:projects/)?(?=[a-z]))(?!PROJECT_ID\b)([a-z][a-z0-9-]{4,28}[a-z0-9]|\d{2,30}|p\d{1,3})\b(?!/)')
_PROJ_PATH = re.compile(r'\bprojects/(?!PROJECT_ID\b|\{)([a-z][a-z0-9-]{4,28}[a-z0-9]|p\d{1,3})/')
# 数値のプロジェクトの完全修飾名は、例が `--project=` を持たず、フラグの値（`--repository="projects/1234/locations/..."`）として渡すときだけ対象のプロジェクトとして置き換える
# （`--project=789` を持つ例の `--dataset=projects/234/datasets/abc` は別のプロジェクト、位置引数の完全修飾名（`approve projects/12345/approvalRequests/abc`）は help のまま。
# 収録済み main は builds triggers create だけ置き換えている）
_PROJ_PATH_NUM = re.compile(r'(?<==)(["\']?)projects/(\d{2,30})/')


# クラウドのプロジェクトを使わず、手元で完結するコマンドの動詞。`--project=PROJECT_ID` を足さない（#1267 r3 の Codex P1）。
# custom-jobs local-run は同梱 gcloud 593.0.0 の surface/ai/custom_jobs/local_run.py の Run() と command_lib/ai/custom_jobs/validation.py・
# command_lib/ai/docker/ が core/project も --project も参照しない（出力イメージ名は GenerateImageName(base_name=args.script) で project 無し）
LOCAL_ONLY_VERB = re.compile(r'^local-run$')

# gcloud 自体のローカル設定・ローカル操作・ドキュメントを扱い、クラウドのプロジェクトのリソースを変えない（読まない）コマンド。
# `--project=PROJECT_ID` を足さず、help の例は verbatim のまま残す（gcp-cli の 6 PR #2166 #2172 #2176 #2180 #2184 #2186 の fix コミットが正解例:
# config set / unset / get / list / configurations、components *、auth revoke / auth application-default revoke 等のローカルの資格情報操作、
# version、info、emulators *、code clean-up、cheat-sheet、topic *（他のコマンドの書式を説明するページ。例の `gcloud compute instances list` は
# 見出しの topic ではなく例自身の動詞で判断され、読み取り専用のため足さない）、gcloud 本体のグループ）。
# `auth activate-service-account` は help 自身が `--project` を取り（core/project に設定）、`auth application-default set-quota-project` は
# プロジェクトが引数なので対象外。`code dev` / `terraform vet` は fix コミットで確認されていないため含めない
_LOCAL_CMD = re.compile(
    r'^gcloud(?: (?:alpha|beta))?(?:$|(?= --)| (?:config|components|version|info|emulators|cheat-sheet|topic|help|feedback|survey|init|docker|interactive'
    r'|cloud-shell|code clean-up'
    r'|auth(?! activate-service-account\b| application-default set-quota-project\b))(?: |$))')


def _is_local_cmd(cmd):
    """見出しのコマンド（または例のコマンド）が、クラウドのプロジェクトを対象にしないローカルのコマンドか（`gcloud` / `gcloud alpha` の本体を含む）。"""
    return bool(cmd) and bool(_LOCAL_CMD.match(cmd))


def _eff_verb(full):
    """見出しのコマンドの動詞。ローカルのコマンドは '' にして、変更系・事前確認の規則（--project=PROJECT_ID の追記）を当てない。"""
    return '' if _is_local_cmd(full) else full.split()[-1]


# ローカルのファイルの中身を送信先のエンドポイントに送る動詞（#1268 r2 の Codex P0、ユーザー判断）。READONLY_VERB にも含まれるが、
# `gcloud [alpha|beta] ai endpoints` では変更系の例と同じく --project=PROJECT_ID にし、固定のエンドポイント ID もプレースホルダーにする
SEND_VERB = re.compile(r'^(explain|(?:stream-)?(?:direct-)?(?:raw-)?predict)$')
# ai-platform の predict / explain（AI Platform のモデルへ送る）も同じ扱い。`ai-platform local predict` は手元で実行するため含めない
SEND_CMD = re.compile(r'^gcloud (?:alpha |beta )?(?:ai endpoints |ai-platform (?=(?:predict|explain)(?: |$)))')


def _sending(verb, cmd):
    """例が、ローカルのデータをエンドポイントへ送るコマンドか（SEND_VERB と SEND_CMD の両方に当たる）。"""
    return bool(verb) and bool(SEND_VERB.match(verb)) and bool(SEND_CMD.match(cmd or ''))


def _mutating(verb, cmd=''):
    """ブロックの見出しのコマンド（`### gcloud ... <verb>`）が、クラウド上の状態を変え得るか（送信先を指定する例を含む）。"""
    if _is_local_cmd(cmd):
        return False
    if _sending(verb, cmd):
        return True
    return bool(verb) and not READONLY_VERB.match(verb) and not LOCAL_ONLY_VERB.match(verb)


# 他のプロジェクトが提供するリソース（ライセンス・イメージ・スナップショット・マシンイメージ）の URI と `--image-project` の値は、
# 対象プロジェクトではないため PROJECT_ID にしない（#1320 の Codex P1: `--license=.../projects/suse-sap-cloud/global/licenses/...`）。
# 同じ例の対象プロジェクト（`--project=` の値と、上の型以外の `projects/<x>/`）と同じ値なら、そのプロジェクトのリソースなので置き換える
_OTHER_PATH = re.compile(r'\bprojects/([a-z][a-z0-9-]{4,28}[a-z0-9])/global/(?:licenses|images|snapshots|machineImages)\b')
_IMAGE_PROJ = re.compile(r'--image-project[= ]["\']?([a-z][a-z0-9-]{4,28}[a-z0-9])\b')
_PROJ_CTX = ['']  # 処理中の例（1 行に結合したもの）。行ごとの置換でも例全体で他プロジェクトを判定するため、_adapt_examples() が設定する


# Google が公開イメージ・ライセンスを提供するプロジェクト。どのリソースの指定でも、利用者のプロジェクトに置き換えると指す先が無くなる
# （2026-12-24: images create の `projects/windows-cloud/global/licenses/...` と describe-from-family の `--project=debian-cloud`）
_PUBLIC_PROJECTS = frozenset((
    'almalinux-cloud', 'centos-cloud', 'cos-cloud', 'debian-cloud', 'fedora-cloud', 'fedora-coreos-cloud', 'opensuse-cloud', 'oracle-linux-cloud',
    'rhel-cloud', 'rhel-sap-cloud', 'rocky-linux-cloud', 'suse-cloud', 'suse-sap-cloud', 'ubuntu-os-cloud', 'ubuntu-os-pro-cloud',
    'windows-cloud', 'windows-sql-cloud', 'deeplearning-platform-release', 'ml-images', 'cloud-hpc-image-public', 'google-containers'))


def _other_projects(cmd):
    """例の中で、他のプロジェクトのリソースだけを指すプロジェクト ID の集合（_proj_sub() が置き換えない）。"""
    other = set(_OTHER_PATH.findall(cmd)) | set(_IMAGE_PROJ.findall(cmd))
    rest = _OTHER_PATH.sub('', cmd)
    return (other - (set(_PROJ_VAL.findall(rest)) | set(_PROJ_PATH.findall(rest)))) | {x for x in _PUBLIC_PROJECTS if re.search(r'(?<![\w-])' + re.escape(x) + r'(?![\w-])', cmd)}


def _proj_vals(cmd):
    """例の対象プロジェクトとして置き換える値（説明文の同じ値もそろえる）。他プロジェクトのリソースの値は含めない。"""
    _num = set() if ('--project' in cmd or _SCOPE_RX.search(cmd)) else {m.group(2) for m in _PROJ_PATH_NUM.finditer(cmd)}
    return (set(_PROJ_VAL.findall(cmd)) | set(_PROJ_PATH.findall(cmd)) | _num) - _other_projects(cmd)


def _proj_sub(t, ctx=None):
    keep = _other_projects(t) | _other_projects(ctx if ctx is not None else _PROJ_CTX[0])
    t = _PROJ_VAL.sub(lambda m: m.group(0) if m.group(1) in keep else m.group(0)[:m.start(1) - m.start(0)] + 'PROJECT_ID', t)
    t = _PROJ_PATH.sub(lambda m: m.group(0) if m.group(1) in keep else 'projects/PROJECT_ID/', t)
    _cx = (ctx if ctx is not None else _PROJ_CTX[0]) + t
    if '--project' not in _cx and not _SCOPE_RX.search(_cx):
        t = _PROJ_PATH_NUM.sub(lambda m: m.group(0) if m.group(2) in keep else m.group(1) + 'projects/PROJECT_ID/', t)
    return t


# 変更系の例がある（=`PROJECT_ID` を使う）コマンドグループ。__main__ で、渡されたページ全体から集める（#1271 r8 の Codex P1、ユーザー判断）
PREFLIGHT_GROUPS = set()


def _cmd_group(full):
    """`gcloud beta ai tensorboard-runs delete` → `gcloud ai tensorboard-runs`（トラックを除いたコマンドグループ）。"""
    return ' '.join(w for w in full.split()[:-1] if w not in ('alpha', 'beta'))


def _preflight(verb, full):
    """変更系の例があるグループの describe / get-iam-policy の例か（変更の前の確認に使う例。`PROJECT_ID` と同じ ID にそろえる）。"""
    return bool(full) and (verb in ('describe', 'get-iam-policy') or verb.startswith('describe-')) and _cmd_group(full) in PREFLIGHT_GROUPS


def collect_preflight_groups(paths):
    """ページの見出しと EXAMPLES から、変更系の例を持つコマンドグループを集めて PREFLIGHT_GROUPS に入れる。"""
    for path in paths:
        # Adapted 行のあるブロック（2 回目の実行）も数える
        for mm in re.finditer(r'^### (gcloud [^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```', open(path).read(), re.S | re.M):
            full = mm.group(1); verb = _eff_verb(full)
            if re.search(r'^EXAMPLES\n(?:.*\n)*?\s+\$ gcloud ', mm.group(2), re.M) and not READONLY_VERB.match(verb) and not LOCAL_ONLY_VERB.match(verb):
                PREFLIGHT_GROUPS.add(_cmd_group(full))


def _excl_scope(cmd, syn):
    """SYNOPSIS が `--project` と排他の選択肢（`[--folder=FOLDER | --organization=ORGANIZATION | --project=PROJECT]`）を持ち、例が `--project` 以外の
    選択肢を使っているか。そうなら `--project=PROJECT_ID` を足すと排他のフラグの併用になり gcloud が拒否する（#2194 のレビュー: datalineage config describe）。"""
    for m in re.finditer(r'[\[(]([^\[\]()]*--project[^\[\]()]*\|[^\[\]()]*)[\])]', ' '.join((syn or '').split())):
        names = {x.group(1) for x in (re.match(r'\s*(--[a-z0-9-]+)', a) for a in m.group(1).split('|')) if x}
        if '--project' in names and any(re.search(r'(?<!\S)' + re.escape(n) + r'(?:=|\s|$)', cmd) for n in names - {'--project'}):
            return True
    return False


def _preflight_rewrite(lines, i, j, full, verb, syn, helptext, kinds):
    """事前確認の例（_preflight）の対象プロジェクトを `PROJECT_ID` にし、既存リソースの ID・名前を変更系の例と同じプレースホルダーにする。
    例の直前の説明文のプロジェクトと ID もそろえる。書き換えた後の j を返す。"""
    cmd = _joined(lines, i, j)
    vals = _proj_vals(cmd)
    for q in range(i, j + 1):
        lines[q] = _proj_sub(lines[q])
    if not _names_project(_joined(lines, i, j)) and not _quote_blocks(lines, i, j) and not _no_project_scope(_joined(lines, i, j), _SCOPE_CTX['full'], syn):
        j = _insert_flag_lines(lines, i, j, '--project=PROJECT_ID')
    elif not _names_project(cmd) and _names_org(cmd):
        kinds.add('pforgname')
    reps = id_replacements(re.sub(r'/ (?=\d)', '/', _joined(lines, i, j)), full, verb, syn, helptext)
    if reps:
        lines[i:j + 1] = apply_id_replacements('\n'.join(lines[i:j + 1]), full, reps).split('\n')
    p0 = i
    while p0 > 0 and lines[p0 - 1].strip() == '':
        p0 -= 1
    while p0 > 0 and lines[p0 - 1].strip() != '' and not lines[p0 - 1].lstrip().startswith('$ '):
        p0 -= 1
    for q in range(p0, i):
        for v in vals:
            lines[q] = lines[q].replace(f"'{v}'", "'PROJECT_ID'")
            # 「project named my-proj」「project called ...」も揃える（#1466 r2: apigee organizations provision）
            # 「project ID my-project」「in my-project project」も揃える（2026-12 の gcp-networking 再生成のレビュー）
            lines[q] = re.sub(r'\b(project (?:named |called |ID )?)' + re.escape(v) + r'\b', r'\1PROJECT_ID', lines[q])
            lines[q] = re.sub(r'\b(in )' + re.escape(v) + r'( project)\b', r'\1PROJECT_ID\2', lines[q])
            # 「project」と値の間で折り返した説明文（"... and project" / "my-project:"、#1271 r9）
            if q + 1 < i and re.search(r'\bproject(?: ID)?$', lines[q].rstrip()):
                lines[q + 1] = re.sub(r'^(\s*)' + re.escape(v) + r'\b', r'\1PROJECT_ID', lines[q + 1])
        # 説明文に書かれた同じ完全修飾名（`'projects/my-project/locations/my-location/...'`）も、例と同じ名前にする（#1272 r1）
        if any(f'projects/{v}/' in lines[q] for v in vals):
            lines[q] = apply_id_replacements(_proj_sub(lines[q]), full, [r for r in reps if r[0] == 'fq'])
        for r in reps:
            if '@' in r[-1]:
                continue
            lines[q] = re.sub(r"(\b[A-Za-z][A-Za-z-]* )(['\"])" + re.escape(str(r[-2])) + r"\2", r"\g<1>\g<2>" + r[-1] + r"\g<2>", lines[q])
            lines[q] = re.sub(r'(\b[A-Za-z][A-Za-z-]* )' + re.escape(str(r[-2])) + r'\b', r'\g<1>' + r[-1], lines[q])
            # 値の直前で折り返した説明（"... in private cloud\n    my-private-cloud ..."）。変更系の例と同じ規則（_linestart_ok）（#1466 r2）
            if _linestart_ok(lines, q, p0, r):
                lines[q] = re.sub(r"^(\s+)(['\"])" + re.escape(str(r[-2])) + r"\2", r"\g<1>\g<2>" + r[-1] + r"\g<2>", lines[q])
                lines[q] = re.sub(r'^(\s+)' + re.escape(str(r[-2])) + r'\b', r'\g<1>' + r[-1], lines[q])
    if _joined(lines, i, j) != cmd:
        kinds.add('preflight:' + verb)
        if re.search(r'--project=PROJECT_ID\b|projects/PROJECT_ID/', _joined(lines, i, j)):
            kinds.add('pfproj')
        for r in reps:
            if r[0] != 'desc' and '@' not in r[-1]:
                kinds.add('pfid:' + r[-1])
    return j


def _mutate_rewrite(c, verb, kinds, syn=''):
    """状態を変え得るコマンドの例（1 行に結合済み）の対象プロジェクトを `PROJECT_ID` にする（IAM の例と読み取り専用の例はそのまま返す）。
    置き換えた元のプロジェクト ID を返し、例の説明文（「project 'my-project'」）も呼び出し元で揃える。"""
    if not (c.startswith('gcloud') and _mutating(verb, c)) or IAM_SUB.search(c):
        return c, set()
    vals = _proj_vals(c)
    n = _proj_sub(c)
    if not _names_project(n) and not _no_project_scope(n, _SCOPE_CTX['full'], syn):
        n = _add_flag(n, '--project=PROJECT_ID')
    elif not _names_project(n) and _names_org(n):
        kinds.add('orgname')
    if n != c:
        kinds.add('mutate:' + verb)
        # 完全なリソース名（`projects/PROJECT_ID/...`）だけでプロジェクトを指す例（`models copy` の --source-model / --region）と、
        # `--project=PROJECT_ID` を使う例を分ける（#1269 r7 の Codex P2: Notes の「the examples here use --project=PROJECT_ID」の書き分け）
        kinds.add(('flagproj:' if re.search(r'(?<!\S)--project[= ]', n) else 'pathproj:') + verb)
    return n, vals


def _joined(lines, i, j):
    """EXAMPLES の lines[i..j]（`$ gcloud ...` から行末 `\\` の続く行まで）を、help の値の途中の折り返しも詰めて 1 行のコマンドにする。"""
    r = parse_examples('\n'.join(lines[i:j + 1]))
    return r[0][0] if r else ''


def _open_quote(lines, i, j):
    """lines[i..j] の終わりで引用符が閉じていないか。help が JSON 等の引用値を `\\` 無しで改行した例は、行末の `\\` だけでは
    例の終わりを決められないため、`--project=PROJECT_ID` を追記すると引用値の中に入る（vector-search data-objects batch-create）。"""
    q = None
    for ch in '\n'.join(lines[i:j + 1]):
        if q:
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
    return q is not None


def _dangling_quote(lines, i, j):
    """help の誤記で、例の最後の行の値の引用符が閉じないまま例が終わっているか（api-gateway の `--role='roles/editor`）。
    前の行までは引用符が閉じていて、最後の行が `\\` で終わらず、次の行が空行（または末尾）のときだけ True。引用値を `\\` 無しで改行した
    例（JSON 等）は、呼び出し元が引用符の閉じる行まで j を延ばすため、ここに来るのは閉じる行の無い例だけ。"""
    return (j > i and _open_quote(lines, i, j) and not _open_quote(lines, i, j - 1)
            and not lines[j].rstrip().endswith('\\') and (j + 1 >= len(lines) or not lines[j + 1].strip()))


def _quote_blocks(lines, i, j):
    """フラグを足せないか: 引用符が閉じていない例のうち、最後の行だけで引用符が開いたまま終わる例（_dangling_quote）は、
    その行の前にフラグの行を入れられるので足せる（#1451 r1 の Codex P1: 閉じない `--role` の例に `--project` / `--location` が無かった）。"""
    return _open_quote(lines, i, j) and not _dangling_quote(lines, i, j)


def _flag_indent(lines, i, j):
    """追記する `--project=PROJECT_ID` 行の字下げ。続き行のうちフラグで始まる最後の行に揃える
    （値の途中で折り返した続き行は字下げが浅く、そこに揃えると折り返しの続きに見える。#1266 の bindings create）。"""
    for q in range(j, i, -1):
        if lines[q].lstrip().startswith('-'):
            return len(lines[q]) - len(lines[q].lstrip())
    # フラグで始まる続き行が無いとき（位置引数の続き行と、引用値の折り返しだけの例）は、最初の続き行に揃える
    return (len(lines[i + 1]) - len(lines[i + 1].lstrip())) if j > i else (len(lines[i]) - len(lines[i].lstrip()) + 4)


# SYNOPSIS の必須部分だけでは gcloud 593.0.0 が受け付けないコマンド（例に足しても実行できない）。Notes の Incomplete example のまま残す。
# skills create / update は SKILL だけだと短い ID から location を決められず "Failed to find attribute [location]" になる（WARN に記載）
SYNOPSIS_SKIP = set()
# SYNOPSIS では任意だが、gcloud 593.0.0 が短い ID からは決められないため例に足す引数（#1267 の Codex P1）。
# skills create / update は SKILL だけだと "Error parsing [skill]. ... Failed to find attribute [location]" になる
SYNOPSIS_ADD = {
    'gcloud agent-registry skills create': '--location=LOCATION',
    'gcloud agent-registry skills update': '--location=LOCATION',
}


def ga_commands(path):
    """ページの GA コマンドの集合（`### gcloud <cmd>` の <cmd>）。gen_machine.py が 1 グループを `<name>-1.md` / `<name>-2.md` ... に分割した
    ページでは、同じグループの全ページの GA を合わせる（#1268 r3 の Codex P1: GA 版が -1 にある beta / alpha のコマンドを、-2 では
    「GA が無い」と判定して EXAMPLES を足していた）。add_preview_examples.py と add_options_table.py が使う。"""
    import glob as _g
    import os as _os
    d, b = _os.path.split(path)
    m = re.match(r'^(.*)-\d+\.md$', b)
    pages = sorted(_g.glob(_os.path.join(d, _g.escape(m.group(1)) + '-[0-9]*.md'))) if m else [path]
    out = set()
    for f in pages:
        if m and not re.fullmatch(re.escape(m.group(1)) + r'-\d+\.md', _os.path.basename(f)):
            continue
        out |= {h for h in re.findall(r'^### gcloud (.+)$', open(f).read(), re.M) if not h.startswith(('alpha ', 'beta '))}
    return out


def _strip_optional(t):
    """角括弧の任意部分を外す。空白・括弧・`|` の直後に始まる `[` だけを任意部分とし、対応する `]` まで（入れ子を含めて）外す。
    `--enabled-tool=[accountConnector=...]` や `[--sort-by=[FIELD,...]]` の内側のような値の書式の角括弧は任意部分ではない。"""
    out, k = [], 0
    while k < len(t):
        if t[k] == '[' and (k == 0 or t[k - 1] in ' (|'):
            depth = 0
            while k < len(t):
                depth += {'[': 1, ']': -1}.get(t[k], 0)
                k += 1
                if depth == 0:
                    break
            continue
        out.append(t[k])
        k += 1
    return ' '.join(''.join(out).split())


def _optional_groups(t):
    """SYNOPSIS の最上位の任意部分（`[...]`）の中身を、出現順に返す。"""
    out, k = [], 0
    while k < len(t):
        if t[k] == '[' and (k == 0 or t[k - 1] in ' (|'):
            depth, st = 0, k
            while k < len(t):
                depth += {'[': 1, ']': -1}.get(t[k], 0)
                k += 1
                if depth == 0:
                    break
            out.append(t[st + 1:k - 1].strip())
            continue
        k += 1
    return out


# 更新フラグに選ばない任意フラグ（操作の挙動を変えるだけで、リソースのフィールドを変えない）
# `--project` / `--folder` / `--organization` / `--billing-account` / `--location` / `--region` / `--zone` はリソースの属性・対象の指定で、更新するフィールドではない
# （trace sinks update の `--project=PROJECT` を「更新するフィールド」として足していた型の修正）
_NOT_UPDATE_FIELD = {'--request-id', '--async', '--etag', '--validate-only', '--allow-missing', '--update-mask',
                     '--project', '--folder', '--organization', '--billing-account', '--location', '--region', '--zone'}
# SYNOPSIS の選択肢から選んだ値のうち、コマンドラインに置くとシェル履歴・プロセス一覧に残る秘密値。flags file から読む形にする
APIKEY_FLAGS_FILE = '--flags-file=api-key-flags.yaml'


def _is_choice_flag(helptext, flag, ph):
    """help の本文で、そのフラグの値が列挙値（`PH must be one of: ...`）か。列挙値のフラグにプレースホルダーを渡すと gcloud が拒否する
    （#1266 r2 のパース検査: setting-bindings update の --product、release-channel-settings update の --release-channel）。"""
    m = re.search(r'^ +' + re.escape(f'{flag}={ph}') + r'\n(.*?)(?=^ +--|^[A-Z][A-Z /-]+\n|\Z)', helptext or '', re.S | re.M)
    return bool(m and re.search(re.escape(ph) + r' must be one of', ' '.join(m.group(1).split())))


def _is_fallback_flag(helptext, flag):
    """リソース引数の属性の代わりに渡すフラグ（help: "provides fallback value for resource ... attribute"）か。更新するフィールドではない
    （#1453 r1: apihub apis update の `--api` / `--location` を更新フラグとして選びかけた）。"""
    d = _flag_desc(helptext, flag) or ''
    return bool(re.search(r'provides fallback value for\s+resource', d))


def _update_pick(t, helptext):
    """`update` の例に足す更新フラグ（SYNOPSIS の任意のグループで、単一の値を取る最初のフラグ）。(フラグ, 列挙値の最初の値を使ったか)。無ければ ('', False)。
    プレースホルダーで渡せる更新フラグを先に選び、無いときだけ列挙値のフラグを、help が挙げる最初の値で使う（#1275 r1 の Codex P2:
    release-channel-settings update の --release-channel を「単一値の更新フラグが無い」と誤って注記していた。列挙値のフラグを
    プレースホルダーで渡すと gcloud が拒否するため、#1266 r2 から列挙値のフラグは選ばずにいた）。リソースの属性の代わりのフラグは選ばない。"""
    cands = [mm for mm in (re.fullmatch(r'(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)', g) for g in _optional_groups(t))
             if mm and mm.group(1) not in _NOT_UPDATE_FIELD and not _is_fallback_flag(helptext, mm.group(1))]
    plain = [mm for mm in cands if not _is_choice_flag(helptext, mm.group(1), mm.group(2))]
    if plain:
        return plain[0].group(0), False
    for mm in cands:
        c1 = _choice_first(helptext, mm.group(1), mm.group(2))
        if c1:
            return f'{mm.group(1)}={c1}', True
    return '', False


_CHOICE_DESTRUCTIVE = re.compile(r'^(?:delete|remove|purge|destroy|disable|clear|drop|revoke)\b')


def _choice_pick(helptext, flag, ph):
    """列挙値のフラグに渡す値。help が一覧で挙げる値のうち、消す・止める値（delete 等）でない最初の値。一覧の形でなければ _choice_first。"""
    m = re.search(r'^ +' + re.escape(f'{flag}={ph}') + r'\n(.*?)(?=^ +--|^[A-Z][A-Z /-]+\n|\Z)', helptext or '', re.S | re.M)
    if m:
        ml = re.search(re.escape(ph) + r' must be one of:?[ \t]*\n(?:[ \t]*\n)?( +)\S', m.group(1))
        if ml:
            vals = [v.strip('`\'".,') for v in re.findall(r'^' + ml.group(1) + r'(\S+)', m.group(1)[ml.start(1):], re.M)]
            vals = [v for v in vals if v]
            if vals:
                return next((v for v in vals if not _CHOICE_DESTRUCTIVE.match(v)), vals[0])
    return _choice_first(helptext, flag, ph)


def synopsis_complete(full, syn, helptext=''):
    """コマンド名だけの例に足す引数を SYNOPSIS から機械的に決める（GA は _adapt_examples、alpha / beta は add_preview_examples.py が使う）。
    返り値は dict（args: 足す引数、choice: `|` の選択肢から選んだもの (選んだ引数, 選択肢の数) のリスト、update: `update` の例に足した
    更新フラグ（見つからなければ ''、update 以外は None）、apikey: `--api-key` を flags file にしたか）。決まらなければ None。
    `|` の選択は SYNOPSIS で最初に挙がる選択肢を選ぶ（#1266 r2 の Codex P1: Notes の Incomplete example だけでは実行できない）。"""
    t = ' '.join(syn.split())
    t = t[len(full):] if t.startswith(full) else t
    req = _strip_optional(t)
    choice = []
    while True:  # `|` を最上位に含む最も内側の ( ... ) を、最初の選択肢に置き換える
        m = re.search(r'\(([^()]*\|[^()]*)\)', req)
        if not m:
            break
        alts = [a.strip() for a in m.group(1).split('|')]
        choice.append((alts[0], len(alts)))
        req = req[:m.start()] + alts[0] + req[m.end():]
    if not req or '|' in req or '[' in req:
        return None
    # 別名つきのフラグ（SYNOPSIS の `--zone=ZONE, -z ZONE`）は主形だけにする（dns record-sets changes list。別名まで例に写すと
    # `--zone=ZONE, -z ZONE` という実行できない例になる）
    # 主リソースの属性の組（`(ACCESS_POLICY : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)`）に `--folder` と `--organization` が並ぶのは、
    # プロジェクトを含む親の択一（missing_resource_attrs と同じ）。どれか 1 つに決められないので、例には入れない（両方を入れると排他の併用で gcloud が拒否する）
    def _drop_parents(mm):
        g = mm.group(0)
        return re.sub(r' --(?:folder=FOLDER|organization=ORGANIZATION)(?=\s|\))', '', g) if ' --folder=' in g and ' --organization=' in g else g
    req = re.sub(r'\([A-Z][A-Z0-9_]* :[^()]*\)', _drop_parents, req)
    req = re.sub(r'(--[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*),\s+-[a-zA-Z]\s+[A-Z][A-Z0-9_]*', r'\1', req)
    req = re.sub(r'(?<!\S)(--[a-z][a-z0-9-]*),\s+-[a-zA-Z](?=\s|$)', r'\1', req)
    args = ' '.join(req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split())
    # 値の検証がある引数は、解析を通る形にする（_shape_value。help の説明が無いときは metavar のまま）
    args = re.sub(r'(?<!\S)(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)(?=\s|$)',
                  lambda mm: f'{mm.group(1)}={_shape_value(helptext, mm.group(1), mm.group(2)) or mm.group(2)}'
                  if not _is_choice_flag(helptext, mm.group(1), mm.group(2)) else mm.group(0), args)
    # 必須の列挙値のフラグ（`PH must be one of: ...`）は、プレースホルダーのままだと gcloud が拒否する（#1453 r1 の同型の確認: apihub plugins instances
    # manage-source-data の `--action=ACTION` が "Invalid choice: 'action'"）。help が挙げる値を使い、消す・止める値（delete 等）は他の値があれば選ばない
    enum = []
    def _enum(mm):
        v = _choice_pick(helptext, mm.group(1), mm.group(2)) if _is_choice_flag(helptext, mm.group(1), mm.group(2)) else None
        if not v:
            return mm.group(0)
        enum.append(f'{mm.group(1)}={v}')
        return f'{mm.group(1)}={v}'
    args = re.sub(r'(?<!\S)(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)(?=\s|$)', _enum, args)
    apikey = False
    if re.search(r'(?:^| )--api-key=API_KEY(?= |$)', args):
        args = re.sub(r'(?:^| )--api-key=API_KEY(?= |$)', ' ' + APIKEY_FLAGS_FILE, args).strip()
        apikey = True
    if re.search(r'--[a-z-]*(?:secret|password|token|api-key)[a-z-]*=', args):
        return None  # 選んだ選択肢が秘密値を要する（flags file の形を決めていない）ものは足さない
    added = SYNOPSIS_ADD.get(full, '')
    if added:
        args += ' ' + added
    update = None
    updatechoice = False
    if full.split()[-1] == 'update':
        update, updatechoice = _update_pick(t, helptext)
        if update:
            args += ' ' + update
    return {'args': args, 'choice': choice, 'update': update, 'apikey': apikey, 'added': added, 'updatechoice': updatechoice} | ({'enum': enum} if enum else {})


def _scope_paragraph(lines, i, full, info):
    """lines[i] の例の直前の説明の段落を scope_description で書き換える（段落は 1 行にまとめる）。
    (書き換えた後の説明文（変えなければ ''）, 例の行番号のずれ) を返す。"""
    p0 = i
    while p0 > 0 and lines[p0 - 1].strip() == '':
        p0 -= 1
    q = p0
    while q > 0 and lines[q - 1].strip() != '' and not lines[q - 1].lstrip().startswith('$ '):
        q -= 1
    if q == p0:
        return '', 0
    text = ' '.join(ln.strip() for ln in lines[q:p0])
    new, changed, warn = scope_description(full, text, info)
    if warn:
        print('WARNING: ' + warn, file=sys.stderr)
    if not changed:
        return '', 0
    ind = len(lines[q]) - len(lines[q].lstrip())
    lines[q:p0] = [' ' * ind + new]
    return [text, new], (p0 - q) - 1


def _syn_item(x):
    """kinds の `synopsis:` 項目（タブ区切り）を (コマンド, 足した引数, --project を足したか, 付帯情報 dict) にする。"""
    c, a, pj, extra = (x.split('\t') + ['{}'])[:4]
    return c, a, pj, json.loads(extra or '{}')


def synopsis_part(c, a, pj, extra):
    """Adapted 行に書く 1 例分の説明。"""
    t = f'the `{c}` example adds the arguments that the SYNOPSIS requires' + (' and a field to change' if extra.get('update') else '') + f' (`{a}`)'
    if extra.get('choice'):
        t += ', using the first alternative of each required choice (`' + '`, `'.join(ch for ch, _ in extra['choice']) + '`)'
    if extra.get('enum'):
        t += ', with values that the flag descriptions list for the flags that take one of a list of values (`' + '`, `'.join(extra['enum']) + '`)'
    if extra.get('apikey'):
        t += ' with the API key read from a flags file'
    if pj:
        t += ' and the target project (`--project=PROJECT_ID`)'
    if extra.get('desc'):
        t += ', and its description is changed to match those arguments'
    return t


def synopsis_notes(items):
    """コマンド名だけの例に引数を足したページの Notes 行（Corrected / Incomplete）。items は _syn_item の並び。"""
    out = []
    anyp = any(pj for _, _, pj, _ in items)
    out.append('- Corrected from the official docs (examples that give only the command): '
               + ('the example of ' if len(items) == 1 else 'the examples of ')
               + '; '.join(f'`{c}` (added: `{a}`)' for c, a, _, _ in items)
               + (' in `gcloud help` gives' if len(items) == 1 else ' in `gcloud help` give')
               + ' only the command, without the arguments that the SYNOPSIS requires; the '
               + ('example here adds them' if len(items) == 1 else 'examples here add them') + ' as the SYNOPSIS placeholders'
               + (', plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property' if anyp else '')
               + '. Replace them with your values.\n')
    for c, a, _, e in items:
        for ch, n in e.get('choice') or []:
            out.append(f'- Adapted from the official docs (required choice): the SYNOPSIS of `{c}` requires one of {n} alternatives; the example uses the '
                       f'first one listed (`{ch}`). The other alternatives and their flags are in the SYNOPSIS and the flags on this page.\n')
        if e.get('enum'):
            out.append(f'- Adapted from the official docs (values from a list): the `{c}` example passes ' + ', '.join(f'`{x}`' for x in e['enum'])
                       + ': gcloud rejects a placeholder for a flag that takes one of a list of values, so the example uses a value that the flag '
                       'description lists (not one that deletes or disables, where the list has another value). Choose the values for your task from '
                       'the flag descriptions on this page.\n')
        if e.get('apikey'):
            out.append(f'- Adapted from the official docs: the `{c}` example passes the API key with `{APIKEY_FLAGS_FILE}` (see `gcloud topic flags-file`), a YAML '
                       'file that contains the line `--api-key: API_KEY`, instead of `--api-key=API_KEY` on the command line, where a real key stays in the shell '
                       'history and is visible in the process list. The file holds the key in plain text: keep it where only you can read it, do not commit it '
                       'to a repository, and delete it after use.\n')
        if e.get('added'):
            out.append(f'- Adapted from the official docs: the `{c}` example also passes `{e["added"]}`. The SYNOPSIS lists it as optional, but with a short '
                       'resource ID gcloud 593.0.0 fails without it ("Failed to find attribute [location]"); alternatively pass the fully qualified resource name.\n')
        if e.get('update'):
            out.append(f'- Corrected from the official docs (update example): the `{c}` example names no field to change; the example here adds `{e["update"]}`, '
                       'the first update flag in the SYNOPSIS that takes a single value'
                       + (' (with the first of the values that its description lists, because gcloud rejects a placeholder for a flag that takes one of '
                          'a list of values)' if e.get('updatechoice') else '')
                       + ', and its description says which field it changes. Use the update flags on this page for other fields.\n')
        elif e.get('update') == '':
            out.append(f'- Incomplete example: the `{c}` example names no field to change, and its SYNOPSIS has no update flag that takes a single value to '
                       'use as a placeholder; add the update flags for the fields to change (see the flags on this page).\n')
        if e.get('desc'):
            out.append(f'- Corrected from the official docs (example description): the description of the `{c}` example in `gcloud help` ("{e["desc"][0]}") '
                       f'does not match the arguments that the example now passes; this page writes "{e["desc"][1]}" (Adapted).\n')
    return out


_CLEAR_LABELS = re.compile(r'^(\s+\$ {full})( --clear-labels(?= |$))', re.M)


# labels の例に足す親リソースのフラグ（#1336 r1 の Codex P1: SYNOPSIS では省略可能だが、短い ID の位置引数は親をこのフラグから取る。
# POSITIONAL ARGUMENTS が「provide the argument --X on the command line」と書く子リソースの update だけ）
CLEAR_LABELS_PARENT = {
    'gcloud netapp backup-vaults backups update': '--backup-vault=BACKUP_VAULT',
    'gcloud netapp volumes quota-rules update': '--volume=VOLUME',
    'gcloud netapp volumes replications update': '--volume=VOLUME',
    'gcloud netapp volumes snapshots update': '--volume=VOLUME',
}


def _clear_labels_fix(body, full):
    """GA の help の labels のフラグ説明にある `$ <full> --clear-labels ...` の例に、SYNOPSIS の必須部分と --project=PROJECT_ID を足す
    （#1268 r1 の Codex P1: 対象リソースが無く、そのままでは gcloud が拒否する）。(新しい本文, 足した引数) か None を返す。
    gcloud 共通の labels の help（"For example, to remove all labels:"）は main 収録の gcp-* にも 96 ページあるが、適用は再生成するスキルに限る。"""
    if full.startswith(('gcloud alpha ', 'gcloud beta ')):
        return None
    rx = re.compile(_CLEAR_LABELS.pattern.replace('{full}', re.escape(full)), re.M)
    if not rx.search(body):
        return None
    syn = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
    # `--clear-labels` が必須の選択グループ（`(--a | --update-labels=[...] --clear-labels | --remove-labels=[...])`）の一員なら、例の
    # `--clear-labels` がそのグループを満たすので、グループごと外してから補完する（gcp-data-pipelines の composer environments update は
    # グループの最初の選択肢 `--airflow-database-retention-days` を足して gcloud に拒否され、dataproc jobs update は補完できなかった）
    info = synopsis_complete(full, _drop_required_group(syn.group(1) if syn else '', '--clear-labels'), body)
    if not info:
        return None
    args = info['args']
    if info.get('update'):
        args = ' '.join(args.replace(info['update'], '').split())
    if not args:
        return None
    # SYNOPSIS の必須グループを満たすために、ラベル以外を変えるフラグ（`--update-*` / `--clear-*` / `--remove-*` / `--replace-*` 等）を足すことになる例は、
    # ラベルだけを変える例として成り立たない（#1351 の Codex P0: metastore federations update の `--clear-labels` の例に
    # `--update-backends=RANK=BACKEND --clear-backends` を足し、既存のバックエンドを全部消す例にしていた）。補わずに例を外す（narrow モードは補わないだけ）
    _chg = [x for x in re.findall(r'(?<!\S)(--[a-z][a-z0-9-]*)', args) if LABEL_UNSAFE_ADD.match(x)]
    if _chg:
        if NARROW:
            return None
        nb, nd = _drop_label_examples(body, full)
        return ('drop', nb, _chg, nd, _req_group_of(syn.group(1) if syn else '', _chg[0])) if nd else None
    if full in CLEAR_LABELS_PARENT and CLEAR_LABELS_PARENT[full] not in args:
        args += ' ' + CLEAR_LABELS_PARENT[full]
    if NARROW:
        # narrow モード: SYNOPSIS の metavar のまま足す（位置引数の `_ID` 化と --project は既定モードだけの規則）
        nb, nd = rx.subn(lambda mm: mm.group(1) + ' ' + args + mm.group(2), body)
        return nb, args, nd, _clear_labels_left(nb, full)
    # 同じページの変更系の例は、既存リソースの位置引数を `<NAME>_ID` にする（#1268 r6）。labels の例の位置引数も同じ名前にする
    pos = _send_placeholder(syn.group(1) if syn else '')
    first = args.split()[0]
    if pos and not first.startswith('-') and _id_name(pos).startswith(first):
        args = _id_name(pos) + args[len(first):]
    if '--project' not in args and not _no_project_scope(args, full, syn.group(1) if syn else ''):
        args += ' --project=PROJECT_ID'
    nb, nd = rx.subn(lambda mm: mm.group(1) + ' ' + args + mm.group(2), body)
    return nb, args, nd, _clear_labels_left(nb, full)


# --clear-labels の例の補完に足してはいけないフラグ（ラベル以外のフィールドを変える・既存の値を消す）
LABEL_UNSAFE_ADD = re.compile(r'^--(?:update|clear|remove|replace|delete|set|add)-(?!labels$)[a-z0-9-]+$')


def _req_group_of(syn, flag):
    """SYNOPSIS で flag を含む最も内側の必須の括弧 `( ... )` の中身（Notes の説明用）。見つからなければ flag を返す。"""
    t = ' '.join((syn or '').split())
    for mm in re.finditer(r'\(([^()]*)\)', t):
        if re.search(r'(?<![\w-])' + re.escape(flag) + r'(?![\w-])', mm.group(1)):
            return mm.group(0)
    return flag


def _drop_label_examples(body, full):
    """labels のフラグ説明にある `$ <full> --clear-labels ...` の例と、その直前の説明の段落（"For example, to remove all labels:" /
    "To remove all existing labels and create two new labels, foo and baz:" のように `:` で終わる段落）を外す。(新しい本文, 外した例の数) を返す。"""
    lines, i, n = body.split('\n'), 0, 0
    while i < len(lines):
        if lines[i].strip().startswith('$ ' + full + ' --clear-labels'):
            j = i
            while lines[j].rstrip().endswith('\\') and j + 1 < len(lines):
                j += 1
            e = i  # 例の直前の空行の始まり
            while e > 0 and not lines[e - 1].strip():
                e -= 1
            a = e
            if e > 0 and lines[e - 1].rstrip().endswith(':'):
                a = e - 1
                while a > 0 and lines[a - 1].strip():
                    a -= 1
                if not re.match(r'\s*(?:For example|To )', lines[a]):
                    a = e  # フラグ自体の説明の段落なら残す
            b = a
            while b > 0 and not lines[b - 1].strip():
                b -= 1
            del lines[b:j + 1]
            n += 1
            i = b
            continue
        i += 1
    return '\n'.join(lines), n


def _drop_required_group(syn, flag):
    """SYNOPSIS から、flag を含む最も内側の必須の括弧 `( ... )` を外す。flag が任意部分（`[ ... ]`）の中にあるとき・括弧の外にあるときは
    そのまま返す。角括弧のうち値の書式（`=[KEY=VALUE,...]`）は任意部分ではない（_strip_optional と同じ判定）。"""
    t = ' '.join((syn or '').split())
    m = re.search(r'(?<![\w-])' + re.escape(flag) + r'(?![\w-])', t)
    if not m:
        return syn
    stack = []
    for k in range(m.start()):
        ch = t[k]
        if ch == '(':
            stack.append(('(', k))
        elif ch == '[':
            stack.append(('[' if (k == 0 or t[k - 1] in ' (|') else 'v', k))
        elif ch in ')]' and stack:
            stack.pop()
    if any(x[0] == '[' for x in stack):
        return syn
    opens = [k for x, k in stack if x == '(']
    if not opens:
        return syn
    i, depth = opens[-1], 0
    for j in range(i, len(t)):
        depth += {'(': 1, ')': -1}.get(t[j], 0)
        if depth == 0:
            return ' '.join((t[:i] + ' ' + t[j + 1:]).split())
    return syn


def _clear_labels_left(body, full):
    """`$ <full>` の直後がフラグのままの `--clear-labels` の例（help が `$ <full> \\` で折り返した例など、_CLEAR_LABELS が当たらないもの）の数。
    Adapted / Notes の説明を、実際に補った例だけに限るために数える（#1335 の Codex P2: 補ったのは最初の例だけなのに「examples」と書いていた）"""
    n, lines, i = 0, body.split('\n'), 0
    while i < len(lines):
        if lines[i].strip().startswith('$ gcloud'):
            j, cmd = i, lines[i].strip()
            while cmd.endswith('\\') and j + 1 < len(lines):
                j += 1
                cmd = cmd[:-1].rstrip() + ' ' + lines[j].strip()
            rest = cmd[len('$ ' + full):].split()
            if cmd.startswith('$ ' + full + ' ') and '--clear-labels' in rest and rest[0].startswith('--'):
                n += 1
            i = j + 1
        else:
            i += 1
    return n


def synopsis_required(full, syn):
    """後方互換: 足す引数の文字列だけを返す。"""
    r = synopsis_complete(full, syn)
    return r['args'] if r else None


# 引数を足したあとも説明文が全件操作の表現（「all connectors」等）のまま残る例の、引数が指す範囲に合わせた説明文
# （#1266 r2 の Codex P1。取り消し・復元は対象を取り違えると影響が大きい）。キーは見出しのコマンド、値は (原文の説明, 新しい説明)。
# 新しい説明は help 自身（SYNOPSIS の引数と、そのフラグ説明）だけから書く: revoke-authorization の --user-id は
# "The identity of the user to revoke authorization for."、query の --workload-id は "The workload identifier to filter by."
DESC_SCOPE = {
    'gcloud alpha agent-identity connectors query': ('To query all connectors, run:',
        'To query connectors filtered by workload WORKLOAD_ID in location LOCATION, run:'),
    'gcloud alpha agent-identity connectors query-workloads': ('To query all connectors, run:',
        'To query connector CONNECTOR in location LOCATION, run:'),
    'gcloud alpha agent-identity connectors revoke-authorization': ('To revoke all connectors, run:',
        'To revoke the authorization of user USER_ID for connector CONNECTOR in location LOCATION, run:'),
    'gcloud alpha agent-identity connectors undelete': ('To undelete all connectors, run:',
        'To undelete connector CONNECTOR in location LOCATION, run:'),
}
# 「all」を含んでも範囲が正しい動詞（一覧・検索。足すのは --location 等の親の指定だけ）
_ALL_OK_VERBS = {'list', 'search', 'fetch-available'}


def scope_description(full, desc, info):
    """例の直前の説明文を、足した引数の範囲に合わせて書き換える。(新しい説明, 変えたか, 未対応の警告) を返す。"""
    new, warn = desc, None
    if full in DESC_SCOPE and DESC_SCOPE[full][0] in new:
        new = new.replace(*DESC_SCOPE[full])
    elif re.search(r'\ball\b', desc) and full.split()[-1] not in _ALL_OK_VERBS:
        warn = f'description still says "all" after adding arguments: {full}: {desc.strip()}'
    if info.get('update'):
        field = info['update'].split('=')[0][2:].replace('-', ' ')
        m = re.search(r'To update (the |a |an )?', new)
        if m:
            new = new[:m.start()] + f'To update the {field} of ' + (m.group(1) or 'the ') + new[m.end():]
        else:
            warn = f'update description not rewritten: {full}: {desc.strip()}'
    return new, new != desc, warn


# 新しいリソースを作る動詞。位置引数は作る側の名前なので置き換えない
# `import-data-objects` のように後ろに語が続く動詞は、既存のリソースへの操作なので含めない（#1271 r8）
_CREATES = re.compile(r'^(create|batch-create|upload|import|submit|register|copy)$')
# help の例が別の綴りで書くプレースホルダーに合わせる（hp-tuning-jobs の SYNOPSIS は HPTUNING_JOB、help の stream-logs の例は HP_TUNING_JOB）
# `locations/my-location` の固定名は、SYNOPSIS の metavar（`--location=LOCATION`）と同じ名前にする（#1272 r1）
_PH_ALIAS = {'HPTUNING_JOB_ID': 'HP_TUNING_JOB_ID', 'NOTIFICATION_CHANNEL_ID': 'CHANNEL_ID', 'LOCATION_ID': 'LOCATION'}


def _id_name(name):
    n = name if name.endswith('_ID') else name + '_ID'
    return _PH_ALIAS.get(n, n)


def _flag_id_placeholder(helptext, flag):
    """help の FLAGS で、既存リソースの ID を取るフラグか（説明の最初の行に ID / Id があり、"User-specified" ではない）。そうなら metavar から作った名前。"""
    # SYNOPSIS の行（次の行が `[--...` や `--...`）ではなく、FLAGS の見出しと説明の組を使う
    for m in re.finditer(r'^ +' + re.escape(flag) + r'=([A-Z][A-Z0-9_]*)\n +([^\n]+)', helptext or '', re.M):
        if m.group(2).lstrip().startswith(('[', '--', '(', '|')):
            continue
        if not re.search(r'\b(ID|Id)\b', m.group(2)) or re.match(r'User-specified', m.group(2)):
            return None
        return _id_name(m.group(1))
    return None


def _linestart_ok(lines, q, p0, r):
    """説明の段落で、前の行が英字で終わり（文の途中で折り返し。"... and API\n    my-api, run:" のように大文字の語でも）、
    この行の先頭に置き換える値があるか。汎用の名前（gflag）・メールアドレスは、ふつうの語と同じ綴りになるため対象外（変更系の例の規則と同じ。#1466 r2）"""
    return (q > p0 and r[0] != 'gflag' and '@' not in str(r[-1]) and '@' not in str(r[-2])
            and re.search(r'[A-Za-z]$', lines[q - 1].rstrip()) is not None)


def id_replacements(cmd, full, verb, syn, helptext):
    """変更系・送信系の例（1 行に結合済み）で、既存リソースを指す数値のリテラルと、その置き換え先のプレースホルダーを返す
    （#1268 r6 の Codex P1、ユーザー判断）。[('pos', 値, 名前) | ('flag', フラグ, 値, 名前)]。
    対象は、SYNOPSIS の位置引数（作る側の動詞を除く）と、help の説明で既存リソースの ID を取るフラグ（`--model` / `--index` / `--deployed-model-id` 等）。"""
    out = []
    if not full or not cmd.startswith(full):
        return out
    ph = _send_placeholder(syn)
    if not ph:
        # リソースのグループの無い SYNOPSIS（`gcloud ai-platform jobs update JOB`）は、コマンドの直後の位置引数の名前を使う（#1271 r8）
        _mp = re.match(re.escape(full) + r' ([A-Z][A-Z0-9_]*)\b', ' '.join((syn or '').split()))
        ph = _id_name(_mp.group(1)) if _mp and _mp.group(1) not in ('GCLOUD_WIDE_FLAG',) else None
    # 作る側の動詞でも、位置引数が作るリソースではなく親（tensorboard-experiments create の TENSORBOARD 等）なら既存リソースとして置き換える
    noun = _coll_singular(full.split()[-2].replace('-', '_')) if len(full.split()) > 2 else ''
    # `dataproc batches submit pyspark` のように submit の後に種類が来るコマンドは、submit の前の語が作るリソース（`--batch` は新しい batch の ID）
    _fw = full.split()
    _submit = len(_fw) > 3 and _fw[-2] == 'submit' and not _CREATES.match(verb or '')
    if _submit:
        noun = re.sub(r'(?<=CH|SH)E$', '', _coll_singular(_fw[-3].replace('-', '_')))
    # 作るリソースの名前（`semantic-governance-policies create POLICY` の POLICY）は親ではない（#1271 r8: 複数形の語尾を正しく単数にし、
    # グループ名がその名前で終わる場合も作る側とみなす）
    _phb = re.sub(r'_ID$', '', ph or '')
    parent = bool(ph) and ph != noun and not ph.startswith(noun) and not noun.endswith('_' + _phb)
    pos_ph = ph
    creates = bool(_CREATES.match(verb or '')) or _submit
    if ph and (not creates or parent):
        # 数値の ID に加えて、`my-` で始まる固定の名前（`delete my-policy`）も置き換える（#1271 r8 の Codex P0、ユーザー判断）
        mp = re.match(re.escape(full) + r' (\d+|' + _FIXED_NAME_POS + r')(?= |$)', cmd)
        if not mp:
            # 位置引数がフラグ（`--location=global`）の後に来る例（`dns-threat-detectors delete --location=global my-dns-threat-detector`。
            # 2026-12 の gcp-networking 再生成のレビューで、説明文とコマンドの名前が食い違った）。`--flag=value` の形のフラグだけを飛ばす
            mp = re.match(re.escape(full) + r'(?: --[a-z][a-z0-9-]*=\S+)+ (\d+|' + _FIXED_NAME_POS + r')(?= |$)', cmd)
        mv = re.match(re.escape(full) + r' (\d+)@(\d+)(?= |$)', cmd)
        if mp:
            out.append(('pos', mp.group(1), _id_name(ph)))
        elif mv and (re.search(r'\(([A-Z][A-Z0-9_]*)_VERSION :', ' '.join((syn or '').split())) or _preflight(verb, full)):
            # `models delete-version 123@1234` の MODEL_VERSION は `<モデル>@<バージョン>`（#1269 r1 の Codex P1）。事前確認の
            # `models describe 123@2` も同じ形にする（#1271 r8）
            _mvs = re.search(r'\(([A-Z][A-Z0-9_]*)_VERSION :', ' '.join((syn or '').split()))
            base = _id_name(_mvs.group(1)) if _mvs else _id_name(ph)
            out.append(('pos', f'{mv.group(1)}@{mv.group(2)}', f'{base}@VERSION_ID'))
            out += [('desc', mv.group(1), base), ('desc', mv.group(2), 'VERSION_ID')]
    for mf in re.finditer(r'(?<!\S)(--[a-z][a-z0-9-]*)=(\d+|' + _FIXED_NAME + r')(?=\s|$)', cmd):
        if mf.group(1) == '--project':
            continue
        ph = _flag_id_placeholder(helptext, mf.group(1))
        # alpha / beta のブロックは NAME と SYNOPSIS しか無く、フラグの説明から ID のフラグかを決められない。名前が `-id` で終わり、SYNOPSIS の
        # metavar が `<X>_ID` のフラグ（`--tensorboard-id=TENSORBOARD_ID`）は既存リソースの ID を取るとみなす（#1269 r9）
        # SYNOPSIS の続き行（`          --tensorboard-id=TENSORBOARD_ID)`）をフラグの見出しと取り違えないよう、SYNOPSIS の節を除いて探す（#1271 r1）
        # EXAMPLES の続き行（`--tensorboard-id=12345 \\`）も見出しではないので、FLAGS / ARGUMENTS の節だけを見る
        _flags_txt = ''.join(x for x in re.split(r'(?m)^(?=[A-Z][A-Z /-]+\n)', helptext or '')
                             if re.match(r'[A-Z ]*(?:FLAGS|ARGUMENTS)\n', x) and not x.startswith('GCLOUD WIDE'))
        if not ph and mf.group(1).endswith('-id') and not re.search(r'^ +' + re.escape(mf.group(1)) + r'=', _flags_txt, re.M):
            mm = re.search(re.escape(mf.group(1)) + r'=([A-Z][A-Z0-9_]*_ID)\b', ' '.join((syn or '').split()))
            ph = mm.group(1) if mm else None
        # SYNOPSIS の主リソースの属性のフラグ（`(DATA_OBJECT : --collection=COLLECTION --location=LOCATION)` の `--collection`）は親リソースを指すので、
        # metavar の名前（`COLLECTION_ID`）にする（#1271 r8: 同じページのほかの例と名前をそろえる）
        if not ph:
            _ga = re.search(r'\((?:--[a-z][a-z0-9-]*=)?[A-Z][A-Z0-9_]* :((?: --[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*)+)\)', ' '.join((syn or '').split()))
            if _ga and mf.group(1) not in ('--region', '--location'):
                _mv = re.search(r'(?<!\S)' + re.escape(mf.group(1)) + r'=([A-Z][A-Z0-9_]*)', _ga.group(1))
                ph = _id_name(_mv.group(1)) if _mv else None
        # 作る側の動詞で、作るリソース自身の ID のフラグ（`tensorboard-runs create --tensorboard-run-id=...`）は新しい名前なので置き換えない
        if ph and creates and ((noun and ph.startswith(noun)) or mf.group(1) in ('--id', '--name')):
            ph = None  # `--id` / `--name` は作るリソース自身の名前（logging saved-queries create --id=my-saved-query。ID_ID にしない）
        if ph and _shape_value(helptext, mf.group(1), ph) == ph.lower().replace('_', '-'):
            ph = ph.lower().replace('_', '-')  # help が小文字だけを受け付けると書く ID（大文字のプレースホルダーは gcloud が拒否する）
        if ph:
            out.append(('flag', mf.group(1), mf.group(2), ph))
    # 汎用の小文字の名前（`--model=model-name` / `--version=version` / `--agent="agent-name"`）も既存リソースを指す固定の値なので、
    # SYNOPSIS の metavar（`MODEL` / `VERSION` / `AGENT`、ページのほかの例と同じ名前）にする（#1271 r10 の Codex P1。`my-` で始まらず数値でも
    # ないため、上の規則では拾えなかった）。値が metavar の小文字形か、それに `-name` / `-id` を付けた形のときだけ当てる
    _synj = ' '.join((syn or '').split())
    for mf in re.finditer(r'(?<!\S)(--[a-z][a-z0-9-]*)=(["\']?)([a-z][a-z0-9-]*)\2(?=\s|$)', cmd):
        fl, v = mf.group(1), mf.group(3)
        if fl in ('--project', '--region', '--location', '--display-name', '--description') or any(r[1] == fl for r in out if r[0] == 'flag'):
            continue
        mm = re.search(r'(?<![\w-])' + re.escape(fl) + r'=([A-Z][A-Z0-9_]*)\b', _synj)
        if not mm:
            continue
        low = mm.group(1).lower().replace('_', '-')
        if v not in (low, low + '-name', low + '-id'):
            continue
        if creates and noun and mm.group(1).startswith(noun):
            continue
        out.append(('gflag', fl, v, mm.group(1)))
    # `--flag=key=value,...` 形式（ArgDict）の値のうち、既存リソースを指すキー（`name` / `network` / `subnetwork` / `dns-zone-name` 等）の
    # `my-*` の固定値もプレースホルダーにする（#1271 r12 の Codex P1。r8 では設定値として対象外にしていた）。`name` は `<フラグの語>_NAME`
    # （`--gateway-config` → `GATEWAY_NAME`）、ほかはキーの大文字形（`NETWORK` / `SUBNETWORK` / `DNS_ZONE_NAME`）
    for mf in re.finditer(r'(?<!\S)(--[a-z][a-z0-9-]*)=([\'"]?[a-z][a-z0-9-]*=\S+)', cmd):
        fl = mf.group(1)
        if fl in ('--project', '--labels', '--update-labels', '--metadata'):
            continue
        for mk in re.finditer(r'(?:^|,)[\'"]?([a-z][a-z0-9-]*)=(' + _KV_NAME + r')(?=[,\s\'"]|$)', mf.group(2)):
            k, v = mk.group(1), mk.group(2)
            if k == 'name':
                ph = re.sub(r'-(?:config|spec|settings)$', '', fl[2:]).upper().replace('-', '_') + '_NAME'
            else:
                ph = k.upper().replace('-', '_')
            # Discovery が値を URI の書式で示すキーは、その形にする（#1271 r13 の Codex P2）。リージョンは例の --location / --region の値
            uri = _KV_URI.get((fl, k))
            if uri:
                _lm = re.search(r'(?<!\S)--(?:location|region)=([a-z]+-[a-z]+[0-9]+)(?=\s|$)', cmd)
                repl = uri.format(region=_lm.group(1) if _lm else 'REGION')
            else:
                repl = ph
            out.append(('kv', fl, k, repl, v, ph))
    # 完全修飾名（`projects/.../<コレクション>/<数値>/...`）の中の数値 ID も、コレクション名の単数形のプレースホルダーにする
    # （#1269 r3: `models copy --source-model=.../models/123`。r9 で、位置引数・カンマ区切りの値・名前の途中の数値
    # （`tensorboards/12345/experiments/...`）と、同じコレクションの別の ID の番号付け（`CHANNEL_ID_1` / `_2`）に広げた）
    fqs = _fq_ids(cmd) + _fq_ids(cmd, names=True)
    if re.match(r'gcloud (?:(?:alpha|beta) )?assured\b', full or ''):
        fqs += [x for x in _fq_ids(cmd, orgs=True) if x not in fqs]
    # 位置引数の完全修飾名の末尾の ID は、SYNOPSIS の位置引数の名前（`TENSORBOARD_TIME_SERIES_ID` 等）にそろえる（同じブロックの
    # 「Or with flags」の例の短い ID と同じ名前になるように）。作る側の動詞で位置引数が作るリソース自身なら、その末尾は新しい名前なので置き換えない
    pos_tok = cmd[len(full):].split()[0].strip('\'"') if cmd[len(full):].split() else ''
    if pos_ph and pos_tok.startswith('projects/'):
        if creates and not parent:
            fqs = [x for x in fqs if pos_tok != x[0] + x[1]]
        fqs = [(pre, num, _id_name(pos_ph)) if pos_tok == pre + num else (pre, num, nm) for pre, num, nm in fqs]
    # コレクション名から作った名前（`experiments` → `EXPERIMENT_ID`）は、SYNOPSIS に同じ語で終わる名前（`TENSORBOARD_EXPERIMENT_ID`）が
    # 1 つだけあればそれにそろえる（同じブロックのフラグの例と同じ名前になるように、#1271 r8）
    _syn_ids = set(re.findall(r'\b([A-Z][A-Z0-9_]*_ID)\b', ' '.join((syn or '').split())))
    if pos_ph:
        _syn_ids.add(_id_name(pos_ph))
    def _align(nm):
        hit = [x for x in _syn_ids if x == nm or x.endswith('_' + nm)]
        return hit[0] if len(hit) == 1 else nm
    # 数値の ID（`models/123` → `MODEL_ID`）は従来の名前のまま。固定の名前（`my-*`）にだけ当てる
    fqs = [(pre, num, _align(nm) if re.fullmatch(_FIXED_NAME, num) else nm) for pre, num, nm in fqs]
    out += [('fq',) + x for x in fqs]
    # 異なる元の名前を同じプレースホルダーに写さない（network-connectivity hubs accept-spoke-update: 位置引数の `my-hub` → `HUB_ID` と、
    # `--spoke=.../hubs/my-spoke` の `hubs/` の末尾の `my-spoke` → `HUB_ID` が同名になり、説明文の "a spoke named my-spoke" まで `HUB_ID` になる）。
    # コレクション名から作った名前が、別の元の名前の置き換え先と同じなら、元の名前（`my-spoke` → `SPOKE_ID`）から作る
    _used = {}
    for r in out:
        if r[0] == 'pos':
            _used.setdefault(r[2], set()).add(r[1])
        elif r[0] in ('flag', 'gflag'):
            _used.setdefault(r[3], set()).add(r[2])
    _res = []
    for r in out:
        if r[0] == 'fq' and re.fullmatch(_FIXED_NAME, r[2]) and r[3] in _used and r[2] not in _used[r[3]]:
            # 完全修飾名が `--flag=...` の値なら、フラグの名前（`--peer-autonomous-database` → `PEER_AUTONOMOUS_DATABASE_ID`、`--spoke` → `SPOKE_ID`）
            _fm = re.search(r'(--[a-z][a-z0-9-]*)=["\']?' + re.escape(r[1] + r[2]) + r'(?![\w-])', cmd)
            r = (r[0], r[1], r[2], _id_name(_fm.group(1)[2:].replace('-', '_').upper()) if _fm
                 else _id_name(re.sub(r'^my[-_]', '', r[2]).replace('-', '_').upper()))
        _res.append(r)
    return _res


_FQ_SEG = re.compile(r'/([a-z][A-Za-z]*)/(\d+)(?=[/\s,\'"\\\]}]|$)')
# 変更系の例で既存リソースを指す固定の名前（`my-policy` / `my-tensorboard-experiment`、#1271 r8）
_FIXED_NAME = r'my-[a-z0-9-]*[a-z0-9]'
# 位置引数の固定名だけは `my_table`（biglake hive tables）のようにアンダースコア区切りも置き換える。完全修飾名・ArgDict の値（`datasets/my_dataset` 等の宛先）は従来どおりハイフンのみ
_FIXED_NAME_POS = r'my[-_][a-z0-9_-]*[a-z0-9]'
# ArgDict のキーの値の固定名（`dns-zone-name=my-zone.example.com.` のように `.` を含むものも、#1271 r12）
_KV_NAME = r'my-[a-z0-9.-]*[a-z0-9.]'
# Discovery の説明が URI の書式を示すキー（`GoogleCloudAiplatformV1GatewayConfig` の network / subnetwork:
# "Format: projects/{project}/global/networks/{network}" / "Format: projects/{project}/regions/{region}/subnetworks/{subnetwork}"）
_KV_URI = {('--gateway-config', 'network'): 'projects/PROJECT_ID/global/networks/NETWORK',
           ('--gateway-config', 'subnetwork'): 'projects/PROJECT_ID/regions/{region}/subnetworks/SUBNETWORK'}
_FQ_NAME_SEG = re.compile(r'/([a-z][A-Za-z]*)/(' + _FIXED_NAME + r')(?=[/\s,\'"\\\]}]|$)')
# assured の例の `organizations/<数値>`（収録済み main は ORGANIZATION_ID にしている）
_FQ_TOP_ORG = re.compile(r'(?<![\w/.-])(organizations)/(\d+)(?=[/\s,\'"\\\]}]|$)')


def _fq_ids(text, names=False, orgs=False):
    """text の中の完全修飾名にある数値 ID を [(コレクションまでの接頭辞, 数値, プレースホルダー), ...] で返す。
    接頭辞は、同じ名前（空白・引用符・カンマで区切られた 1 語）の `projects/` から数値の直前まで。
    バージョン番号（`versions/1`・`cryptoKeyVersions/1`）と、複数形でない区切り（`subnetworks/default/1`）は対象外。
    同じコレクションに別の数値が複数あるときは、出てくる順に `_1`、`_2` を付ける。"""
    found = []
    _ms = list((_FQ_NAME_SEG if names else _FQ_SEG).finditer(text)) + (list(_FQ_TOP_ORG.finditer(text)) if orgs and not names else [])
    for m in sorted(_ms, key=lambda x: x.start()):
        coll = m.group(1)
        # 同じ名前（空白・引用符・カンマ・`=` で区切られた 1 語）の先頭が `projects/` / `organizations/` / `folders/` のときだけ対象にする
        # （assured / compliance-manager / scc の `organizations/123/locations/.../workloads/456` も、レビューが直した形のプレースホルダーにする）
        # 数値の ID は projects/ だけを対象にする（`organizations/123` `folders/456` は公式の例のまま。レビューが残した形）。`my-*` の固定名は organizations/ folders/ も対象
        start = max(text.rfind(_pre, 0, m.start(2)) for _pre in (('projects/', 'organizations/', 'folders/') if (names or orgs) else ('projects/',)))
        if start < 0 or re.search(r'[\s,\'"=]', text[start:m.start()]) or (start > 0 and text[start - 1] not in ' \t\n\'"=,/'):
            continue
        if coll.endswith('s') and not re.search(r'(?:^v|V)ersions$', coll):
            found.append((text[start:m.start(2)], m.group(2), coll))
    out, seen = [], {}
    for pre, num, coll in found:
        seen.setdefault(coll, [])
        if num not in seen[coll]:
            seen[coll].append(num)
    for pre, num, coll in found:
        base = _id_name(_coll_singular(coll))
        ph = base if len(seen[coll]) == 1 else f'{base}_{seen[coll].index(num) + 1}'
        if (pre, num, ph) not in out:
            out.append((pre, num, ph))
    return out


def _split_midline_bs(ex):
    """`$ gcloud` で始まる行の途中の `\\` + 空白を、`\\` + 改行 + 字下げ（`$` の位置 + 4）にする。(新しい本文, 分けた行数)"""
    out, n = [], 0
    for ln in ex.split('\n'):
        if ln.lstrip().startswith('$ gcloud') and MIDBS.search(ln):
            ind = ' ' * (len(ln) - len(ln.lstrip()) + 4)
            parts = re.split(r'\s*\\\s+(?=\S)', ln)
            out.append(parts[0] + ' \\')
            for p in parts[1:-1]:
                out.append(ind + p + ' \\')
            out.append(ind + parts[-1])
            n += 1
            continue
        out.append(ln)
    return '\n'.join(out), n


def _join_midtoken(ex):
    r"""EXAMPLES の行のうち、`gcloud help` が引数の途中（空白でない文字の直後）で `\` と改行・字下げを挟んで折り返した行を、次の行と結合する
    （#1269 r9 の Codex P2: `.../models/\` の次の行に `MODEL_ID`）。シェルは `\` と改行を取り除いた後の字下げで引数を分けるため、
    そのままでは 1 つの引数が 2 つに割れる（単一引用符の中では `\` と改行がそのまま値に残る）。結合した後の文と、結合したかを返す。"""
    lines = ex.split('\n')
    out, did = [], False
    k = 0
    para = ''  # 直前の空行からここまでの例の本文（引用符が開いているかの判定に使う）
    while k < len(lines):
        ln = lines[k]
        if not ln.strip() or ln.lstrip().startswith('$ gcloud'):
            para = ''
        # 二重引用符の値の中で ` \` + 改行で折り返した行（`--format="table[...](name:sort=1, \` + `zone:label=zone, status)"`、#2186 topic-formats）は、
        # 引用符の中に折り返しの字下げが残るため、空白 1 つで次の行と結合する
        while (re.search(r'\s\\$', ln) and k + 1 < len(lines) and lines[k + 1].strip() and not lines[k + 1].lstrip().startswith('-')
               and '$ gcloud' in para + ln and _inq_txt(para + '\n' + ln[:-1]) == '"'):
            ln = ln[:-1].rstrip() + ' ' + lines[k + 1].lstrip()
            k += 1
            did = True
        while re.search(r'\S\\$', ln) and k + 1 < len(lines) and lines[k + 1].strip():
            if lines[k + 1].lstrip().startswith('--') and not ln.rstrip('\\').endswith(('=', '-')):
                # help が `--iam-account=...com\` と `--project=...` を別の行に分けた（引数と引数の間）ときは、結合すると `...com--project=...` の
                # 連結になる（#2186 topic-formats）。`\` の前に空白を足し、次の行は結合しない
                ln = ln[:-1] + ' \\'
                did = True
                break
            ln = ln[:-1] + lines[k + 1].lstrip()
            k += 1
            did = True
        out.append(ln)
        para += '\n' + ln
        k += 1
    return '\n'.join(out), did


def _inq_txt(t):
    """t の終わりで開いている引用符（`'` / `"`）か None（_open_quote と同じ判定）。"""
    q = None
    for ch in t:
        if q:
            if ch == q:
                q = None
        elif ch in "'\"":
            q = ch
    return q


def _join_json_strings(ex):
    """EXAMPLES の例（`$ gcloud` で始まる段落）のうち、単一引用符で囲んだ値の中の JSON の文字列（`"..."`）の途中に help が入れた
    改行と字下げを、1 つの空白にする（#1276 r1 の Codex P1: `"title":"Batched Movie` + 改行 + `1"` のまま単一引用符で渡すと、
    JSON の文字列の中の改行になり、不正な JSON になる）。JSON の文字列の外の改行（JSON として正しい空白）はそのまま。(新しい本文, 直したか)"""
    out, did = [], False
    for para in re.split(r'(\n\s*\n)', ex):
        if not para.lstrip().startswith('$ gcloud'):
            out.append(para)
            continue
        # sq: シェルの単一引用符の中、sdq: シェルの二重引用符の中、dq: 単一引用符の中の JSON の文字列の中
        buf, sq, sdq, dq, k = [], False, False, False, 0
        while k < len(para):
            ch = para[k]
            if (sq and dq or sdq) and ch == '\\':
                buf.append(para[k:k + 2])
                k += 2
                continue
            if ch == "'" and not dq and not sdq:
                sq = not sq
            elif ch == '"' and not sq:
                sdq = not sdq
            elif ch == '"' and sq:
                dq = not dq
            elif ch == '\n' and sq and dq:
                m_ = re.match(r'\n[ \t]*', para[k:])
                buf.append(' ')
                k += m_.end()
                did = True
                continue
            buf.append(ch)
            k += 1
        out.append(''.join(buf))
    return ''.join(out), did


def _desc_fq(nb):
    """変更系のコマンドのフラグ説明に書かれた値の例（`e.g. --notification-channels=projects/fake-project/notificationChannels/123,...`）の、
    固定のプロジェクト名と完全修飾名の中の数値 ID をプレースホルダーにする（#1269 r9 の Codex P1）。フラグの見出しの行（5 文字の字下げで始まる
    `--flag=METAVAR`）と SYNOPSIS・EXAMPLES・GCLOUD WIDE FLAGS は対象外。[(フラグ, [プレースホルダー])] を返す。"""
    secs = re.split(r'(?m)^(?=[A-Z][A-Z /-]+\n)', nb)
    done = []
    for n, sec in enumerate(secs):
        if not re.match(r'(?:REQUIRED |OPTIONAL |)FLAGS\n|POSITIONAL ARGUMENTS\n|[A-Z ]*COMMAND FLAGS\n', sec) or sec.startswith('GCLOUD WIDE'):
            continue
        def fix(mm):
            tok = mm.group(2)
            new = re.sub(r'\bprojects/(?!PROJECT_ID\b|PROJECT_NUMBER\b|\{)([a-z][a-z0-9-]*)/',
                         lambda _m: _m.group(0) if _m.group(1) in _PUBLIC_PROJECTS else 'projects/PROJECT_ID/', tok)
            ids = _fq_ids(new)
            new = apply_id_replacements(new, '', [('fq',) + x for x in ids])
            if new != tok:
                proj = ['PROJECT_ID'] if new.count('projects/PROJECT_ID/') > tok.count('projects/PROJECT_ID/') else []  # 公開プロジェクトは置換していないので記録しない
                done.append((mm.group(1), proj + [x[2] for x in ids]))
            return mm.group(1) + '=' + new
        secs[n] = re.sub(r'(?m)(?<!^     )(?<![\w-])(--[a-z][a-z0-9-]*)=(\S*projects/\S*)', fix, sec)
    return ''.join(secs), done


def _coll_singular(c):
    """REST のコレクション名（`models` / `indexEndpoints` / `indexes`）を、プレースホルダーの名前（`MODEL` / `INDEX_ENDPOINT` / `INDEX`）にする。"""
    w = re.sub(r'(?<=[a-z0-9])(?=[A-Z])', '_', c).upper()
    if w.endswith('SERIES'):
        return w
    if w.endswith('IES'):
        return w[:-3] + 'Y'
    if w.endswith(('XES', 'SSES')):
        return w[:-2]
    return w[:-1] if w.endswith('S') else w


def _attr_has_default(full, attr, helptext):
    """help の「To set the <attr> attribute:」に "The default is ..." があるか（その属性は省略できるので足さない）。
    alpha / beta の help は生成ページに NAME と SYNOPSIS しか無いため、durable/prevhelp-*/ の `--help` のキャッシュも見る。"""
    import glob as _g
    import os as _os
    name = attr[2:].replace('-', '_')
    # help は属性名を `private_connection` とも `private-connection` とも書く（datastream routes は後者）
    names = [name] + ([attr[2:]] if attr[2:] != name else [])
    texts = [helptext or '']
    w = full.split()
    if len(w) > 2 and w[1] in ('alpha', 'beta'):
        texts.append(_prevhelp(full))  # GCP_PREVHELP（スキルごとのキャッシュ）の `--help`。無ければ ''
        here = _os.path.dirname(_os.path.abspath(__file__))
        for f in _g.glob(_os.path.join(here, 'durable', 'prevhelp-*', f'{w[1]}_{"_".join(w[2:])}.txt')):
            texts.append(re.sub(r'\x1b\[[0-9;]*m', '', open(f, encoding='utf-8', errors='replace').read()))
    for t in texts:
        for _n in names:
            m = re.search(r'To set the ' + re.escape(_n) + r' attribute:\n((?:[^\n]*\n){1,8})', t)
            if m and 'The default is' in m.group(1):
                return True
            # `+ use global location.` / `+ use default global location .` は、フラグも完全修飾名も無いとき global を使う既定（edge-cache・
            # service-extensions・secure-access-connect）。省略できるので足さない（足すと Notes の「無いと失敗する」が偽になる）
            # （`use default global location .`（internal-ranges）/ `default value of location is [global]` / `global is the only supported location` の形は、収録済み main が `--location` を足したままなので対象外）
            if m and re.search(r'\+ (?:use global (?:location|region)|(?:location|region) is global by default)', ' '.join(m.group(1).split())):
                return True
            # --region / --location 以外の親の属性は、"defaults to ..." の既定（Cloud Run の --namespace の "Otherwise, defaults to project ID." 等）も
            # 省略できる印とみなす（#1350 で親の属性に広げたとき、既定のある属性まで足さないため。--region / --location の扱いは従来どおり）
            if m and attr not in ('--region', '--location') and re.search(r'\bdefaults? to\b', ' '.join(m.group(1).split()), re.I):
                return True
    return False


_FQNAME = re.compile(r'''^['"]?/?(?:projects|organizations|folders)/''')


def _is_fq(tok):
    """位置引数・フラグの値が、属性（project / location 等）を名前から決める完全修飾名か。`projects/...` は従来どおり、`organizations/...` / `folders/...` は
    名前に `/locations/` を含むものだけ。"""
    t = tok.strip('\'"').lstrip('/')  # help は `/projects/myproject/datasets/...` のように先頭に `/` を付けた形も書く（bq tables）
    return bool(_FQNAME.match(tok)) and (t.startswith('projects/') or '/locations/' in t)


def missing_resource_attrs(cmd, full, syn, helptext=''):
    """SYNOPSIS の主リソースの引数グループ（`(TENSORBOARD : --region=REGION)` 等）にある `--region` / `--location` が、例に無いものを返す
    （#1268 の後続、ユーザー判断: gcloud 593.0.0 が "Error parsing [...]" / "Failed to find attribute" で止まる変更系・送信系の例）。
    位置引数が完全修飾名（`projects/...`）なら属性は名前から決まるので足さない。"""
    # 主リソースが複数を取る位置引数（`(ENVIRONMENTS [ENVIRONMENTS ...] : --location=LOCATION)`、composer environments delete・operations delete）も
    # 同じグループとして扱う（#1342 の Codex P2: 短い ID の delete の例に --location が足されていなかった）
    # `([TABLE : --dataset=DATASET] --all)` のように、主リソースの引数グループが `[...]` で括られた形（bq tables config export）も同じ
    m = re.search(r'[(\[]((?:--[a-z][a-z0-9-]*=)?[A-Z][A-Z0-9_]*)(?: \[[A-Z][A-Z0-9_]* \.\.\.\])? :((?: --[a-z][a-z0-9-]*=[A-Z][A-Z0-9_]*)+)[)\]]',
                  ' '.join((syn or '').split()))
    if not m or not full or not cmd.startswith(full):
        return []
    rest = cmd[len(full):].split()
    # help の例が属性フラグを `--entry_group=...`（アンダースコア）と書くことがある（dataplex entries create / entry-links）。ハイフンの綴りに
    # そろえて照合しないと、同じ属性の `--entry-group=ENTRY_GROUP` を二重に足してしまう（#2197 のレビュー）
    cmd = re.sub(r'(?<!\S)(--[a-z0-9]+(?:_[a-z0-9]+)+)(?=[=\s]|$)', lambda _m: _m.group(1).replace('_', '-'), cmd)
    if m.group(1).startswith('--'):
        # 主リソースをフラグで指すコマンド（`tensorboard-runs list (--tensorboard-experiment-id=... : --region=REGION ...)`、#1271 r1）
        fl = m.group(1).split('=')[0]
        mv = re.search(r'(?<!\S)' + re.escape(fl) + r'[= ](\S+)', cmd)
        if not mv or _is_fq(mv.group(1)):
            return []
    else:
        # 位置引数の無い例（コマンド名だけの例など）は、属性だけ足しても実行できないので対象外（Incomplete example の行が扱う）。
        # コマンド名を 2 回書いた例（`stream-logs stream-logs HP_TUNING_JOB`）もページ別の訂正（HELP_TEXT_FIXES）が直すので対象外
        if not rest or rest[0].startswith('-') or rest[0] == full.split()[-1]:
            return []
        # `projects/...` に加え `organizations/...` / `folders/...` の完全修飾名（dataplex encryption-config update の
        # `organizations/123/locations/us-central1/encryptionConfigs/default`）も、属性は名前から決まるので足さない（#2196 のレビュー）
        if _is_fq(rest[0]):
            return []
    out = []
    # --region / --location だけでなく、親リソースの属性（datastream routes の --private-connection、metastore の --service / --database 等）も
    # 足す（#1350 の Codex P1: 短い ID の routes delete の例に --private-connection が無く、gcloud 593.0.0 は "Error parsing [route]." で止まる）。
    # 複数の型の親を取るリソース（dataflow config-store-settings の `(SETTING : --folder=FOLDER --location=LOCATION --organization=ORGANIZATION)`）の
    # --folder / --organization はプロジェクトとの択一なので足さない（--project だけで解析できることを確認済み）
    # 複数の型のうちの 1 つを取るリソース（network-services route-views の `This resource can be one of the following types: [...meshes.routeViews,
    # ...gateways.routeViews]`、SYNOPSIS は `(--route-view=ROUTE_VIEW : --gateway=GATEWAY --location=LOCATION --mesh=MESH)`）の、型ごとの親
    # （--gateway / --mesh）は択一で、例がどちらの型かは help の例の文からしか決まらない。例にどちらかがあれば他方は足さず、どちらも無ければどちらも足さない
    # （両方を足すと `--mesh` と `--gateway` を同時に指定する、実行できない例になる）。--location / --region は型に依らないので従来どおり足す
    # 択一の親は、型の一覧（`[...meshes.routeViews, ...gateways.routeViews]`）の一部の型にだけ現れるコレクション名の属性。全部の型に現れる属性
    # （pam grants の `--entitlement`）は択一ではないので、従来どおり足す
    _tm = re.search(r'can be one of the following types:\s*\[([^\]]+)\]', ' '.join((helptext or '').split()))
    _types = [x.strip() for x in _tm.group(1).split(',')] if _tm else []

    def _alt(attr):
        n = attr[2:].replace('-', '_')
        cands = {n + 's', n + 'es'} | {re.sub(r'_(\w)', lambda x: x.group(1).upper(), n) + 's', re.sub(r'_(\w)', lambda x: x.group(1).upper(), n) + 'es'}
        k = sum(1 for t in _types if any(f'.{c}.' in t + '.' for c in cands))
        return 0 < k < len(_types)
    # 組織だけを親に取る単一の型のリソース（number-registry org-number-registries の `(ORG_NUMBER_REGISTRY : --location=LOCATION
    # --organization=ORGANIZATION)`）の --organization は、プロジェクトとの択一ではなく必須の属性なので足す（2026-12 の gcp-networking
    # 再生成のレビュー: alpha の EXAMPLES が --organization を欠いていた）。型の一覧（"can be one of the following types"）がある
    # リソースと、グループに --project / --folder があるものは従来どおり足さない
    _grp = re.findall(r'(--[a-z][a-z0-9-]*)=', m.group(2))
    _orgonly = ('--organization' in _grp and '--project' not in _grp and '--folder' not in _grp and not _types
                and 'can be one of the following types' not in ' '.join((_prevhelp(full) or '').split())
                # プロパティで省略できる属性（access-context-manager の `set the property access_context_manager/organization`）は足さない
                and not any(re.search(r'To set the organization attribute:\n(?:[^\n]*\n){0,8}?[^\n]*(?i:property)', t or '') for t in (helptext, _prevhelp(full))))
    for a in re.findall(r'(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)', m.group(2)):
        if a[0] in ('--folder', '--organization', '--project', '--billing-account') and not (a[0] == '--organization' and _orgonly):
            continue
        if _types and a[0] not in ('--location', '--region') and _alt(a[0]):
            continue
        if not re.search(r'(?<!\S)' + re.escape(a[0]) + r'(?:=|\s)', cmd.split(' -- ')[0]) and not _attr_has_default(full, a[0], helptext):
            out.append(f'{a[0]}={a[1]}')
    return out


def missing_required_flags(cmd, full, syn):
    """alpha / beta のコマンドの例が、SYNOPSIS の必須のフラグ（角括弧・丸括弧の外の `--flag=METAVAR`）を欠くとき、足すフラグを返す
    （2026-12 の gcp-networking 再生成のレビュー: number-registry org-number-registries create の `--admin-project` / `--target-scopes`、
    service-extensions extension-bindings）。択一の組（丸括弧の中）と任意のフラグ（角括弧の中）は足さない。"""
    if not full or not re.match(r'gcloud (?:alpha|beta) ', full) or not cmd.startswith(full):
        return []
    t = ' '.join((syn or '').split())
    t = t[t.find(full) + len(full):] if full in t else t
    # 位置引数の要る SYNOPSIS で例が位置引数を欠く（コマンド名だけの）例は、フラグだけ足しても実行できない（Incomplete example の行が扱う）
    rest = cmd[len(full):].split()
    if re.search(r'[(\[]?[A-Z][A-Z0-9_]* :', t) and (not rest or rest[0].startswith('-')):
        return []
    # リストの値の `--target-scopes=[TARGET_SCOPES,...]` は、角括弧を外す前に `--target-scopes=TARGET_SCOPES` にする
    t = re.sub(r'(--[a-z][a-z0-9-]*)=\[([A-Z][A-Z0-9_]*),\.\.\.\]', r'\1=\2', t)
    prev = None
    while prev != t:
        prev = t
        t = re.sub(r'\[[^\[\]]*\]', ' ', t)
        t = re.sub(r'\([^()]*\)', ' ', t)
    out = []
    for fl, mv in re.findall(r'(?<!\S)(--[a-z][a-z0-9-]*)=([A-Z][A-Z0-9_]*)', t):
        if not re.search(r'(?<!\S)' + re.escape(fl) + r'(?:=|\s|$)', cmd.split(' -- ')[0]):
            out.append(f'{fl}={mv}')
    return out


def apply_id_replacements(text, full, reps):
    """id_replacements の結果を、例の行（help の折り返しを含む）または結合済みのコマンドに当てる。"""
    # 完全修飾名の途中の ID（'fq'）は、長い接頭辞から先に置き換える（短い方を先に置き換えると、長い方の接頭辞が一致しなくなる）
    reps = sorted(reps, key=lambda r: -len(r[1]) if r[0] == 'fq' else 0)
    for r in reps:
        if r[0] == 'desc':
            continue
        if r[0] == 'pos':
            # 位置引数が次の行に折り返された例（`resolve-authorization \\` の次の行に `my-auth-provider`）も対象にする
            # help がコマンド名の語の間で折り返した例（`repository-groups \\` の次の行に `get-iam-policy my-repository-group`）も対象にする
            _fullp = r'(?: \\\n\s*| )'.join(re.escape(w) for w in full.split())
            # 位置引数の前に `--flag=value` が来る例（`delete --location=global my-dns-threat-detector`）も対象にする
            _flg = r'(?:(?: \\\n\s*| )--[a-z][a-z0-9-]*=[^\s\\]+)*'
            text = re.sub(r'((?:^|\$ )' + _fullp + _flg + r'(?: \\\n\s*| ))' + re.escape(r[1]) + r'(?= |\\|$)', r'\g<1>' + r[2], text, count=1, flags=re.M)
        elif r[0] == 'fq':
            # 接頭辞（コレクションまで）の直後の数値だけを置き換える。help の折り返し（`\` と改行・字下げ）は、照合の前に結合している
            text = re.sub(re.escape(r[1]) + re.escape(r[2]) + r'(?=[/\s,\'"\\\]}]|:(?:\s|$)|$)', lambda m_: r[1] + r[3], text)
        elif r[0] == 'kv':
            # フラグの値（空白まで）の中の `key=value` だけを置き換える
            text = re.sub(r'((?<!\S)' + re.escape(r[1]) + r'=(?:[^\s]*?[,\'"])?' + re.escape(r[2]) + r'=)' + re.escape(r[4]) + r'(?=[,\s\\\'"]|$)',
                          lambda m_: m_.group(1) + r[3], text)
        elif r[0] == 'gflag':
            # 引用符で囲んだ値（`--agent="agent-name"`）は引用符ごと置き換える
            text = re.sub(r'(' + re.escape(r[1]) + r'=)(["\']?)' + re.escape(r[2]) + r'\2(?=[\s\\]|$)', r'\g<1>' + r[3], text)
        else:
            text = re.sub(r'(' + re.escape(r[1]) + r'=)' + r[2] + r'(?=[\s\\]|$)', r'\g<1>' + r[3], text)
    return text


def _send_placeholder(syn):
    """SYNOPSIS の最初の位置引数（`(ENDPOINT : --region=REGION)` の ENDPOINT）から、`ENDPOINT_ID` の形のプレースホルダーを作る。"""
    m = re.search(r'\(([A-Z][A-Z0-9_]*) :', ' '.join((syn or '').split()))
    if not m:
        return None
    return m.group(1) if m.group(1).endswith('_ID') else m.group(1) + '_ID'


def _attr_list(vals):
    """Notes 用: 追記したリソース属性フラグを、フラグ名ごとに値をまとめて並べる（`--region` (`REGION` / `us-central1`)。#1271 r9）。"""
    by = {}
    for v in sorted(vals):
        by.setdefault(v.split('=')[0], []).append(v)
    return ' / '.join(f'`{k}`' for k in sorted(by)), ', '.join(' / '.join(f'`{x}`' for x in by[k]) for k in sorted(by))


# 統合してよいのは、help が値を KEY=VALUE の組（辞書）と説明するフラグだけ。繰り返すたびに 1 件を足すリスト型のフラグ
# （"This flag can be repeated to ..."、"multiple times" 等）は、まとめるとキーが重複して別の意味になる（#1319 の Codex P0: bms nfs-shares の
# `--allowed-client`。同型の `--index`（firestore indexes fields）、`--instance-filter-group-labels`（os-config patch-jobs の OR 条件）も）
_DICT_DESC = re.compile(r'\bKEY=VALUE pairs?\b|\bkey-value pairs?\b|\bkey/value pairs?\b|\bdictionary\b', re.I)
_LIST_DESC = re.compile(r'\brepeat(?:ed|able|ing)?\b|\bmultiple times\b|\bmore than once\b|\bspecified multiple\b|\beach (?:use|occurrence) of\b', re.I)


def _flag_desc(helptext, fl):
    """help の FLAGS 節にある、フラグの見出し行から次のフラグ（同じ字下げ）までの説明。見つからなければ ''。"""
    # 見出しの行（`--labels=[KEY=VALUE,...]`）だけを対象にする。値に引用符を含む例の行（`--labels="label2=value2" \\`）を見出しと取り違えない
    m = re.search(r'^( +)' + re.escape(fl) + r'(?:=[^\s"\']*)?\n(.*?)(?=^\1-|^[A-Z][A-Z /-]+\n|\Z)', helptext or '', re.S | re.M)
    return ' '.join(m.group(2).split()) if m else ''


def _dict_flag(helptext, fl):
    d = _flag_desc(helptext, fl)
    return bool(d) and bool(_DICT_DESC.search(d)) and not _LIST_DESC.search(d)


def _merge_repeated(lines, i, j, syn, helptext=''):
    """1 つの例の中で、SYNOPSIS が `--flag=[KEY=VALUE,...]` の形で示すフラグを繰り返している箇所（`--labels="a=1" --labels="b=2"`）を、
    1 つのフラグ（`--labels="a=1,b=2"`）にまとめる（#1271 の Codex レビュー、ユーザー判断: 指摘どおりに直す）。gcloud 593.0.0 は繰り返しを
    `arg_parsers.UpdateAction` でマージするため結果は同じ。(新しい j, まとめたフラグの集合) を返す。"""
    done = set()
    sj = ' '.join((syn or '').split())
    for fl in sorted(set(re.findall(r'(?<!\S)(--[a-z][a-z0-9-]*)=', '\n'.join(lines[i:j + 1])))):
        if not re.search(r'(?<![\w-])' + re.escape(fl) + r'=\[[A-Z][A-Z0-9_]*=[A-Z][A-Z0-9_]*,\.\.\.\]', sj):
            continue
        if not _dict_flag(helptext, fl):
            continue
        rx = re.compile(r'(?<!\S)' + re.escape(fl) + r'=(["\']?)([^\s"\'\\]+)\1(?=\s|\\|$)')
        occ = [(q, mm) for q in range(i, j + 1) for mm in rx.finditer(lines[q])]
        if len(occ) < 2:
            continue
        qch = next((mm.group(1) for _, mm in occ if mm.group(1)), '')
        merged = fl + '=' + qch + ','.join(mm.group(2) for _, mm in occ) + qch
        # 後ろから外す（同じ行の位置がずれないように）。最初の出現をまとめた値にする
        for q, mm in reversed(occ[1:]):
            new = (lines[q][:mm.start()].rstrip(' ') + lines[q][mm.end():]).rstrip(' ')
            lines[q] = '' if new.strip() in ('', '\\') else new
        q0, m0 = occ[0]
        lines[q0] = lines[q0][:m0.start()] + merged + lines[q0][m0.end():]
        # 空になった行を詰め、最後の行が消えたときは、その前の行の末尾の `\\` を外す
        k = i
        while k <= j:
            if lines[k] == '':
                del lines[k]
                j -= 1
                if k > j:
                    lines[j] = re.sub(r'\s*\\$', '', lines[j])
                continue
            k += 1
        done.add(fl)
    return j, done


# 例に --project / --location を足した（または原文の例がすでに渡している）のに、EXAMPLES の説明が「the project and location are taken from gcloud
# properties ...」「the location is taken as global」と書くと、プロパティを変えれば対象が変わると読める（#1446 の Codex P2、gcp-vmware-engine）。
# その文の前に、例が渡すフラグを書いた文を置き、原文の文は「When a flag is omitted, 」の後に verbatim で残す（原文の事実は変えない）。
# 参照先の例: "In the examples without ..." / "In above examples" は、その文より前の全部の例、それ以外は直前の例
_PROP_RX = re.compile(r'(?P<lead>(?:In (?:the (?:second|last|above) example|this example|above examples|the examples without location and project), )?)'
                      r'(?P<subj>(?:[Tt]he )?(?:project|location|region)(?: and (?:the )?(?:location|region))?) (?P<verb>is|are) '
                      r'(?P<how>taken from (?:the )?gcloud propert(?:y|ies) |taken as global)(?P<rest>[^.]*)\.(?=\s|$)')
_PROP_FLAG = {'project': '--project', 'location': '--location', 'region': '--location'}
PROP_NOTE = ('Adapted from the official docs: in EXAMPLES, a sentence that says the project or location "is taken from gcloud properties" (or that the '
             'location "is taken as global") now first says which of --project / --location the example passes, because the example on this page passes '
             'those flags; the original sentence follows verbatim after "When a flag is omitted," and describes the behavior when the flag is not given')


def _prop_sentences(nb):
    """EXAMPLES の「taken from gcloud properties」の文を、例が渡すフラグに合わせる。(新しい help 本文, 書き換えた文の数) を返す。"""
    import textwrap
    ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', nb, re.S | re.M)
    if not ex:
        return nb, 0
    paras = re.split(r'(\n[ \t]*\n)', ex.group(1))
    exs, n = [], 0
    for k in range(0, len(paras), 2):
        p = paras[k]
        st = p.strip()
        if not st:
            continue
        if st.startswith('$ '):
            exs.append(set(re.findall(r'(?<![\w-])(--(?:project|location))=', p)))
            continue
        flat = ' '.join(p.split())
        mm = _PROP_RX.match(flat)
        if not mm or not exs:
            continue
        lead = mm.group('lead')
        refs = exs if ('examples' in lead) else exs[-1:]
        have = set.intersection(*refs)
        subs = re.findall(r'project|location|region', mm.group('subj'))
        if re.search(r'\b(?:the )?location is taken as global', mm.group('rest')):
            subs.append('location')
        passed = [x for x in dict.fromkeys(subs) if _PROP_FLAG[x] in have]
        if not passed:
            continue
        flags = list(dict.fromkeys(_PROP_FLAG[x] for x in passed))
        lead2 = 'In these examples, ' if 'without location and project' in lead else lead
        first = (lead2 + ' and '.join('the ' + x for x in passed) + (' is' if len(passed) == 1 else ' are') + ' passed with '
                 + ' and '.join(flags) + '.')
        first = first[0].upper() + first[1:]
        core = flat[mm.start('subj'):mm.end()]
        core = core[0].lower() + core[1:]
        new = first + ' When a flag is omitted, ' + core + flat[mm.end():]
        ind = re.match(r'[ \t]*', p).group(0)
        paras[k] = textwrap.fill(new, width=80, initial_indent=ind, subsequent_indent=ind, break_long_words=False, break_on_hyphens=False)
        n += 1
    return nb[:ex.start(1)] + ''.join(paras) + nb[ex.end(1):], n


def _adapt_examples(ex, mails, kinds, verb=None, full=None, syn='', helptext=''):
    """help の EXAMPLES 節の本文のうち IAM 変更例だけを書き換える（行の折り返しと字下げは保つ）。
    `$ gcloud ...` から行末のバックスラッシュが続く行までを 1 例とし、principal の置換と `--project=PROJECT_ID` の追記を行う。"""
    _SCOPE_CTX['full'], _SCOPE_CTX['syn'], _SCOPE_CTX['help'] = full or '', syn or '', helptext or ''
    lines = ex.split('\n')
    i = 0
    prev_fq = None  # 直前の例の完全修飾名のプロジェクトとロケーション（"Or with flags" の対、#1271 r9）
    while i < len(lines):
        if not lines[i].lstrip().startswith('$ gcloud'):
            i += 1
            continue
        # 例の直前の説明の段落（"Or with flags:" か、"in region us-central1" のようにリージョンを書いた文か）
        _p0 = i
        while _p0 > 0 and lines[_p0 - 1].strip() == '':
            _p0 -= 1
        while _p0 > 0 and lines[_p0 - 1].strip() != '' and not lines[_p0 - 1].lstrip().startswith('$ '):
            _p0 -= 1
        _para = ' '.join(x.strip() for x in lines[_p0:i])
        pair = prev_fq if (prev_fq and re.search(r'\bOr with flags\b', _para)) else None
        _dl = re.search(r"\b(?:region|location)\s+'?([a-z]+-[a-z]+[0-9]+|global)'?", _para)
        desc_loc = _dl.group(1) if _dl else None

        def _attr_val(a):
            # SYNOPSIS が求める --region / --location は、対の完全修飾名か説明文の値があればそれにする（#1271 r9。無ければプレースホルダー）
            fl = a.split('=')[0]
            v = pair[1] if pair else desc_loc
            if v and fl in ('--region', '--location'):
                kinds.add('attrval')
                return f'{fl}={v}'
            return a
        j = i
        # 引用値が `\\` 無しで改行されている例（JSON の値等）は、引用符が閉じる行までを 1 例とする。行末の `\\` だけで区切ると
        # 例の途中（引用値の中）に `--project=PROJECT_ID` を差し込んでしまう（#1266 で再生成時に見つけた gemini cloud-assist・vector-search の例）
        while (lines[j].rstrip().endswith('\\') or _open_quote(lines, i, j)) and j + 1 < len(lines) and lines[j + 1].strip():
            j += 1
        if not _open_quote(lines, i, j) and not NARROW:
            # alpha / beta だけのコマンドの生成ページは NAME・SYNOPSIS・EXAMPLES しか持たず、フラグの説明（_dict_flag の判定に要る）が無い。
            # `--help` のキャッシュの説明も併せて見る（無いと ai tensorboards / tensorboard-runs / tensorboard-experiments の
            # `--labels` の繰り返しをまとめられない。2026-12 の全再生成の計測で見つけた後退）
            # （EXAMPLES の `--labels="b=2"` の行を見出しと取り違えないよう、`--help` のうち FLAGS 以降だけを渡す）
            _pf = re.search(r'^(?:POSITIONAL ARGUMENTS|REQUIRED FLAGS|OPTIONAL FLAGS|FLAGS)\n.*', _prevhelp(full) if full else '', re.S | re.M)
            j, _mg = _merge_repeated(lines, i, j, syn, _pf.group(0) if _pf else helptext)
            for _f in _mg:
                kinds.add('mergeflag:' + _f)
        cmd = ' '.join(ln.strip().rstrip('\\').strip() for ln in lines[i:j + 1])[2:]
        _PROJ_CTX[0] = cmd
        # GA の help の例がコマンド名だけ（SYNOPSIS の必須のリソース名・--location 等が無い）なら、SYNOPSIS のプレースホルダーと
        # 対象プロジェクトを足す（#1266 の Codex P2。alpha / beta の例は add_preview_examples.py が同じ規則で足している）
        if (not NARROW and _block_mode(full) != 'norewrite' and full and not full.startswith(('gcloud alpha ', 'gcloud beta ')) and full not in SYNOPSIS_SKIP
                and re.fullmatch(re.escape(full) + r'(?: --project=\S+)?', cmd)):
            info = synopsis_complete(full, syn, helptext)
            if info and re.search(r'--project=\S+', cmd) and re.search(r'(?<![\w-])--(?:folder|organization|billing-account)\b', info['args']):
                info = None  # 例が選択肢の 1 つ（--project）を既に名指す。別の選択肢（--folder 等）を足すと排他の併用になる
            if info:
                pm = re.search(r'--project=\S+', cmd)
                proj = pm.group(0) if pm else ('' if _no_project_scope(info['args'], full, syn) else '--project=PROJECT_ID')
                # help が `$ gcloud ... setting-bindings \` + `create` のようにコマンド名の途中で折り返した例もあるため、
                # lines[i..j] を 1 行の完全な例に置き換える（#1266 r2 で、先頭行だけを置換して引数が入らない例を見つけた）
                ind = len(lines[i]) - len(lines[i].lstrip())
                lines[i:j + 1] = [' ' * ind + '$ ' + full + ' ' + info['args'] + (' ' + proj if proj else '')]
                j = i
                desc, sh = _scope_paragraph(lines, i, full, info)
                i, j = i - sh, j - sh
                kinds.add('synopsis:' + full + '\t' + info['args'] + '\t' + ('' if (pm or not proj) else 'p') + '\t'
                          + json.dumps({'choice': info['choice'], 'update': info['update'], 'apikey': info['apikey'], 'desc': desc,
                                        'added': info.get('added', '')} | ({'updatechoice': True} if info.get('updatechoice') else {})
                                       | ({'enum': info['enum']} if info.get('enum') else {})))
                cmd = ' '.join(ln.strip().rstrip('\\').strip() for ln in lines[i:j + 1])[2:]
        k = IAM_SUB.search(cmd)
        if API_KEY.search(cmd) and not NARROW:
            for n in range(i, j + 1):
                lines[n] = API_KEY.sub(API_KEY_FILE, lines[n])
            kinds.add('apikey')
        if k and k.group(1) == 'set-iam-policy':
            # set-iam-policy はポリシー全体の置き換え。既存の bindings を含まないファイルで実行すると権限を取り消すため、例ごと外す
            # （#1265 で Codex が project・principal・etag・取得・編集と 12 回指摘した。ユーザー判断で削除し、Notes で手順を案内する）
            p0 = i
            while p0 > 0 and lines[p0 - 1].strip() == '':
                p0 -= 1
            while p0 > 0 and lines[p0 - 1].strip() != '':
                p0 -= 1
            q = j + 1
            while q < len(lines) and lines[q].strip() == '' and q < len(lines) - 1:
                q += 1
            _REMOVED_SET.append(cmd)
            del lines[p0:q]
            kinds.add('removed:set-iam-policy')
            i = p0
            continue
        if k:
            local = {}
            # _iam_rewrite は 1 行に結合した例に --project を足した前提で `project:` を記録するが、help 本文では引用符等の理由で足さないことがある。
            # Adapted / Notes の「--project を足した」は、この例の書き換え結果から記録する（#1451 r1: 足していない例について足したと書いていた）
            _ik = set()
            _iam_rewrite(cmd, local, _ik)
            kinds.update(x for x in _ik if not x.startswith('project:'))
            _proj0 = _names_project(cmd)
            for addr, ph in local.items():
                mails.setdefault(addr, ph)
            for n in range(i, j + 1):
                lines[n] = MEMBER.sub(lambda m: m.group(1) + ':' + local[m.group(2)] if m.group(2) in local else m.group(0), lines[n])
                lines[n] = _role_sub(lines[n])
            # IAM の例でも、既存リソースを指す固定の名前（`add-iam-policy-binding my-auth-provider`）はプレースホルダーにする（#1271 r8）
            # 読み取り専用の IAM の例（get-iam-policy / test-iam-permissions）は help の名前のまま
            _ireps = (id_replacements(re.sub(r'/ (?=\d)', '/', _joined(lines, i, j)), full, verb, syn, helptext)
                      if _mutating(verb, cmd) and not NARROW else [])
            if _ireps:
                lines[i:j + 1] = apply_id_replacements('\n'.join(lines[i:j + 1]), full, _ireps).split('\n')
                p0 = i
                while p0 > 0 and lines[p0 - 1].strip() == '':
                    p0 -= 1
                while p0 > 0 and lines[p0 - 1].strip() != '' and not lines[p0 - 1].lstrip().startswith('$ '):
                    p0 -= 1
                for _r in _ireps:
                    kinds.add('iamid:' + _r[-1])
                    for q in range(p0, i):
                        nl = re.sub(r"(\b[A-Za-z][A-Za-z-]* )(['\"])" + re.escape(str(_r[-2])) + r"\2", r"\g<1>\g<2>" + _r[-1] + r"\g<2>", lines[q])
                        nl = re.sub(r'(\b[A-Za-z][A-Za-z-]* )' + re.escape(str(_r[-2])) + r'\b', r'\g<1>' + _r[-1], nl)
                        # 値の直前で折り返した説明（"... on the service\n    'my-service', run:"、#1466 r2 の Codex P2）
                        if _linestart_ok(lines, q, p0, _r):
                            nl = re.sub(r"^(\s+)(['\"])" + re.escape(str(_r[-2])) + r"\2", r"\g<1>\g<2>" + _r[-1] + r"\g<2>", nl)
                            nl = re.sub(r'^(\s+)' + re.escape(str(_r[-2])) + r'\b', r'\g<1>' + _r[-1], nl)
                        lines[q] = nl
                # 完全修飾名（`projects/my-project/locations/...`）で対象を指す変更系の IAM の例は、名前の中のプロジェクトも PROJECT_ID にし、
                # 説明文に書かれた同じ完全修飾名もそろえる（#1272 r1: `--project` を足しても、位置引数の名前のプロジェクトが優先される）
                _fqr = [r for r in _ireps if r[0] == 'fq']
                if _fqr:
                    for q in range(p0, j + 1):
                        nl = _proj_sub(apply_id_replacements(lines[q], full, _fqr)) if q < i else _proj_sub(lines[q])
                        if nl != lines[q]:
                            lines[q] = nl
                            kinds.add('iampathproj')
            if not NARROW and not _names_project(_joined(lines, i, j)) and not _quote_blocks(lines, i, j):
                j = _insert_flag_lines(lines, i, j, '--project=PROJECT_ID')
            # IAM の例（add/remove-iam-policy-binding・get-iam-policy）も、短い ID で主リソースを指すなら SYNOPSIS が求める --region / --location を足す
            # （#1342 の Codex P2 の同型: dataproc の `get-iam-policy example-cluster-name-1`、metastore の `add-iam-policy-binding SERVICE_ID` 等。
            # IAM 以外の例は #1271 r1 から足していた）。narrow モード（他スキルへの反映）では足さない（narrow の 4 種類の書き換えに入っていない）
            if not NARROW and not _quote_blocks(lines, i, j):
                # Notes で、補った例と help がすでに属性フラグを持つ例を名指しするため、補う前のフラグを記録する（#1451 r1）
                _jc0 = _joined(lines, i, j)
                kinds.add('iamflags:' + (full or '') + '\t' + ' '.join(f for f in ('--location', '--region', '--zone')
                                                                     if re.search(r'(?<!\S)' + f + r'(?:=|\s)', _jc0)))
                for a in missing_resource_attrs(_jc0, full, syn, helptext):
                    a = _attr_val(a)
                    j = _insert_flag_lines(lines, i, j, a)
                    kinds.add('iamattr:' + a)
                    kinds.add('iamattrcmd:' + (full or '') + '\t' + a)
            if not NARROW and _block_mode(full) != 'norewrite' and _preflight(verb, full):
                j = _preflight_rewrite(lines, i, j, full, verb, syn, helptext, kinds)
            if not _proj0 and _names_project(_joined(lines, i, j)):
                kinds.add('project:' + k.group(1))
        elif NARROW or _block_mode(full) == 'norewrite':
            pass  # narrow モード・norewrite: IAM 以外の例は help のまま
        elif _mutating(verb, cmd):
            n, vals = _mutate_rewrite(cmd, verb, kinds, syn)
            # 既存リソースを指す固定の数値 ID（位置引数・ID を取るフラグ）は、SYNOPSIS / metavar の名前のプレースホルダーにする（#1268 r6）
            # help が値の途中（`.../models/\` の直後）で折り返した例は、結合すると `/ 123` になるため、ID の照合ではその空白を詰める
            reps = id_replacements(re.sub(r'/ (?=\d)', '/', cmd), full, verb, syn, helptext)
            num = bool(reps)
            if reps:
                # 折り返した例の値（'path'）も置き換えられるよう、例の行をまとめて当てる（数字を置き換えるだけで行数は変わらない）
                lines[i:j + 1] = apply_id_replacements('\n'.join(lines[i:j + 1]), full, reps).split('\n')
                for r in reps:
                    if '@' not in r[-1]:
                        kinds.add('idph:' + r[-1])
                        if re.fullmatch(_FIXED_NAME, str(r[-2])):
                            kinds.add('idname')
                        if r[0] == 'gflag':
                            kinds.add('idgeneric')
                            kinds.add('idgen:' + r[2])
                        if r[0] == 'kv':
                            kinds.add('idkv:' + r[1])
            if n != cmd or num:
                for q in range(i, j + 1):
                    lines[q] = _proj_sub(lines[q])
                # 例の直前の説明の段落にあるプロジェクト ID も揃える
                p0 = i
                while p0 > 0 and lines[p0 - 1].strip() == '':
                    p0 -= 1
                while p0 > 0 and lines[p0 - 1].strip() != '' and not lines[p0 - 1].lstrip().startswith('$ '):
                    p0 -= 1
                for q in range(p0, i):
                    for v in vals:
                        if f"'{v}'" in lines[q]:
                            lines[q] = lines[q].replace(f"'{v}'", "'PROJECT_ID'")
                            kinds.add('mutatedesc')
                        # 引用符の無い値（"under project example"）も揃える。#1268 では送信系と ID を置き換えた例だけだったが、#1269 r6 の Codex P2 で
                        # コマンドを PROJECT_ID にした変更系の例すべてに広げた（読み取り専用の例はこの分岐に来ないので説明文もそのまま）
                        # 「project named my-proj」「project called ...」も揃える（#1466 r2: apigee organizations provision）
                        # 「project ID my-project」「in my-project project」も揃える（2026-12 の gcp-networking 再生成のレビュー: network-security の
                        # intercept / mirroring の例、zone-management services enable）
                        nl = re.sub(r'\b(project (?:named |called |ID )?)' + re.escape(v) + r'\b', r'\1PROJECT_ID', lines[q])
                        nl = re.sub(r'\b(in )' + re.escape(v) + r'( project)\b', r'\1PROJECT_ID\2', nl)
                        # RST のバッククォートで囲んだ値（"for the project ``my-project`` using ..."）も揃える（#2194 のレビュー: datalineage config update）
                        nl = re.sub(r'\b(project (?:named |called )?)(`{1,2})' + re.escape(v) + r'\2', r'\1\2PROJECT_ID\2', nl)
                        # help が「project」と値の間で折り返した説明（"... under project\n    example in region ..."）
                        if q + 1 < i and re.search(r'\bproject(?: ID)?$', nl.rstrip()):
                            nx = re.sub(r'^(\s*)' + re.escape(v) + r'\b', r'\1PROJECT_ID', lines[q + 1])
                            if nx != lines[q + 1]:
                                lines[q + 1] = nx
                                kinds.add('mutatedesc')
                        if nl != lines[q]:
                            lines[q] = nl
                            kinds.add('mutatedesc')
                    # 説明文に書かれた同じ完全修飾名（"filestore instance\n    projects/my-project/locations/.../instances/my-filestore-instance"）も、
                    # 例と同じ名前にする（IAM・preflight の例と同じ規則。#1466 r2）
                    if any(f'projects/{v}/' in lines[q] for v in vals):
                        # reps は _proj_sub の前の例から取ったため、完全修飾名を先に置き換えてからプロジェクトを揃える
                        nl = _proj_sub(apply_id_replacements(lines[q], full, [r for r in reps if r[0] == 'fq']))
                        if nl != lines[q]:
                            lines[q] = nl
                            kinds.add('mutatedesc')
                    # 説明文の「an endpoint 123」「a model 456」も同じ名前にする（同じ値が別の名前に当たるときは揃えない）
                    lits = {}
                    _gen = {r[2] for r in reps if r[0] == 'gflag'}
                    for r in reps:
                        if '@' not in r[-1]:
                            lits.setdefault(r[-2], set()).add(r[-1])
                    for lit, names in lits.items():
                        if len(names) == 1:
                            # 汎用の名前（`version`）は説明文のふつうの語と同じ綴りになるので、引用符で囲んだ値（"the version 'version'"）だけを置き換える
                            nl = lines[q] if lit in _gen else re.sub(r'(\b[A-Za-z][A-Za-z-]* )' + lit + r'\b', r'\g<1>' + next(iter(names)), lines[q])
                            # 引用符で囲んだ値（"for client user 'my-user'"）も同じ名前にする（#1271 r8）
                            nl = re.sub(r"(\b[A-Za-z][A-Za-z-]* )(['\"])" + re.escape(lit) + r"\2", r"\g<1>\g<2>" + next(iter(names)) + r"\g<2>", nl)
                            if q > p0 and re.search(r'[A-Za-z]$', lines[q - 1].rstrip()) and lit not in _gen:
                                nl = re.sub(r'^(\s+)' + lit + r'\b', r'\g<1>' + next(iter(names)), nl)
                            # 折り返した行の先頭の引用符で囲んだ汎用の名前（"with the version\n    'version' and ..."）
                            if q > p0 and lit in _gen and re.search(r'[A-Za-z]$', lines[q - 1].rstrip()):
                                nl = re.sub(r"^(\s+)(['\"])" + re.escape(lit) + r"\2", r"\g<1>\g<2>" + next(iter(names)) + r"\g<2>", nl)
                            # 汎用でない名前の引用値が折り返しの行頭に来る説明（"... under run 'RUN_ID', process\n    'my-process' in location ..."、
                            # #2194 のレビュー: datalineage lineage-events delete）
                            elif q > p0 and lit not in _gen and re.search(r'[A-Za-z]$', lines[q - 1].rstrip()):
                                nl = re.sub(r"^(\s+)(['\"])" + re.escape(lit) + r"\2", r"\g<1>\g<2>" + next(iter(names)) + r"\g<2>", nl)
                            if nl != lines[q]:
                                lines[q] = nl
                                kinds.add('mutatedesc')
                if not _names_project(_joined(lines, i, j)) and not _quote_blocks(lines, i, j) and not _no_project_scope(_joined(lines, i, j), _SCOPE_CTX['full'], syn):
                    j = _insert_flag_lines(lines, i, j, '--project=PROJECT_ID')
            # 主リソースに要る --region / --location が無い例は、SYNOPSIS のプレースホルダーで足す（`--` の前。_insert_flag_lines）
            if not _quote_blocks(lines, i, j):
                for a in missing_resource_attrs(_joined(lines, i, j), full, syn, helptext):
                    a = _attr_val(a)
                    j = _insert_flag_lines(lines, i, j, a)
                    kinds.add('attr:' + a)
                if not NARROW:
                    for a in missing_required_flags(_joined(lines, i, j), full, syn):
                        j = _insert_flag_lines(lines, i, j, a)
                        kinds.add('reqflag:' + a)
        elif full and not _quote_blocks(lines, i, j):
            # 変更系の例があるグループの describe の例は、変更の前の確認に使えるよう PROJECT_ID と同じ ID にする（#1271 r8、ユーザー判断）。
            # それ以外の読み取り専用の例のプロジェクト（`--project=example` 等）は help のまま
            if _preflight(verb, full):
                j = _preflight_rewrite(lines, i, j, full, verb, syn, helptext, kinds)
            # 読み取り専用の例にも、短い ID と組み合わせて SYNOPSIS が求める --region / --location を足す（#1271 r1 の Codex P1）
            for a in missing_resource_attrs(_joined(lines, i, j), full, syn, helptext):
                a = _attr_val(a)
                j = _insert_flag_lines(lines, i, j, a)
                # 事前確認の例（PROJECT_ID にそろえた例）は、読み取り専用の例の「プロジェクトは help のまま」の Notes に入れない（#1271 r9）
                kinds.add(('pfattr:' if _preflight(verb, full) else 'rattr:') + a)
        _jc = _joined(lines, i, j)
        if pair and full and not NARROW and _jc.startswith(full) and not re.search(r'(?<!\S)projects/', _jc[len(full):]) and not _open_quote(lines, i, j):
            # "Or with flags" の例は、対の完全修飾名と同じプロジェクトを指定する（読み取り専用の例は help の値、変更系・事前確認の例は PROJECT_ID）
            _pm = re.search(r'(?<!\S)--project=(\S+)', _jc)
            if not _pm:
                j = _insert_flag_lines(lines, i, j, '--project=' + pair[0])
                kinds.add('pairproj')
            elif _pm.group(1) != pair[0]:
                for q in range(i, j + 1):
                    lines[q] = re.sub(r'(?<!\S)--project=' + re.escape(_pm.group(1)) + r'(?=\s|\\|$)', '--project=' + pair[0], lines[q])
                kinds.add('pairproj')
            _jc = _joined(lines, i, j)
        _rest = _jc[len(full):].split() if full and _jc.startswith(full) else []
        _fm = re.match(r"['\"]?projects/([^/\s]+)/locations/([^/\s]+)/", _rest[0]) if _rest else None
        prev_fq = (_fm.group(1), _fm.group(2)) if _fm else None
        i = j + 1
    out = '\n'.join(lines)
    # 例で ROLE_ID にしたロール ID は、例の説明文（「for the role of '...'」）でも ROLE_ID にする（#1265 r19 の Codex P1）
    for r in set(_rm.group(2) for _rm in ROLE_ARG.finditer(ex)):
        if r not in _known_roles():
            out = _role_tok(r).sub('ROLE_ID', out)
    # 例の説明文に出てくる同じアドレスも、例と揃えてプレースホルダーにする（EXAMPLES 節の中だけ。アドレス全体に一致したときだけ）
    for addr, ph in mails.items():
        out = re.sub(r'(?<![A-Za-z0-9._%+-])' + re.escape(addr) + r'(?![A-Za-z0-9_-]|\.[A-Za-z0-9])', lambda _m, _ph=ph: _ph, out)
    return out


# 実在のメールドメインのアドレス（予約済みの例示用ドメインと Google の公式窓口以外）。help の値例をそのまま使うと実アカウントの権限を変えたり送信したりし得る
# ドメインの後ろが区切り文字（英数字・`_`・`-` でも、`.` + 英数字でもない）のときだけ一致させる。右の境界が無いと、Dataplex の Aspect キー
# `ASPECT_TYPE@PATH`（`...some-aspect-type@Schema.column1`）の `Schema.column` をドメインとみなし `@example.com1` にしていた（#1334 の Codex P0）
EMAIL = re.compile(r'(?<![A-Za-z0-9._%+-])([A-Za-z0-9._%+-]+)@((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![A-Za-z0-9_-]|\.[A-Za-z0-9])')
DOMAIN_MEMBER = re.compile(r'\bdomain:((?:[A-Za-z0-9-]+\.)+[A-Za-z]{2,})(?![A-Za-z0-9_-]|\.[A-Za-z0-9])')


SA_PLACEHOLDER = 'SERVICE_ACCOUNT_NAME@PROJECT_ID.iam.gserviceaccount.com'
# `@google.com` の汎用の仮名（gcp-* の help・ガイドに実際に出るもの。公式窓口の feedback / support 等は含めない）
GENERIC_GOOGLE_LOCAL = {'example', 'example-user', 'person', 'people', 'someone', 'test', 'foo', 'user', 'bob', 'me',
                        'parent', 'child', 'group1', 'system'}


def _mail_fix(text, rmails):
    """実在ドメインのアドレスを、同じローカル部の `@example.com` に、`domain:<実在ドメイン>` を `domain:example.com` にする（rmails に元 → 置換後を記録）。"""
    def unsafe(d):
        d = d.lower()
        return not (SAFE_DOMAIN.search(d) or d == 'google.com' or d.endswith('.google.com'))

    def sub(m):
        # google.com は公式窓口（bqml-feedback@ 等）のため既定で残すが、`example@google.com` のような汎用の仮名は実在の Google の
        # アカウントを指し得る。例の値（--runtime-owner 等）に使うと第三者に権限を渡す要求になる（#1369 の Codex P0）ので、example.com に置き換える
        if m.group(2).lower() == 'google.com' and m.group(1).lower() in GENERIC_GOOGLE_LOCAL:
            new = m.group(1) + '@example.com'
            rmails.setdefault(m.group(0), new)
            return new
        if not unsafe(m.group(2)):
            return m.group(0)
        # narrow モードは help の折り返しを結合しないため、行末の `\` の直前で切れたアドレス（`...@example.iam.gserviceac\` + 改行）は
        # 一部しか見えていない。置き換えると別のアドレスになるので、help のまま残す
        if NARROW and re.match(r'[.\w-]*\\\n', m.string[m.end():m.end() + 40]):
            return m.group(0)
        # `serviceAccount:` の後ろは、通常のアドレスでなくサービスアカウントの識別子の形にする（#1265 r21 の Codex P1、ユーザー判断）
        sa = m.string[max(0, m.start() - len('serviceAccount:')):m.start()] == 'serviceAccount:'
        new = SA_PLACEHOLDER if sa else m.group(1) + '@example.com'
        rmails.setdefault(m.group(0), new)
        return new

    def dsub(m):
        if not unsafe(m.group(1)):
            return m.group(0)
        rmails.setdefault(m.group(0), 'domain:example.com')
        return 'domain:example.com'
    return DOMAIN_MEMBER.sub(dsub, EMAIL.sub(sub, text))


_ROLES = None
# gcp-* の IAM ページ（roles-permissions、2026-11-14 取得の 329 サービス）に無いが、roles-permissions の現行ページで実在を確認したロール。
# 例の ROLE_ID 置換から外し、Notes に確認した出典を書く（#1266 r2 の Codex P1: 公式の例の roles/agentregistry.viewer を ROLE_ID にしていた）。
# Agent Registry のページ（https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry）は 2026-11-26 に Markdown twin で取得し、
# admin / editor / viewer / user の 4 ロールを確認した。手書きページ agent-identity-registry/search-agents-and-tools.md も同ページを根拠にしている
_AR_ROLES_SRC = ('the IAM roles and permissions page for Agent Registry (https://docs.cloud.google.com/iam/docs/roles-permissions/agentregistry, '
                 'retrieved 2026-11-26)')
VERIFIED_ROLES = {
    'roles/agentregistry.admin': ('Agent Registry API Admin', _AR_ROLES_SRC),
    'roles/agentregistry.editor': ('Agent Registry API Editor', _AR_ROLES_SRC),
    'roles/agentregistry.viewer': ('Agent Registry API Viewer', _AR_ROLES_SRC + '; the Agent Registry skill management guide also names the '
                                   'Agent Registry API Viewer role "so a principal can view, search, and download the skill" '
                                   '(https://docs.cloud.google.com/agent-registry/manage-skills, quoted in `agent-identity-registry/search-agents-and-tools.md` '
                                   'in this skill)'),
    'roles/agentregistry.user': ('Agent Registry User', _AR_ROLES_SRC),
}


def _known_roles():
    """gcp-* スキル（収録済みと生成途中の out ツリー）の IAM ページに載っている事前定義ロール ID の集合。"""
    global _ROLES
    if _ROLES is None:
        import glob as _g
        _ROLES = set()
        # cwd に依存しないよう、本ファイルの場所（<repo>/_/tools/gcp）を基準にする。cwd 相対だと、リポジトリの外から
        # 実行したとき両方の glob が 0 件になり、実在するロールまで `ROLE_ID` に置き換わる（gcp-data-pipelines の生成で発生）
        import os as _os
        _here = _os.path.dirname(_os.path.abspath(__file__))
        _repo = _os.path.normpath(_os.path.join(_here, '..', '..', '..'))
        for f in _g.glob(_os.path.join(_repo, 'skills', 'gcp-*', 'references', 'iam', '*.md')) + _g.glob(_os.path.join(_here, 'out', 'gcp-*', 'references', 'iam', '*.md')):
            _ROLES.update(re.findall(r'^#+ .*?`(roles/[A-Za-z0-9_.]+)`', open(f, encoding='utf-8').read(), re.M))
        _ROLES.update(VERIFIED_ROLES)
    return _ROLES


def _render_run(c, orig):
    """runnable form の 1 コマンドを描画する。変えていないコマンドは既存の表記を保ち、`> FILE` のリダイレクトは render の外で付ける。"""
    if c in orig:
        return orig[c]
    m = re.match(r'(.*) > (\S+)$', c)
    if m:
        return render(m.group(1)) + ' > ' + m.group(2)
    return render(c)


# set-iam-policy の例を外したあとも runnable form が残るページの、外した例に触れる Notes の行（ファイル名 → [(旧, 新)]。新が空なら行ごと外す）
_RO = '- Corrected from the official docs (runnable form only; the help text above is verbatim): '
_SETIAM_STALE = {
    'tasks-queues-1.md': [(
        _RO + 'the `get-iam-policy` and `set-iam-policy` examples pass only `my-queue` (and the policy file); the queue resource of these IAM commands '
        'takes its location from a fully specified name or `--location` (no property sets it), and gcloud 593.0.0 fails with "Error parsing [queue]" '
        'without it, so the runnable forms add `--location=us-central1`.',
        _RO + 'the `get-iam-policy` example passes only `my-queue`; the queue resource of this IAM command '
        'takes its location from a fully specified name or `--location` (no property sets it), and gcloud 593.0.0 fails with "Error parsing [queue]" '
        'without it, so the runnable form adds `--location=us-central1`.')],
    'beyondcorp-security-gateways-applications-1.md': [(
        _RO + 'the `get-iam-policy` and `set-iam-policy` example omits `--security-gateway`',
        _RO + 'the `get-iam-policy` example omits `--security-gateway`')],
    'iap-tcp-dest-groups.md': [(
        _RO + "the `set-iam-policy` example writes `--dest-group=='my-group'` with a doubled `=`, while the other examples on this page write "
        "`--dest-group='my-group'`; the runnable form uses the single `=`.\n", '')],
}


_UPD_LOCATORS = {'--project', '--location', '--region', '--zone', '--format', '--quiet', '--async', '--verbosity'}


def _update_nofield_fix(body, full):
    """`update` / `patch` の help の例で、更新するフィールドを 1 つも渡さないもの（対象を名指す位置引数・`--project` / `--location`・リソースの属性の
    代わりのフラグだけの例）に、SYNOPSIS の最初の単一値の更新フラグを足す（#1453 r1 の Codex P1 の同型: apihub apis update の
    `--api=my-api --project=... --location=...`）。足せる更新フラグが無ければ、例とその説明の段落を外す（labels の例の規則と同じ）。
    (新しい本文, [(コマンド, 足したフラグ（外したときは ''）)]) を返す。コマンド名だけの例は synopsis_complete の規則が先に補う。"""
    if NARROW or full.split()[-1] not in ('update', 'patch'):
        return body, []
    ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
    syn = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
    if not ex or not syn:
        return body, []
    t = ' '.join(syn.group(1).split())
    t = t[len(full):] if t.startswith(full) else t
    lines, out, i = ex.group(1).split('\n'), [], 0
    while i < len(lines):
        st = lines[i].strip()
        if st == '$ ' + full or st.startswith('$ ' + full + ' '):
            j = i
            while lines[j].rstrip().endswith('\\') and j + 1 < len(lines):
                j += 1
            cmd = ' '.join(ln.strip().rstrip('\\').strip() for ln in lines[i:j + 1])[2 + len(full):]
            flags = re.findall(r'(?<![\w-])(--[a-z][a-z0-9-]*)', cmd)
            # 位置引数が 2 つ以上ある例（`trace sinks update SINK_NAME DESTINATION`）は、2 つ目以降の位置引数が更新する値なので、更新するフィールドを渡している
            _pos, _pv = [], ''
            for _t in tokens(cmd):
                if _t.startswith('-'):
                    _pv = _t if '=' not in _t else ''
                    continue
                if not _pv:
                    _pos.append(_t)
                _pv = ''
            if len(_pos) >= 2:
                i = j + 1
                continue
            if (flags or _names_org(full + cmd)) and all(f in _UPD_LOCATORS or f in _NOT_UPDATE_FIELD or _is_fallback_flag(body, f) for f in flags):
                u, _uc = _update_pick(t, body)
                if u:
                    lines[j] = lines[j].rstrip() + ' ' + u
                    out.append((full, u))
                else:
                    p0 = i
                    while p0 > 0 and lines[p0 - 1].strip() == '':
                        p0 -= 1
                    while p0 > 0 and lines[p0 - 1].strip() != '':
                        p0 -= 1
                    q = j + 1
                    while q < len(lines) and lines[q].strip() == '' and q < len(lines) - 1:
                        q += 1
                    del lines[p0:q]
                    out.append((full, ''))
                    i = p0
                    continue
            i = j + 1
            continue
        i += 1
    if not out:
        return body, []
    return body[:ex.start(1)] + '\n'.join(lines) + body[ex.end(1):], out


def iam_note(path, check=False):
    """GA の help の EXAMPLES にある IAM 変更例（add/remove-iam-policy-binding・set-iam-policy）を、help の本文の中で書き換える（冪等）。
    `--project` も完全修飾名も無い例には `--project=PROJECT_ID` を足し、予約済みドメイン以外の principal はプレースホルダーにする。
    コピーしてそのまま実行すると core/project の別プロジェクトや第三者のアカウントの IAM を変えてしまうため（Codex P0、#1265）。
    書き換えた text フェンスの直前に Adapted 行を置き、原文との差分は Notes の Corrected 行に書く。
    既に runnable form（MARK）がある GA ブロックは、その中の IAM コマンドも同じく書き換える。"""
    s = open(path).read()
    mails, kinds, rmails = {}, set(), {}
    hnotes = []  # HELP_TEXT_FIXES の 4 要素目（Notes の Corrected 行）。MARK のあるページは process() が WARN を書かないため、ここから出す
    out, pos = [], 0
    # alpha / beta のブロックにも、GA の無いコマンドでは add_preview_examples.py が EXAMPLES を足すため、同じ書き換えを当てる
    for m in ANY_BLOCK.finditer(s):
        out.append(s[pos:m.start()])
        block, body = m.group(0), m.group(2)
        ex = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        nb = body
        _REMOVED_SET.clear()
        bk = set()  # このブロックで行った書き換えの種類（Adapted 行はブロックごとに書くため、ページ全体の kinds と分ける）
        if ex:
            syn = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
            exj = ex.group(1)
            if not NARROW:
                # `$ gcloud` の行の途中にある `\` + 空白（`associations \        create ...`）は、help の折り返しで改行が失われたもの。
                # そのままでは `\` が空白をエスケープし、次の語が同じ行に残る（2026-12 の gcp-networking 再生成のレビュー）。`\` の後で改行し、
                # 続きを `$` の位置 + 4 の字下げで次の行に置く（`$ gcloud` で始まる行だけ。scc remediation-intents の `{command} ... \` の散文は対象外）
                exj, _nbs = _split_midline_bs(exj)
                if _nbs:
                    bk.add('bssplit')
            exj, joined = (exj, False) if NARROW else _join_midtoken(exj)
            if joined:
                bk.add('midjoin')
            exj, _jj = (exj, False) if NARROW else _join_json_strings(exj)
            if _jj:
                bk.add('jsonjoin')
            # help が例の `$ gcloud ...` を前の文と同じ行に置く書式（"... run:        $ gcloud ..."）は、行頭の `$ gcloud` だけを例とみなす
            # _adapt_examples() の規則（set-iam-policy の除去・--project・SYNOPSIS が求める --location 等）から漏れる。独立した行に分けてから当てる
            # （#1344 の Bugbot / Codex P1: data-fusion set-iam-policy の 2 つ目の例が残った。#1342 では composer の 3 ページをページ別に分けていた）
            if not NARROW:
                for _mm in MIDLINE_EX.finditer(exj):
                    bk.add('midsplit:' + m.group(1) + '\t' + _mm.group(2) + '\t' + _mm.group(3))
                exj = MIDLINE_EX.sub(lambda _mm: _mm.group(1) + _mm.group(2) + '\n\n        ' + _mm.group(4), exj)
                if MIDLINE_YAML.search(exj):
                    bk.add('yamlsplit')
                    exj = MIDLINE_YAML.sub(lambda _mm: _mm.group(1) + '\n\n' + ' ' * len(_mm.group(2)) + _mm.group(3), exj)
                exj, _ns = _split_see(exj)
                if _ns:
                    bk.add('seesplit')
                exj, _nor = _split_or_prose(exj)
                if _nor:
                    bk.add('orsplit:' + m.group(1))
            else:
                # narrow モードでも、前の文と同じ行にある set-iam-policy の例だけは独立した行に分け、規則 3（例の除去）を当てる
                # （gcp-data-pipelines の反映で見つかった、gcp-knowledge-catalog の dataplex-glossaries-set-iam-policy.md に残っていた例）。
                # 例ごと外すので、行を分けたことは Adapted 行・Notes に書かない（同じスキルの他の set-iam-policy ページと同じ表記になる）。
                # それ以外の例（41 ページ 69 行）は narrow では分けない（次回の全再生成で既定モードが分ける）
                exj = MIDLINE_EX.sub(lambda _mm: (_mm.group(1) + _mm.group(2) + '\n\n        ' + _mm.group(4))
                                     if re.match(r'[a-z0-9-]+(?: [a-z0-9-]+)*? set-iam-policy(?=[ \\\n]|$)', _mm.string[_mm.end():]) else _mm.group(0), exj)
            # 例の中のリソース名の書式の誤り（`project/...`）は、ほかの規則（PROJECT_ID・固定名のプレースホルダー）より先に直す（#1272 r1 の Codex P1）
            for _rx, _rp in ([] if NARROW else EX_PRE_FIXES.get(path.rsplit('/', 1)[-1], [])):
                _nx = re.sub(_rx, _rp, exj)
                if _nx != exj:
                    exj = _nx
                    bk.add('prefix')
            nb = body[:ex.start(1)] + _adapt_examples(exj, mails, bk, _eff_verb(m.group(1)),
                                                      full=m.group(1), syn=syn.group(1) if syn else '', helptext=body) + body[ex.end(1):]
        # 同じブロックの例で `--organization=1234` を ORGANIZATION_ID にしたときは、別の例（「OR」の後の完全修飾名
        # `organizations/1234/locations/...`）の同じ組織 ID もそろえる（2026-12 の gcp-networking 再生成のレビュー: firewall-endpoints の delete / describe）
        if ex and not NARROW:
            _exn = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', nb, re.S | re.M)
            if _exn and '--organization=ORGANIZATION_ID' in _exn.group(1):
                _seg = _exn.group(1)
                for _ov in sorted(set(re.findall(r'--organization=(\d+)\b', ex.group(1)))):
                    if f'--organization={_ov}' not in _seg:
                        _seg = re.sub(r'(?<![\w/.-])organizations/' + _ov + r'(?=/)', 'organizations/ORGANIZATION_ID', _seg)
                if _seg != _exn.group(1):
                    nb = nb[:_exn.start(1)] + _seg + nb[_exn.end(1):]
                    if not any(x.endswith(':ORGANIZATION_ID') for x in bk if x.startswith(('idph:', 'pfid:'))):
                        bk.add('idph:ORGANIZATION_ID')
        if _mutating(_eff_verb(m.group(1)), m.group(1) + ' --x') and not NARROW:
            nb, dfq = _desc_fq(nb)
            for fl, phs in dfq:
                bk.add('descfq:' + fl + '\t' + ', '.join(dict.fromkeys(phs)))
        kinds |= bk
        # EXAMPLES の外（フラグの説明など）に残る実在ドメインのアドレスも予約ドメインにする（#1265 の Codex P1: `--member` の説明の値例）
        nb = _mail_fix(nb, rmails)
        hf = []
        for fx in ([] if NARROW else HELP_TEXT_FIXES.get(path.rsplit('/', 1)[-1], [])):
            old, new, part = fx[:3]
            if old in nb:
                # EXAMPLES の外（フラグの説明）を直したときだけ、Notes の verbatim 行の例外を「examples and flag descriptions」にする
                # 例の判定は書き換え後の EXAMPLES で行う（`--project=PROJECT_ID` 等、_adapt_examples の後の文字列を old に書く訂正がある。#1453 r1）
                _exn = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', nb, re.S | re.M)
                kinds.add('helpfix_ex' if (ex and old in ex.group(1) and old not in body.replace(ex.group(1), ''))
                          or (_exn and old in _exn.group(1) and old not in nb.replace(_exn.group(1), '')) else 'helpfix')
                # NAME 行（コマンドの要約）を直したページは、verbatim 行の例外にも NAME 行を含める（#1269 r8: operations describe 等）
                nmsec = re.search(r'^NAME\n(.*?)\n\n', body, re.S | re.M)
                if nmsec and old in nmsec.group(0):
                    kinds.add('helpfix_name')
                nb = nb.replace(old, new)
                if part:  # 同じ訂正を複数の文字列に当てるときは、Adapted 行の説明を最初の 1 つにだけ書く
                    hf.append(part)
                if len(fx) > 3:
                    hnotes.append(fx[3])
                if len(fx) > 4:  # 5 要素目: ページの kinds に足す種類（例: 'mutate:import' で Notes の --project の Corrected 行に動詞を載せる）
                    kinds.update(fx[4])
        nb, _unf = _update_nofield_fix(nb, m.group(1))
        for _c, _u in _unf:
            kinds.add('helpfix_ex')
            if _u:
                hf.append(f'the `{_c.split()[-1]}` example adds a field to change (`{_u}`) (Notes)')
                hnotes.append(f'Corrected from the official docs (update example): the `{_c}` example in `gcloud help` names no field to change (it passes '
                              'only the resource to change and its location); the example here adds `' + _u + '`, the first update flag in the SYNOPSIS '
                              'that takes a single value, and its description says which field it changes. Use the update flags on this page for other '
                              'fields')
            else:
                hf.append(f'the `{_c.split()[-1]}` example is removed (Notes)')
                hnotes.append(f'Removed from the official examples: the `{_c}` example in `gcloud help` names no field to change, and its SYNOPSIS has no '
                              'update flag that takes a single value to use as a placeholder; see the update flags on this page')
        if not NARROW:
            nb, _np = _prop_sentences(nb)
            if _np:
                bk.update(('propsent', 'mutatedesc'))
                kinds.update(('propsent', 'helpfix_ex'))
                hnotes.append(PROP_NOTE)
        # labels のフラグ説明にある gcloud 共通の例（`$ gcloud ... update --clear-labels`）にも、SYNOPSIS の必須部分と対象プロジェクトを足す
        cl = _clear_labels_fix(nb, m.group(1))
        if cl and cl[0] == 'drop':
            nb = cl[1]
            bk.add('labeldrop:' + ' '.join(cl[2]) + '\t' + str(cl[3]) + '\t' + cl[4])
            kinds.add('labeldrop:' + m.group(1) + '\t' + ' '.join(cl[2]) + '\t' + str(cl[3]) + '\t' + cl[4])
            kinds.add('helpfix')
            cl = None
        if cl:
            nb = cl[0]
            bk.add('clearlabels:' + cl[1] + '\t' + str(cl[2]) + '\t' + str(cl[3]))
            kinds.add('clearlabels:' + m.group(1) + '\t' + cl[1] + '\t' + str(cl[2]) + '\t' + str(cl[3]))
            kinds.add('helpfix')
        if nb != body:
            if m.group(1).startswith(('gcloud alpha ', 'gcloud beta ')):
                kinds.add('prevadapt')  # add_preview_examples.py が足した alpha / beta の EXAMPLES を書き換えた
            head = f'### {m.group(1)}\n\n'
            # Adapted 行には、このブロックで実際に行った書き換えだけを書く
            did, parts = [], []
            if any(x.startswith('project:') for x in bk):
                did.append('name the target project (`--project=PROJECT_ID`)')
            if any(nb.count(ph) > body.count(ph) for ph in PLACEHOLDER.values()):
                did.append('use placeholders for principals on real email domains')
            if nb.count('ROLE_ID') > body.count('ROLE_ID'):
                did.append('use the `ROLE_ID` placeholder, also in their descriptions, for role IDs that are not in the IAM roles reference (Notes)')
            if 'iampathproj' in bk:
                did.append('name the target project with `PROJECT_ID` inside the full resource names (`projects/PROJECT_ID/...`)')
            _iid = sorted({x[6:] for x in bk if x.startswith('iamid:')})
            if _iid:
                did.append('name the existing resources with placeholders (`' + '`, `'.join(_iid) + '`), also in their descriptions')
            _ia = sorted({x[8:] for x in bk if x.startswith('iamattr:')})
            if _ia:
                did.append('add `' + '`, `'.join(_ia) + '`, which the SYNOPSIS requires with the short ID (Notes)')
            if did:
                parts.append('the IAM policy examples ' + (', '.join(did[:-1]) + ' and ' + did[-1] if len(did) > 1 else did[0]))
            if nb.count('set-iam-policy') < body.count('set-iam-policy'):
                # 2 つ以上外したとき（data-fusion の namespace の例、#1344 r1）は複数形にする
                parts.append('the `set-iam-policy` example' + ('s are' if len(_REMOVED_SET) > 1 else ' is') + ' removed because '
                             + ('they replace' if len(_REMOVED_SET) > 1 else 'it replaces') + ' the whole IAM policy')
            for x, _nd, _nl in sorted(x[12:].split('\t') for x in bk if x.startswith('clearlabels:')):
                _what = ('the arguments that the SYNOPSIS requires' + ('' if NARROW or '--project=' not in x else ' and the target project')
                         + (' and the parent resource flag that a short resource ID needs'
                            if any(x.endswith(' ' + v) or (' ' + v + ' ') in x for v in CLEAR_LABELS_PARENT.values()) else ''))
                if _nl == '0':
                    parts.append(f'the `--clear-labels` examples in the flag descriptions add {_what} (`{x}`)')
                else:
                    # 補っていない例が残るときは、補った例（`$ <command> --clear-labels` を 1 行で書いた例）だけを説明する
                    _one = _nd == '1'
                    parts.append(f'the `--clear-labels` example{"" if _one else "s"} in the flag descriptions that `gcloud help` writes on one line with '
                                 f'the command add{"s" if _one else ""} {_what} (`{x}`); the other `--clear-labels` example'
                                 f'{" is" if _nl == "1" else "s are"} left verbatim (Notes)')
            for x in sorted(x[10:] for x in bk if x.startswith('labeldrop:')):
                _fl, _nd, _grp = x.split('\t')
                parts.append(f'the `--clear-labels` example{"" if _nd == "1" else "s"} in the flag descriptions {"is" if _nd == "1" else "are"} removed, because '
                             f'the SYNOPSIS also requires `{_grp}`, which changes more than the labels (Notes)')
            for x in sorted(x[9:] for x in bk if x.startswith('synopsis:')):
                parts.append(synopsis_part(*_syn_item(x)))
            dv = sorted(x[7:] for x in bk if x.startswith('mutate:'))
            if dv:
                sp = sorted(x[5:] for x in bk if x.startswith('idph:') and x[5:] != 'PROJECT_ID')  # `PROJECT_ID` は直前の「target project」で書いているため重ねない
                sa = sorted(x[5:] for x in bk if x.startswith('attr:'))
                # noproj の区分（block_modes.json）では `--project` を足さないため、「target project」を書くのは例に `--project=PROJECT_ID` があるときだけにする
                # （2026-12 の gcp-networking 再生成のレビュー: Adapted 行が PROJECT_ID を宣言するのに例にプロジェクト指定が無い）
                _exs = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', nb, re.S | re.M)
                _tp = bool(re.search(r'\bPROJECT_ID\b', _exs.group(1) if _exs else nb))
                _sp = sorted(x[5:] for x in bk if x.startswith('idph:') and (x[5:] != 'PROJECT_ID' or not _tp))
                _nm = (('the target project with the `PROJECT_ID` placeholder' + (' and ' if _sp else '') if _tp else '')
                       + ('the existing resources with placeholders (`' + '`, `'.join(_sp) + '`)' if _sp else ''))
                if _nm or sa:
                    parts.append('the `' + '` / `'.join(dict.fromkeys(dv)) + '` example ' + ('names ' + _nm if _nm else '')
                                 + ((', and adds `' if _nm else 'adds `') + '`, `'.join(sa) + '`, which the SYNOPSIS requires' if sa else '')
                                 + (', also in its description' if 'mutatedesc' in bk and _nm else ''))
            elif any(x.startswith('attr:') for x in bk):
                parts.append('the `' + m.group(1).split()[-1] + '` example adds `' + '`, `'.join(sorted(x[5:] for x in bk if x.startswith('attr:')))
                             + '`, which the SYNOPSIS requires' + (', also in its description' if 'propsent' in bk else ''))
            elif 'propsent' in bk:
                parts.append('the description of the `' + m.group(1).split()[-1] + '` example names the --project / --location flags that the example passes (Notes)')
            if any(x.startswith('reqflag:') for x in bk):
                parts.append('the `' + m.group(1).split()[-1] + '` example adds the flags that the SYNOPSIS requires as its placeholders (`'
                             + '`, `'.join(sorted(x[8:] for x in bk if x.startswith('reqflag:'))) + '`)')
            if not dv and any(x.startswith('idph:') for x in bk):
                # 例が完全修飾名（`projects/p1/locations/...`）で対象のプロジェクトを自分で決めているときは、`--project` を足さず（mutate: が付かず）
                # 既存リソースの名前だけをプレースホルダーにする。Adapted 行が空（`in this help text, ;`）にならないよう、その書き換えを書く（#2175）
                parts.append('the `' + m.group(1).split()[-1] + '` example names the existing resources with placeholders (`'
                             + '`, `'.join(sorted({x[5:] for x in bk if x.startswith('idph:')})) + '`)'
                             + (', also in its description' if 'mutatedesc' in bk else ''))
            if any(x.startswith('preflight:') for x in bk):
                _pfi = sorted({x[5:] for x in bk if x.startswith('pfid:')})
                _exs = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', nb, re.S | re.M)
                _tp = bool(re.search(r'\bPROJECT_ID\b', _exs.group(1) if _exs else nb))
                parts.append('the `' + m.group(1).split()[-1] + '` example names ' + ('the target project with the `PROJECT_ID` placeholder' + (' and ' if _pfi else '') if _tp else '')
                             + ('the existing resources with placeholders (`' + '`, `'.join(_pfi) + '`)' if _pfi else '')
                             + (', and adds `' + '`, `'.join(sorted({x[7:] for x in bk if x.startswith('pfattr:')})) + '`, which the SYNOPSIS requires with the short ID'
                                if any(x.startswith('pfattr:') for x in bk) else '')
                             + ', for checking a resource before a change (give it the same project, location and ID as the change; Notes)')
            if 'pairproj' in bk and not any(x.startswith('rattr:') for x in bk):
                parts.append('the "Or with flags" example names the same project as the full resource name of the example before it (Notes)')
            if any(x.startswith('rattr:') for x in bk):
                parts.append('the `' + m.group(1).split()[-1] + '` example adds `' + '`, `'.join(sorted({x[6:] for x in bk if x.startswith('rattr:')}))
                             + '`, which the SYNOPSIS requires with the short ID'
                             + (', and `--project` (the region and project of the full resource name before it' if 'pairproj' in bk else ' (the project is left as the help gives it')
                             + ') (Notes)')
            if nb.count(API_KEY_FILE) > body.count(API_KEY_FILE):
                parts.append('the example reads the API key from a flags file (`' + API_KEY_FILE + '`) instead of the command line')
            if any(v in nb and k in body for k, v in rmails.items()):
                parts.append(('the other' if did else 'the') + ' email addresses and domains on real email domains use the reserved `example.com` domain')
            for x in sorted(x[7:] for x in bk if x.startswith('descfq:')):
                fl, phs = x.split('\t')
                parts.append(f'the example in the `{fl}` description names the project and the existing resources with placeholders (`'
                             + '`, `'.join(phs.split(', ')) + '`)')
            if 'prefix' in bk:
                parts.append(EX_PRE_PART.get(path.rsplit('/', 1)[-1], 'the resource names in the examples are corrected (Notes)'))
            _msp = [x[9:].split('\t') for x in bk if x.startswith('midsplit:')]
            if _msp:
                parts.append(f'the example starts on its own line instead of after "{_msp[0][1]}" (Notes)' if len(_msp) == 1 else
                             'the examples start on their own lines instead of after the sentences before them (Notes)')
            if any(x.startswith('orsplit:') for x in bk):
                parts.append('the example sentences and commands are separated onto their own lines (the alternatives are separated by a line `OR`, and no prose stays on a command line)')
            if 'yamlsplit' in bk:
                parts.append('the YAML example starts on its own line after its heading (Notes)')
            if 'seesplit' in bk:
                parts.append('the closing "See ..." sentence is a separate paragraph, not a continuation of the command (Notes)')
            if 'bssplit' in bk:
                parts.append('example lines that `gcloud help` writes with a backslash followed by spaces in the middle of the line are split after the backslash (Notes)')
            if 'midjoin' in bk:
                parts.append('example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes)')
            if 'jsonjoin' in bk:
                parts.append('the line breaks and indentation that `gcloud help` puts inside JSON strings of single-quoted values are written as one space '
                             '(Notes)')
            _mgf = sorted(x[10:] for x in bk if x.startswith('mergeflag:'))
            if _mgf:
                parts.append('the example that repeats ' + ' / '.join(f'`{x}`' for x in _mgf) + ' passes the values in one flag, in the form of the SYNOPSIS (Notes)')
            parts += hf
            if not parts:
                # 書き換えの種類が上のどの説明にも当たらないときは、空の Adapted 行（`in this help text, ;`）を出さず警告する（#2175 の 8 件）
                print(f'WARNING: {path}: {m.group(1)}: the example was changed but no Adapted description matches (kinds: {sorted(bk)})', file=sys.stderr)
                parts.append('the example values are adapted (Notes)')
            # 例が 1 つも残らない EXAMPLES 節は見出しごと外す
            nb = re.sub(r'(?m)^EXAMPLES\n\s*(?=^[A-Z][A-Z /-]+\n|\Z)', '', nb).rstrip('\n')
            block = (head + 'Adapted (not in the official docs): in this help text, ' + '; '.join(parts)
                     + '; the rest of the help text is verbatim (see Notes).\n\n' + '```text\n' + nb + '\n```\n')
            if _REMOVED_SET and not _has_get_iam(s, m.group(1)):
                _REMOVED_SET.clear()  # get-iam-policy の無いグループには読み取りの例を置かない
            if _REMOVED_SET and not RUN_AFTER.match(s, m.end()) and not NARROW:
                # 例が消えたページにもコード例を残す（読み取りだけで、ポリシーは変えない）
                _pl = len(_REMOVED_SET) > 1
                block += ('\nAdapted (not in the official docs): ' + ('read-only examples in place of the removed `set-iam-policy` examples; they show'
                          if _pl else 'read-only example in place of the removed `set-iam-policy` example; it shows') + ' the current '
                          'IAM policy of the same resource and change' + ('' if _pl else 's') + ' nothing (see Notes).\n\n```bash\n'
                          + '\n\n'.join(render(_readonly_get_pf(c, m.group(1), syn.group(1) if syn else '', body, kinds, _page_get_syn(s, m.group(1)))) for c in _REMOVED_SET) + '\n```\n')
                kinds.add('readonly')
        cau = None if NARROW else (BLOCK_CAUTION.get((path.rsplit('/', 1)[-1], m.group(1))) or PAGE_CAUTION.get(path.rsplit('/', 1)[-1]))
        # get-iam-policy の DESCRIPTION の "The "etag" field should be removed to be used as set-iam-policy input"（#1351 の Codex P0）。
        # help 本文は verbatim のまま（set-iam-policy は例を外し、全置換の手順は公式ガイドに任せる #1265 / #1344 の方針）、直前に Caution を置く
        if not NARROW and ETAG_RM.search(' '.join(body.split())):
            cau = ((cau + '\n\n') if cau else '') + ETAG_CAUTION
            kinds.add('etagrm:' + m.group(1))
        if cau and cau not in block:
            # help の直前（Adapted 行があればその後）に、このまま実行しない理由を置く（#1267 の Codex P1: 未クォートの `>`）
            k = block.index('```text\n')
            block = block[:k] + cau + '\n\n' + block[k:]
        out.append(block)
        pos = m.end()
        run = RUN_AFTER.match(s, pos)
        if run:
            raw = run.group(1).split('\n\n')
            cmds = [re.sub(r' \\\n {4}', ' ', c) for c in raw]
            new = []
            for c in cmds:
                if c.startswith('gcloud') and ' set-iam-policy ' in c + ' ':
                    kinds.add('removed:set-iam-policy')
                    kinds.add('runsetiam')  # runnable form からも外した（Notes の runnable form の行を後で整理する）
                    continue
                local = {}
                r = _iam_rewrite(c, local, kinds)
                _vb = _eff_verb(m.group(1))
                if NARROW:
                    pass  # narrow モード: principal・ロール ID（_iam_rewrite）とメールアドレス（_mail_fix）だけを当てる
                elif (r := _mutate_rewrite(r, _vb, kinds)[0]) and _mutating(_vb, r):
                    _sy = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
                    # FILE_FIXES が GA のコマンドを alpha / beta に替えた runnable form（`gcloud alpha edge-cloud networking subnets create ...`）も、
                    # GA の完全名（m.group(1)）の置き換えを当てる（接頭辞が合わないと `--vlan-id=100` のような数値が残る）
                    _fr = m.group(1)
                    _mt = re.match(r'gcloud (alpha|beta) ', r)
                    if _mt and not r.startswith(_fr) and r.startswith('gcloud ' + _mt.group(1) + ' ' + _fr[len('gcloud '):]):
                        _fr = 'gcloud ' + _mt.group(1) + ' ' + _fr[len('gcloud '):]
                    _reps = id_replacements(r, _fr, _vb, _sy.group(1) if _sy else '', body)
                    if _reps:
                        r = apply_id_replacements(r, _fr, _reps)
                        for _r in _reps:
                            if '@' not in _r[-1]:
                                kinds.add('idph:' + _r[-1])
                                if re.fullmatch(_FIXED_NAME, str(_r[-2])):
                                    kinds.add('idname')
                                if _r[0] == 'gflag':
                                    kinds.add('idgeneric')
                                    kinds.add('idgen:' + _r[2])
                                if _r[0] == 'kv':
                                    kinds.add('idkv:' + _r[1])
                    for _a in missing_resource_attrs(r, m.group(1), _sy.group(1) if _sy else '', body):
                        r = _add_flag(r, _a)
                        kinds.add('attr:' + _a)
                elif r.startswith('gcloud'):
                    _sy = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
                    if _preflight(_vb, m.group(1)):
                        r0 = r
                        r = _proj_sub(r)
                        if not _names_project(r):
                            r = _add_flag(r, '--project=PROJECT_ID')
                        _reps = id_replacements(r, m.group(1), _vb, _sy.group(1) if _sy else '', body)
                        if _reps:
                            r = apply_id_replacements(r, m.group(1), _reps)
                        if r != r0:
                            kinds.add('preflight:' + _vb)
                            if re.search(r'--project=PROJECT_ID\b|projects/PROJECT_ID/', r):
                                kinds.add('pfproj')
                            for _r in _reps:
                                if _r[0] != 'desc' and '@' not in _r[-1]:
                                    kinds.add('pfid:' + _r[-1])
                    for _a in missing_resource_attrs(r, m.group(1), _sy.group(1) if _sy else '', body):
                        r = _add_flag(r, _a)
                        kinds.add(('pfattr:' if _preflight(_vb, m.group(1)) else 'rattr:') + _a)
                for addr, ph in local.items():
                    mails.setdefault(addr, ph)
                if API_KEY.search(r) and not NARROW:
                    r = API_KEY.sub(API_KEY_FILE, r)
                    kinds.add('apikey')
                r = _mail_fix(r, rmails)
                # help 本文に当てた訂正（HELP_TEXT_FIXES）は runnable form にも当てる。片方だけ直すと同じ例が 2 通りになる（#1266 の Codex P1）
                for fx in ([] if NARROW else HELP_TEXT_FIXES.get(path.rsplit('/', 1)[-1], [])):
                    # runnable form は 1 行に結合済みなので、訂正の old / new が `\\` + 改行 + 字下げを含む（複数行の例）ときは、同じ結合をした形でも当てる
                    # （#2171: `list \\ --format=...` に `--network-policy` / `--location` を足す訂正が runnable form に当たらなかった）
                    _o, _n = fx[0], fx[1]
                    if _o not in r and '\\\n' in _o:
                        _o, _n = (re.sub(r' ?\\\n\s*', ' ', x) for x in (_o, _n))
                    if _o in r:
                        r = r.replace(_o, _n)
                        kinds.add('helpfix_ex')
                        if len(fx) > 3:
                            hnotes.append(fx[3])
                new.append(r)
            # help の例そのものを書き換えた結果（行の結合・プレースホルダー等）、runnable form がすべて help の例と同じになった節は外す
            # （#1271 r18 の Codex P2: 別の実行用の例があると案内する Notes の定型文が、重複した節を指していた）
            _hb = re.search(r'```text\n(.*?)\n```', block, re.S)
            _hx = re.search(r'^EXAMPLES\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', _hb.group(1), re.S | re.M) if _hb else None
            _hc = ({' '.join(c.split()) for c, _ in parse_examples(_hx.group(1))} - quote_wrapped_examples(_hx.group(1))) if _hx else set()
            # help の行の途中の `\` + 空白を分けたブロック（bssplit）は、runnable form を残す（分ける前は help の例がそのまま実行できなかったため、
            # 収録済み main の network-security の intercept / mirroring endpoint group associations と同じ形）
            if new and all(' '.join(c.split()) in _hc for c in new) and not NARROW and 'bssplit' not in bk:
                pos = run.end()
                kinds.add('rundup')
            elif new != cmds and not new:
                pos = run.end()  # 実行用の形に例が残らなければ、節ごと外す
            elif new != cmds:
                hdr = s[pos:run.start(1)]
                if 'the corrections listed in Notes are applied' not in hdr:
                    hdr = hdr.replace('.\n\n```bash\n', ' and the corrections listed in Notes are applied.\n\n```bash\n', 1)
                # 書き換えたコマンドだけ render し直し、それ以外は既存の runnable form の表記を保つ
                orig = dict(zip(cmds, raw))
                out.append(hdr + '\n\n'.join(_render_run(c, orig) for c in new) + '\n```\n')
                pos = run.end()
    out.append(s[pos:])
    ns = ''.join(out)
    if ('rundup' in kinds or 'runsetiam' in kinds) and MARK not in ns:
        # runnable form が 1 つも残らないページでは、それを案内する Notes の定型文も外す
        ns = re.sub(r'^- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves [^\n]*\n', '', ns, flags=re.M)
        if 'runsetiam' in kinds:
            # set-iam-policy の例を外して runnable form が無くなったページでは、runnable form だけの訂正の行も指す先が無い
            # （#1333 の Bugbot: bigtable の tables set-iam-policy 等に「runnable form only」の行が残っていた）
            ns = re.sub(r'^- Corrected from the official docs \(runnable form only[^\n]*\n', '', ns, flags=re.M)
    if 'runsetiam' in kinds:
        # runnable form が残るページで、外した set-iam-policy の例にも触れていた Notes の行（ページ固有）を、残る例だけの説明にする
        for _old, _new in _SETIAM_STALE.get(path.rsplit('/', 1)[-1], []):
            if _old in ns:
                ns = ns.replace(_old, _new)
    if ns == s and NARROW:
        return False
    if ns == s:
        # 例を書き換えないページでも、PAGE_NOTES の行（help 本文は verbatim のままの Corrected 行）だけは Notes の先頭に足す
        # （#1269 r2: ai-platform-jobs-submit.md。verbatim 行の例外の書き換えは、例を直したページだけで行う）
        miss = [h for h in PAGE_NOTES.get(path.rsplit('/', 1)[-1], []) if f'- {h}.\n' not in s]
        if not miss or '## Notes\n\n' not in s:
            return False
        i = s.index('## Notes\n\n') + len('## Notes\n\n')
        ns = s[:i] + ''.join(f'- {h}.\n' for h in miss) + s[i:]
        if check:
            print(path)
        else:
            open(path, 'w').write(ns)
        return True
    subs = [x for x in ('add-iam-policy-binding', 'remove-iam-policy-binding', 'set-iam-policy') if 'project:' + x in kinds]
    pre = '- Corrected from the official docs (IAM policy examples): '
    reads = [x for x in ('get-iam-policy', 'test-iam-permissions') if 'project:' + x in kinds]
    note = ''
    if subs:
        names = ' / '.join(f'`{x}`' for x in subs)
        note += (pre + 'the ' + names + ' examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the '
                 '`core/project` property and a same-named resource in another project could get the binding changed'
                 + (' or its whole policy replaced' if 'set-iam-policy' in subs else '') + '; the examples here add `--project=PROJECT_ID` '
                 '(replace it with the target project, or use the fully qualified resource name).'
                 + (' Existing resources that these examples name with fixed names (such as `my-auth-provider`) are written as placeholders (`'
                    + '`, `'.join(sorted({x[6:] for x in kinds if x.startswith('iamid:')})) + '`), also in their descriptions.'
                    if any(x.startswith('iamid:') for x in kinds) else '') + '\n')
    if 'removed:set-iam-policy' in kinds:
        # 全置換の手順を本文に書くと、etag・version 3・条件と指摘が続いた（#1265 r7〜r11）。手順は公式ガイドに任せ、ここでは書かない
        note += ('- Removed from the official examples: the `set-iam-policy` example in `gcloud help` replaces the whole IAM policy of the resource with a '
                 'local file, so running it with a file that lacks the existing bindings revokes them. '
                 + ('To see the current policy, use the `get-iam-policy` command of the same group where it exists. ' if NARROW else '')
                 + 'To grant or revoke one role, use the '
                 '`add-iam-policy-binding` / `remove-iam-policy-binding` commands of the same group where they exist; to replace a whole policy, follow '
                 'the official IAM guide (https://cloud.google.com/iam/docs/managing-policies), which covers policy versions, conditions and the `etag`.'
                 + (' The read-only `get-iam-policy` example after the help text shows the current policy of the same resource.' if 'readonly' in kinds else '')
                 + (' It passes only the positional arguments that the SYNOPSIS takes (the last ones before the policy file); the help example repeats '
                    'other words before them, which are not part of the command.' if 'readonly-syn' in kinds else '')
                 + '\n')
    for r in sorted(x[5:] for x in kinds if x.startswith('role:')):
        if r in VERIFIED_ROLES:
            title, src = VERIFIED_ROLES[r]
            note += (f'- Role ID: the example uses `{r}` ({title}) as in `gcloud help`. The IAM roles reference pages of the gcp-* skills (generated from the '
                     f'roles-permissions pages retrieved 2026-11-14) do not include this role; it is listed on {src}.\n')
        if r not in _known_roles():
            note += (f'- Role ID: `gcloud help` writes `{r}` in the example and its description, but it is not listed in the IAM roles reference pages of the gcp-* skills '
                     '(generated from the roles-permissions pages retrieved 2026-11-14), so this page uses the `ROLE_ID` placeholder in both (Adapted); '
                     'replace it with the ID of the role to grant or to remove.\n')
    dv = sorted({x[7:] for x in kinds if x.startswith('mutate:')})
    _attrs = sorted({y[5:] for y in kinds if y.startswith('attr:')})
    if _attrs and not dv:
        # --project の Corrected 行が無いページでは、属性を足したことを 1 行で書く
        note += ('- Corrected from the official docs: examples that omit the ' + ' / '.join(f'`{x.split("=")[0]}`' for x in _attrs)
                 + ' of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add '
                 + ' / '.join(f'`{x}`' for x in _attrs) + '.\n')
    _idph_new = {y[5:] for y in kinds if y.startswith('idph:')} - {y[6:] for y in kinds if y.startswith('iamid:')}
    if (not dv and _idph_new and not NARROW
            and not any('placeholder' in h for h in list(PAGE_NOTES.get(path.rsplit('/', 1)[-1], [])) + hnotes)):
        # `--project` を足さないページ（作用先が組織の完全修飾名・`--organization` のコマンド等）でも、Adapted 行が「既存のリソースをプレースホルダーにした」と
        # 書くなら、Notes にその Corrected 行が要る（Adapted 行と Notes の 1 対 1。network-security firewall-endpoints create / delete / describe）
        note += ('- Corrected from the official docs: existing resources that the examples name with fixed numeric IDs (such as `123`)'
                 + ((', ' if 'idgeneric' in kinds else ' or ') + 'fixed names (such as `my-policy`; a name that the example creates is left as it is)' if 'idname' in kinds else '')
                 + (' or generic names (' + ', '.join(f'`{y[6:]}`' for y in sorted(y for y in kinds if y.startswith('idgen:'))) + ')' if 'idgeneric' in kinds else '')
                 + ' are written as placeholders (' + ', '.join(f'`{x}`' for x in sorted(_idph_new))
                 + '), also in their descriptions; replace them with your values.\n')
    if dv:
        note += ('- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the '
                 + ' / '.join(f'`{x}`' for x in dv)
                 + ' examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, '
                 'so a copied command could act on a same-named resource in a project you can access; the examples here use '
                 '`--project=PROJECT_ID`'
                 + (lambda pv: ('' if not pv else ' (the ' + ' / '.join(f'`{x}`' for x in pv) + (' examples name' if len(pv) > 1 else ' example names')
                                + ' the project only inside the full resource names of ' + ('their' if len(pv) > 1 else 'its') + ' arguments, so `PROJECT_ID` replaces the project in each of '
                                'those names, `projects/PROJECT_ID/...`, instead)'))(
                     sorted({x[9:] for x in kinds if x.startswith('pathproj:')} - {x[9:] for x in kinds if x.startswith('flagproj:')}))
                 + ('; examples that give an organization or a folder by its full name do not take it' if 'orgname' in kinds else '')
                 + ('. ' + _AIP_SYNTAX_ONLY if path.rsplit('/', 1)[-1] in PAGE_CAUTION else
                    '. Replace it and the resource IDs in the example with your values, and check the target first with the '
                    '`describe` command of the same group where it exists, with the same project, location and ID as the change.')
                 + (' The ' + ' / '.join(f'`{x}`' for x in dv if SEND_VERB.match(x)) + ' examples are included because they send a request (from a local '
                    'file or the command line) to the ' + ('model version' if path.rsplit('/', 1)[-1].startswith('ai-platform-') else 'endpoint') + ' they name.'
                    if any(SEND_VERB.match(x) for x in dv) else '')
                 + (' Existing resources that the examples name with fixed numeric IDs (such as `123`)'
                    + ((', ' if 'idgeneric' in kinds else ' or ') + 'fixed names (such as `my-policy`; a name that the example creates is left as it is)' if 'idname' in kinds else '')
                    + (' or generic names (' + ', '.join(f'`{y[6:]}`' for y in sorted(y for y in kinds if y.startswith('idgen:'))) + ')' if 'idgeneric' in kinds else '')
                    + (', including the values of keys such as `name` and `network` in ' + ' / '.join(f'`{y[5:]}=key=value,...`' for y in sorted(y for y in kinds if y.startswith('idkv:')))
                       if any(y.startswith('idkv:') for y in kinds) else '')
                    + ' are written as placeholders ('
                    + ', '.join(f'`{x}`' for x in sorted({y[5:] for y in kinds if y.startswith('idph:')})) + '), also in their descriptions.'
                    + (ID_NOTE_EXTRA.get(path.rsplit('/', 1)[-1], '') if 'helpfix' in kinds else '')
                    if any(y.startswith('idph:') for y in kinds) else '')
                 + (' Examples that omit the ' + _attr_list({y[5:] for y in kinds if y.startswith('attr:')})[0]
                    + ' of the resource that the SYNOPSIS requires (gcloud 593.0.0 otherwise fails with "Error parsing [...]") add '
                    + _attr_list({y[5:] for y in kinds if y.startswith('attr:')})[1] + '.'
                    if any(y.startswith('attr:') for y in kinds) else '')
                 + '\n')
    if any(y.startswith('reqflag:') for y in kinds):
        _rf = sorted({y[8:] for y in kinds if y.startswith('reqflag:')})
        note += ('- Corrected from the official docs: alpha / beta examples that omit flags that the SYNOPSIS requires (' + ', '.join(f'`{x.split("=")[0]}`' for x in _rf)
                 + '; gcloud 593.0.0 otherwise rejects the command) add them with the SYNOPSIS placeholders (' + ', '.join(f'`{x}`' for x in _rf)
                 + '); replace them with your values.\n')
    if 'apikey' in kinds:
        note += ('- Corrected from the official docs: the example in `gcloud help` passes the API key on the command line (`--api-key=...`), where a real key '
                 'stays in the shell history and is visible in the process list; the example here reads it from a YAML flags file (`' + API_KEY_FILE + '`, '
                 'see `gcloud topic flags-file`) that contains the line `--api-key: API_KEY`. The file holds the key in plain text: keep it where '
                 'only you can read it, do not commit it to a repository, and delete it after use.\n')
    if reads:
        names = ' / '.join(f'`{x}`' for x in reads)
        note += (pre + 'the ' + names + ' examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the '
                 '`core/project` property and could show the policy or permissions of a same-named resource in another project; the examples here add '
                 '`--project=PROJECT_ID` (replace it with the target project, or use the fully qualified resource name).\n')
    cls = sorted(x[12:].split('\t') for x in kinds if x.startswith('clearlabels:'))
    if cls:
        _left = [(c, nl) for c, a, nd, nl in cls if nl != '0']
        note += ('- Corrected from the official docs (labels examples in flag descriptions): the `--clear-labels` examples in the flag descriptions of '
                 + '; '.join(f'`{c}` (added: `{a}`)' for c, a, nd, nl in cls)
                 + ' give only the command and the labels flags, without the resource and the arguments that the SYNOPSIS requires (they are the common '
                 'labels help of gcloud); '
                 + ('the examples here add them' if not _left else
                    'this page adds them to the examples that `gcloud help` writes on one line with the command,')
                 + ' as the SYNOPSIS placeholders'
                 + ('' if NARROW or not any('--project=' in a for c, a, nd, nl in cls) else
                    ', plus `--project=PROJECT_ID` so that the command does not act on the `core/project` property')
                 + '. Replace them with your values.'
                 + ''.join(f' For `{c}`, the examples also add `{CLEAR_LABELS_PARENT[c]}`: the SYNOPSIS lists it as optional, but a short resource ID '
                           'takes its parent from it (POSITIONAL ARGUMENTS).' for c, a, nd, nl in cls if c in CLEAR_LABELS_PARENT)
                 + ('' if not _left else
                    ' The other `--clear-labels` examples (' + '; '.join(f'{"one" if nl == "1" else nl} in `{c}`' for c, nl in _left) + ') are left verbatim and also omit them; '
                    'add the same arguments when you run one.')
                 + '\n')
    sv = sorted(_syn_item(x[9:]) for x in kinds if x.startswith('synopsis:'))
    if sv:
        note += ''.join(synopsis_notes(sv))
    for h in ([] if NARROW else PAGE_NOTES.get(path.rsplit('/', 1)[-1], [])):
        hnotes.append(h)
    for h in dict.fromkeys(hnotes):
        note += f'- {h}.\n'
    if rmails:
        note += ('- Corrected from the official docs (email addresses in examples and flag descriptions): the help text uses '
                 + ', '.join(f'`{a}`' for a in rmails) + ' (in flag descriptions or examples), on real email domains rather than a reserved example '
                 'domain; copying one into a command could change access for, or send mail to, a real account, so this page writes '
                 + ', '.join(f'`{v}` for `{a}`' for a, v in rmails.items()) + '.\n')
    if mails:
        eff = []
        if 'add-iam-policy-binding' in kinds:
            eff.append('`add-iam-policy-binding` would grant the role to the account if it exists')
        if 'remove-iam-policy-binding' in kinds:
            eff.append('`remove-iam-policy-binding` would remove a matching existing binding, revoking the account\'s access')
        one = len(mails) == 1
        note += (pre + 'the IAM examples in `gcloud help` use ' + ', '.join(f'`{a}`' for a in mails)
                 + (', an address on a real email domain' if one else ', addresses on real email domains')
                 + ' rather than a reserved example domain, so running them unchanged '
                 + (' and '.join(eff) or 'would change the policy for that account') + '; the examples here use '
                 + ', '.join(f'`{ph}` for `{a}`' for a, ph in mails.items())
                 + ' (replace it with the principal you have approval to change).\n')
    pf = sorted({x[10:] for x in kinds if x.startswith('preflight:')})
    if pf:
        note += ('- Corrected from the official docs (examples for checking before a change): in groups whose examples change resources, the '
                 + ' / '.join(f'`{x}`' for x in pf) + (' examples here use `--project=PROJECT_ID` (' + ('except those that give an organization or a folder by its full name; ' if 'pforgname' in kinds else '') + 'and placeholders for resource IDs), for checking a resource before '
                                                         if 'pfproj' in kinds else ' examples here use placeholders for resource IDs, for checking a resource before ')
                 + 'a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one for '
                 'that, give it the same project, location and ID as the change. Other read-only examples keep the project as the help gives it.'
                 + (' Those that omit the ' + _attr_list({x[7:] for x in kinds if x.startswith('pfattr:')})[0] + ' that the SYNOPSIS requires with the short ID '
                    '(gcloud 593.0.0 otherwise fails with "Error parsing [...]") add ' + _attr_list({x[7:] for x in kinds if x.startswith('pfattr:')})[1] + '.'
                    if any(x.startswith('pfattr:') for x in kinds) else '') + '\n')
    if 'pairproj' in kinds:
        note += ('- Corrected from the official docs: the "Or with flags" examples give the resource by its short ID, without the project (or with another '
                 'one) of the full resource name in the example before them; this page adds the same project with `--project`, the help\'s value in '
                 'read-only examples and `PROJECT_ID` in the others (Adapted).\n')
    if 'attrval' in kinds:
        note += ('- Adapted from the official docs: a `--region` / `--location` that this page adds where the SYNOPSIS requires it takes the value of the '
                 'full resource name in the example before an "Or with flags" example, or the region or location that the description of the example names; '
                 'the `REGION` / `LOCATION` placeholder is used only when neither gives one.\n')
    for _rn in sorted({x[7:] for x in kinds if x.startswith('roname:')}):
        _o, _n, _w = _rn.split('\t')
        note += (f'- Adapted (read-only example): the removed `set-iam-policy` example names the resource `{_o}`; {_w}, so the read-only '
                 f'example in its place writes the `{_n}` placeholder (replace it with the name of your instance).\n')
    ra = sorted({x[6:] for x in kinds if x.startswith('rattr:')})
    if ra:
        note += ('- Corrected from the official docs (read-only examples): read-only examples that name the resource by a short ID omit '
                 + _attr_list(ra)[0] + ', which the SYNOPSIS requires with it (gcloud 593.0.0 otherwise fails with '
                 '"Error parsing [...]"); the examples here add ' + _attr_list(ra)[1] + ' and leave the project as the help gives it.\n')
    _ia = sorted({x[8:] for x in kinds if x.startswith('iamattr:')})
    if _ia:
        # 補った例のコマンド名と、help がすでに同じフラグを持つ IAM の例のコマンド名を書く（#1451 r1: 共通の文言が、--location を持つ例まで
        # 「省いている」と読めた）。コマンド名が記録されていない古い経路では従来の文言にする
        _ac = {}
        for x in kinds:
            if x.startswith('iamattrcmd:'):
                _c, _a = x[11:].split('\t')
                _ac.setdefault(_c, set()).add(_a)
        if _ac and all(_ac.values()):
            _cmds = sorted(_ac)
            _fls = sorted({a.split('=')[0] for v in _ac.values() for a in v})
            _had = sorted({x[9:].split('\t')[0] for x in kinds if x.startswith('iamflags:')
                           and x[9:].split('\t')[0] not in _ac and set(_fls) <= set(x[9:].split('\t')[1].split())})
            _pl = len(_cmds) > 1
            note += ('- Corrected from the official docs (IAM policy examples): the ' + ' / '.join(f'`{c}`' for c in _cmds) + ' example'
                     + ('s name' if _pl else ' names') + ' the resource by a short ID and ' + ('omit ' if _pl else 'omits ') + _attr_list(_ia)[0]
                     + ', which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, '
                     'the flag or a property, and no default); ' + ('these examples' if _pl else 'the example') + ' here add' + ('' if _pl else 's') + ' '
                     + _attr_list(_ia)[1] + ' (Adapted).'
                     + ((' The ' + ' / '.join(f'`{c}`' for c in _had) + ' example' + ('s' if len(_had) > 1 else '') + ' already give'
                         + ('' if len(_had) > 1 else 's') + ' ' + ' / '.join(f'`{f}`' for f in _fls) + ' in the help and '
                         + ('are' if len(_had) > 1 else 'is') + ' unchanged.') if _had else '') + '\n')
        else:
            note += ('- Corrected from the official docs (IAM policy examples): IAM policy examples that name the resource by a short ID omit '
                     + _attr_list(_ia)[0] + ', which the SYNOPSIS requires with it (the "To set the ... attribute" list of the help gives only a fully specified name, '
                     'the flag or a property, and no default); the examples here'
                     + (', including the read-only example in place of the removed `set-iam-policy` example,' if 'readonly' in kinds else '')
                     + ' add ' + _attr_list(_ia)[1] + ' (Adapted).\n')
    if 'iampathproj' in kinds:
        note += ('- Corrected from the official docs (IAM policy examples): the IAM policy examples that change a policy and name the resource by its full '
                 'resource name (`projects/my-project/...`) keep the project of the help in that name, which gcloud uses instead of `--project` or the '
                 '`core/project` property; the examples here write `projects/PROJECT_ID/...` and placeholders for the existing resources in the name and in '
                 'its description (replace them with your values).\n')
    if 'prefix' in kinds and path.rsplit('/', 1)[-1] in EX_PRE_NOTE:
        note += '- ' + EX_PRE_NOTE[path.rsplit('/', 1)[-1]] + '.\n'
    _er = sorted({x[7:] for x in kinds if x.startswith('etagrm:')})
    if _er:
        note += ('- Caution (not in the official docs): the DESCRIPTION of ' + ' / '.join(f'`{x}`' for x in _er) + ' says "The "etag" field should be removed '
                 'to be used as set-iam-policy input". ' + _etag_source(_er[0]) + 'This page keeps the help text verbatim and adds the Caution line before it; '
                 'the `set-iam-policy` examples of the same group are removed (see the Removed line where the page has one). To replace a whole policy, keep '
                 'the `etag` from `get-iam-policy` and follow the official IAM guide (https://cloud.google.com/iam/docs/managing-policies).\n')
    # labels の例を外したページ
    for x in sorted(x[10:] for x in kinds if x.startswith('labeldrop:')):
        _c, _fl, _nd, _grp = x.split('\t')
        note += (f'- Removed from the official examples: the `--clear-labels` example{"" if _nd == "1" else "s"} in the flag descriptions of `{_c}` '
                 f'(`$ {_c} --clear-labels` and the one that adds `--update-labels`) give only the label flags, but the SYNOPSIS also requires `{_grp}`, a group '
                 f'of which one must be specified; completing the example{"" if _nd == "1" else "s"} would add ' + ' and '.join(f'`{f}`' for f in _fl.split())
                 + ', which change' + ('s' if len(_fl.split()) == 1 else '') + ' more than the labels (the help: '
                 + '; '.join(f'"{LABEL_DROP_QUOTE[f]}"' for f in _fl.split() if f in LABEL_DROP_QUOTE) + '). The examples are removed; to change the labels, '
                 f'run `{_c.split()[-1]}` with the change of that group that you intend, after checking the current values with `describe`.\n')
    for _o in sorted({x[11:] for x in kinds if x.startswith('optbracket:')}):
        note += (f'- Adapted from the official docs: a removed `set-iam-policy` example writes the optional flag in the SYNOPSIS notation (`[{_o}]`); '
                 f'the read-only example in its place passes it as `{_o}` (replace the placeholder with your value).\n')
    _msk = {}
    for x in sorted(x[9:] for x in kinds if x.startswith('midsplit:')):
        _f, _w, _sp = x.split('\t')
        _msk.setdefault(_f, []).append((_w, _sp))
    for _f, _ws in _msk.items():
        _w, _sp = _ws[0]
        note += (f'- Corrected from the official docs: the help puts the `{_f}` example' + ('' if len(_ws) == 1 else f's ({len(_ws)} of them)')
                 + ' on the same line as the sentence before ' + ('it' if len(_ws) == 1 else 'each') + f' ("... {_w}{_sp}$ {_f} ..."); this page starts '
                 + ('the example on its own line' if len(_ws) == 1 else 'each example on its own line')
                 + ', so that it is shown and adapted as the other examples are (Adapted).\n')
    _ors = sorted(x[8:] for x in kinds if x.startswith('orsplit:'))
    if _ors:
        note += ('- Corrected from the official docs: the help of the ' + ', '.join(f'`{x}`' for x in _ors) + ' command' + ('s' if len(_ors) > 1 else '')
                 + ' puts an example command on the same line as the sentence before it, or joins the alternatives with a prose `OR` (or a sentence such as "To list ...") on a command line; '
                 'this page puts the sentences, the `OR` separators and each command on separate lines, so a copied command does not carry prose as extra arguments (Adapted).\n')
    if 'yamlsplit' in kinds:
        note += ('- Corrected from the official docs: the help puts the first line of the YAML example on the same line as its heading ("Example of ... file:" '
                 'followed by spaces and `- name: ...`); this page starts the YAML on its own line after the heading (Adapted).\n')
    if 'seesplit' in kinds:
        note += ('- Corrected from the official docs: the help continues the example command with the sentence "See https://... for details of policy role and '
                 'member types." (each line but the last ends with a backslash), so a shell would pass it to the command as arguments; this page ends the '
                 'command before it and shows the sentence as a separate paragraph (Adapted).\n')
    _mgf = sorted({x[10:] for x in kinds if x.startswith('mergeflag:')})
    if _mgf:
        note += ('- Adapted from the official docs: examples in `gcloud help` repeat ' + ' / '.join(f'`{x}`' for x in _mgf) + ' with one `KEY=VALUE` each '
                 '(such as `--labels="label1=value1" --labels="label2=value2"`). gcloud 593.0.0 merges the repeated flag (the flag uses '
                 '`arg_parsers.UpdateAction`; parsing `--labels=label1=value1 --labels=label2=value2` without running the command gives '
                 '`{\'label1\': \'value1\', \'label2\': \'value2\'}`), so the result is the same, but this page passes the values in one flag in the form '
                 'of the SYNOPSIS (`--labels=[KEY=VALUE,...]`), such as `--labels="label1=value1,label2=value2"`.\n')
    if 'jsonjoin' in kinds:
        note += ('- Corrected from the official docs: `gcloud help` also wraps example lines inside the JSON strings of single-quoted values (such as '
                 '`"title":"Batched Movie` and `1"` on the next line). Inside single quotes the shell keeps the line break and the indentation, so the JSON '
                 'string would contain a raw line break, which JSON does not allow; this page writes the line break and the indentation inside those JSON '
                 'strings as one space (Adapted). Line breaks between JSON values, outside the strings, are valid JSON whitespace and are kept.\n')
    if 'bssplit' in kinds:
        note += ('- Corrected from the official docs: `gcloud help` writes some example command lines with a backslash followed by spaces in the middle of '
                 'the line (such as `... \\        create ...`), where the line break after the backslash was lost; a shell would take the backslash as '
                 'escaping the space that follows it. This page breaks the line after the backslash and indents the rest on the next line (Adapted).\n')
    if 'midjoin' in kinds:
        note += ('- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a '
                 'character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break '
                 'but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), '
                 'so this page joins those lines and wraps only between arguments (Adapted).\n')
    dfq = sorted({x[7:] for x in kinds if x.startswith('descfq:')})
    if dfq:
        note += ('- Corrected from the official docs: the value examples in the ' + ' / '.join(f'`{x.split(chr(9))[0]}`' for x in dfq)
                 + ' flag descriptions name a fixed project (such as `fake-project`) and fixed numeric IDs in full resource names; this page writes the '
                 'placeholders ' + ', '.join(f'`{y}`' for y in dict.fromkeys(z for x in dfq for z in x.split(chr(9))[1].split(', ')))
                 + ' there (Adapted). Replace them with your values.\n')
    if NARROW:
        # narrow モード: Notes は 4 種類の書き換えの行だけ（Removed / Role ID / IAM の principal / その他のメールアドレス / clear-labels）
        _keep = ('- Removed from the official examples:', '- Role ID:', pre + 'the IAM examples in `gcloud help` use',
                 '- Corrected from the official docs (email addresses in examples and flag descriptions):',
                 '- Corrected from the official docs (labels examples in flag descriptions):')
        note = ''.join(ln for ln in note.splitlines(keepends=True) if ln.startswith(_keep))
    note = ''.join(ln for ln in note.splitlines(keepends=True) if ln not in ns)
    i = ns.index('## Notes\n') + len('## Notes\n\n')
    ns = ns[:i] + note + ns[i:]
    # 共通の「verbatim」行も、書き換えた IAM の例を除く旨に揃える（#1265 の Codex P1: 原文の範囲の説明が矛盾しないように）
    corr, rem = 'Corrected from the official docs' in ns, 'Removed from the official examples' in ns
    lbl = 'Corrected and Removed lines' if corr and rem else ('Removed line' if rem else 'Corrected lines')
    what = 'IAM policy examples' if not (rem or 'apikey' in kinds or rmails or 'helpfix_ex' in kinds
                                         or 'midjoin' in kinds or 'bssplit' in kinds or 'prefix' in kinds or any(x.startswith(('midsplit:', 'orsplit:')) for x in kinds)
                                         or 'yamlsplit' in kinds or 'seesplit' in kinds
                                         # IAM 以外の例に --region / --location を足したページ（読み取り専用の例の rattr: など）も「examples」にする
                                         # （#1342 r3: fetch-database-properties 等に「except the IAM policy examples marked Adapted」が付いた）
                                         or any(x.startswith(('mutate:', 'synopsis:', 'rattr:', 'attr:', 'reqflag:', 'pfattr:', 'pfid:', 'mergeflag:', 'idph:')) for x in kinds)
                                         # IAM 以外の describe の事前確認の例（PROJECT_ID にそろえた例。`preflight:describe`）も「examples」にする
                                         # （#2195 / #2196 のレビュー: IAM の例が無い assets / data-products / datascans の describe に「IAM policy examples」が付いた）
                                         or any(x.startswith('preflight:') and 'iam-policy' not in x for x in kinds)) else 'examples'
    if 'helpfix' in kinds or rmails or any(x.startswith('descfq:') for x in kinds):
        what = 'examples and flag descriptions'
    if 'helpfix_name' in kinds:
        what = 'examples, flag descriptions and NAME lines'
    if NARROW:
        what = 'examples'  # narrow モード: 例外行は一般形（memcache / redis の describe 系で「IAM policy examples」に限られていた指摘）
    exc = f'except the {what} marked Adapted (see the {lbl} above)'
    # help の外に Caution 行（PAGE_CAUTION / BLOCK_CAUTION）を足しただけで、例を 1 つも書き換えていないページは、verbatim の行をそのままにする
    # （#1271 r13: jobs-cancel 等に「except the IAM policy examples marked Adapted」が付いた）
    if 'Adapted (not in the official docs)' not in ns:
        if check:
            print(path)
        else:
            open(path, 'w').write(ns)
        return True
    # help 本文（```text ブロック）に Adapted の例があるページでは、runnable form だけの訂正の行の「help 本文は verbatim」は実態と合わない
    # （#2195 のレビュー: dataplex assets create の PROJECT_ID の置換と矛盾した）。本文との違いは Adapted の箇所だけと書く
    if not NARROW and re.search(r'^Adapted \(not in the official docs\)[^\n]*\n\n```text\n', ns, re.M):
        ns = ns.replace('(runnable form only; the help text above is verbatim)', '(runnable form only; the help text above differs only where marked Adapted)')
    # add_preview_examples.py が先に例外付きの形にしたページも、このページの訂正の種類に合わせて書き直す
    ns = re.sub(r'- Text taken verbatim(?: \(except the [^\n]*?marked Adapted \(see the [^)]*\)\))? from `gcloud meta generate-help-docs`',
                lambda _m: f'- Text taken verbatim ({exc}) from `gcloud meta generate-help-docs`', ns, count=1)
    ns = re.sub(r'- Examples are verbatim from `gcloud help`(?:, except the [^\n]*?marked Adapted \(see the [^)]*\))?\.',
                lambda _m: f'- Examples are verbatim from `gcloud help`, {exc.replace("examples, flag descriptions and NAME lines", "examples").replace("examples and flag descriptions", "examples")}.', ns, count=1)
    if any(x.startswith('synopsis:') for x in kinds) and 'Incomplete example' not in ns:
        # 必須引数の無い例をすべて補ったページでは、共通の注意（「some omit positional arguments ...」）が Corrected 行と食い違うため言い換える
        # （同じページに Incomplete example の行が残るとき = 補えない例があるときは元のまま）
        ns = ns.replace(', and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.',
                        '; the examples that gave only the command add the SYNOPSIS placeholders (see the Corrected line above).', 1)
    if 'prevadapt' in kinds:
        # alpha / beta の EXAMPLES の出典行も、書き換えた例を除く旨に揃える（#1265 r25 の Codex P1: beta の例に --project=PROJECT_ID を足した）
        ns = re.sub(r'(- The EXAMPLES of alpha / beta commands that have no GA version [^\n]*?\(retrieved [0-9-]+\))\.\n',
                    lambda _m: _m.group(1) + f', {exc}.\n', ns, count=1)
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


# help の `--workload-ids` の例はプリンシパルの projects/ 部分を {PROJECT_ID} と書くが、Agent identity のページは PROJECT_NUMBER と書く（#1265 の Codex P1）。
# help は verbatim のまま、食い違いと確認方法を Notes に出す
# help のフラグ説明の誤りを、ブロックの Adapted 行に明記して直す（ファイル名 → (旧, 新, Adapted 行の説明)）。
# `--workload-ids` の例はプリンシパルの projects/ 部分を {PROJECT_ID} と書くが、Agent identity のページは PROJECT_NUMBER と書く
# （#1265 r14 で Notes に食い違いを書いたが、r20 で Codex が例そのものの修正を求めた）
_BIND_AP = (
    'Corrected from the official docs: the `create` example in `gcloud help` passes '
    '`--auth-provider-binding=projects/my-project/locations/us-central1/connectors/my-connector`, but the `--auth-provider-binding` description on this page '
    'gives the format `projects/{project}/locations/{location}/authProviders/{auth_provider}`, and so does the `authProvider` field of `AuthProviderBinding` '
    'in the Agent Registry API (Discovery document `agentregistry` v1, https://agentregistry.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14; '
    '"Required. The resource name of the target AuthProvider."). Auth providers are the `authProviders` resources of the Agent Identity API '
    '(`gcloud agent-identity auth-providers`), while the `connectors` of `gcloud alpha agent-identity connectors` belong to a different API collection '
    '(`iamconnectors.projects.locations.connectors` in the command definitions of Google Cloud CLI 593.0.0). This page writes '
    '`projects/PROJECT_ID/locations/us-central1/authProviders/AUTH_PROVIDER_ID` in the example and its runnable form (Adapted); replace it with the resource name of '
    'your auth provider. The sentence before the example ("... and an auth provider connector") is left verbatim: what `--auth-provider-binding` takes is the '
    'resource name of an `AuthProvider` in the `authProviders` collection, not a connector of `gcloud alpha agent-identity connectors`; to find it, list the '
    'auth providers with `gcloud agent-identity auth-providers list --location=LOCATION` (the `name` field; see '
    '[agent-identity-auth-providers-list.md](../agent-identity/agent-identity-auth-providers-list.md)). gcloud 593.0.0 passes the value to the API '
    'as a string without checking its format, so a parse check does not tell which form the API accepts')
_BIND_URN = (
    'Corrected from the official docs: the `create` example in `gcloud help` writes the source and target agent identifiers as '
    '`urn:agent:my-agent-1:projects:123:locations:us-central1:aiplatform:reasoningEngines:123` and '
    '`urn:agent:my-agent-2:projects:123:locations:us-central1:aiplatform:reasoningEngines:456`. The flag descriptions on this page give only the general form '
    '`urn:agent:{publisher}:{namespace}:{name}`; the Agent Registry identifiers page says that "Agent Registry automatically generates agent identifiers during '
    'ingestion" and gives the format for Agent Runtime as '
    '`urn:agent:projects-PROJECT_NUMBER:projects:PROJECT_NUMBER:locations:REGION:aiplatform:reasoningEngines:AGENT_ID` '
    '(https://docs.cloud.google.com/agent-registry/identity-and-identifiers, retrieved 2026-11-26), and the Agent Registry API Discovery document gives the '
    'same form in an example of the `searchString` field of `SearchAgentsRequest`, the request of `agents.search` '
    '(`urn:agent:projects-123:projects:123:locations:us-central1:aiplatform:reasoningEngines:1234`). The identifiers in the example name agents of a fixed '
    'project number (`123`) and fixed Reasoning Engine IDs (`123`, `456`), which `--project=PROJECT_ID` does not change (it sets where the binding is '
    'created), so this page writes the placeholders `SOURCE_AGENT_URN` and `TARGET_AGENT_URN` in the example and its runnable form (Adapted). '
    'Take each value from the `agentId` field ("Output only. A stable, globally unique identifier for agents.", `Agent` in the Discovery document) of '
    'a registered agent, as `gcloud agent-registry agents list --location=LOCATION` or `gcloud agent-registry agents describe AGENT --location=LOCATION` '
    'prints it (see [agent-registry-agents.md](./agent-registry-agents.md))')
# index-endpoints create の例は --network に固定のプロジェクト番号（123）と固定のネットワーク名を渡す。--project=PROJECT_ID は作成先を決めるだけで、
# ピアリング先のネットワークは変わらないため、プレースホルダーにする（#1266 r3 で同じ型として報告、ユーザー判断で idx 11 の投入前に修正）
_IE_NET = (
    'Corrected from the official docs: the `create` example in `gcloud help` passes `--network=projects/123/global/networks/test-network`, a fixed project '
    'number and network name that `--project=PROJECT_ID` does not change (it sets where the index endpoint is created), so this page writes '
    '`projects/PROJECT_NUMBER/global/networks/NETWORK` in the example and its description (Adapted). The `--network` description on this page gives no format; '
    'the `network` field of `GoogleCloudAiplatformV1IndexEndpoint` in the Discovery document of the Agent Platform API (`aiplatform` v1, '
    'https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14) gives '
    '"Format (https://cloud.google.com/compute/docs/reference/rest/v1/networks/insert): `projects/{project}/global/networks/{network}`. Where {project} is a '
    'project number, as in \'12345\', and {network} is network name." Replace `PROJECT_NUMBER` with the number of the project that has the VPC network and '
    '`NETWORK` with its name')
# local-run の help（#1267 の Codex P0 / P1）。同梱 gcloud 593.0.0 の command_lib/ai/custom_jobs/flags.py で、--local-package-path の
# suggestion_aliases が ['--work-dir']、--executor-image-uri（required=True）の suggestion_aliases が ['--base-image']（旧名。候補として示すだけで受け付けない）
_LR_WORKDIR = ('Corrected from the official docs: the DESCRIPTION of `gcloud ai custom-jobs local-run` says "specify the \'work-dir\' flag to point to it" '
               'and "a relative path to the work-dir", but the command has no `--work-dir` flag; the flag that sets the directory is `--local-package-path` '
               '(SYNOPSIS and OPTIONAL FLAGS: "local path of the directory where the python-module or script exists."). In Google Cloud CLI 593.0.0, '
               '`--work-dir` is only a suggestion alias of `--local-package-path` (gcloud 593.0.0: "unrecognized arguments: --work-dir=... (did you mean '
               '\'--local-package-path\'?)"), so this page writes \'local-package-path\' in both places of that paragraph (Adapted). The flag descriptions '
               'below write the same directory as `work_dir` (left verbatim)')
_LR_REQ = ('Corrected from the official docs: ' + _CJ_REQ_WHY.replace('the runnable form single-quotes the value',
           'this page single-quotes the value (`--requirements=\'pandas,scipy>=1.3.0\'`) in the example and in its runnable form (Adapted)'))
_CJ_IMG = ('Corrected from the official docs: the `create` example and the `--config` and `--worker-pool-spec` descriptions of `gcloud ai custom-jobs create` '
           'use the container image `gcr.io/ucaip-test/ucaip-training-test`, a fixed test image named in the help text, not an image you have checked, and the '
           '`local-run` examples use `gcr.io/my/image` and `gcr.io/my/custom-training-image` (in `local-run`, the image that the local Docker pulls and runs); '
           'this page writes the placeholder `IMAGE_URI` (the metavar of `--executor-image-uri` on this page) in those examples, those descriptions and the '
           'runnable forms (Adapted). Specify a container image that you have checked yourself, such as a pre-built training container from '
           'https://cloud.google.com/vertex-ai/docs/training/pre-built-containers (the list that the `--executor-image-uri` description points to) or your '
           'own image')
# local-run の DESCRIPTION のディレクトリ図と --extra-packages の例は一致している（#1267 r3・r5 で Codex が bar.whl を dep の中と読んだ）。図と例は verbatim のまま、事実を Notes に書く
_LR_TREE = ('Not in the official docs: in the directory tree of the `local-run` DESCRIPTION, `bar.whl` is directly under `my_project` (at the same level as `dep`), '
            'and only `foo.tar.gz` is inside `dep`; so the example "--extra-packages=dep/foo.tar.gz,bar.whl" for the \'my_project\' package matches the tree '
            '(the tree and the example are verbatim)')
_LR_BASEIMG = ('Corrected from the official docs: the example in the `[-- ARGS ...]` description of `gcloud ai custom-jobs local-run` passes '
               '`--base-image=gcr.io/my/image`, which is not in the SYNOPSIS, and omits the required `--executor-image-uri`; gcloud 593.0.0 rejects it '
               '("unrecognized arguments: --base-image=gcr.io/my/image (did you mean \'--executor-image-uri\'?)"; `--base-image` is only a suggestion '
               'alias of `--executor-image-uri`). This page writes `--executor-image-uri=IMAGE_URI` there (Adapted; for `IMAGE_URI`, see the image line above)')
# hp-tuning-jobs create の --config の YAML 例も同じ固定のテスト用イメージを使う（#1267 r2 で ai-custom-jobs と同じ型として見つけ、idx 11 の投入前に修正）
_HP_IMG = ('Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai hp-tuning-jobs create` uses the container image '
           '`gcr.io/ucaip-test/ucaip-training-test` in `trialJobSpec.workerPoolSpecs[].containerSpec.imageUri`, a fixed test image named in the help text, '
           'not an image you have checked; this page writes the placeholder `IMAGE_URI` there (Adapted). Specify an image that you have checked and that runs '
           'the training code to tune: code that takes the hyperparameters of each trial and reports the metric to optimize. A pre-built training container '
           'from https://cloud.google.com/vertex-ai/docs/training/pre-built-containers provides only the framework and does not include such code')
_CJ_WPS = ('Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai custom-jobs create` writes `workerPoolSpecs` as a '
           'single mapping, while the API schema defines it as a list (`CustomJobSpec.workerPoolSpecs`: `array<GoogleCloudAiplatformV1WorkerPoolSpec>` in the '
           'Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14), so this page writes it as a list item (`- machineSpec:`) '
           '(Adapted). Google Cloud CLI 593.0.0 reads either form as the same one-element list: it loads `--config` with `api_encoding.PyValueToMessage`, and '
           'the bundled apitools (`protorpclite/protojson.py`) wraps a non-list value of a repeated field in a list')
# create の --python-package-uris の説明は単数形 --python-package-uri を例に挙げる（#1267 r4 の Codex P1）。同梱 gcloud 593.0.0 の
# command_lib/ai/custom_jobs/flags.py の _PYTHON_PACKAGE_URIS は '--python-package-uris' だけで別名・suggestion_aliases が無く、単数形は拒否される
_CJ_PPU = ('Corrected from the official docs: the `--python-package-uris` description of `gcloud ai custom-jobs create` gives the example '
           '"--python-package-uri=path1,path2", but the flag is `--python-package-uris` (SYNOPSIS); gcloud 593.0.0 rejects the singular form '
           '("unrecognized arguments: --python-package-uri=path1,path2 (did you mean \'--python-package-uris\'?)"). This page writes '
           '`--python-package-uris=path1,path2` there (Adapted)')
_HP_SL = ('Corrected from the official docs: the `stream-logs` example repeats the command name (`stream-logs stream-logs HP_TUNING_JOB`), so `stream-logs` '
          'is taken as the job and `HP_TUNING_JOB` as an extra argument (gcloud 593.0.0: "unrecognized arguments: HP_TUNING_JOB"), and it gives no `--region`, '
          'which the SYNOPSIS requires (`gcloud ai hp-tuning-jobs stream-logs (HPTUNING_JOB : --region=REGION)`; without it or the `ai/region` property, '
          'gcloud 593.0.0 fails with "Error parsing [hptuning_job]"). This page writes `gcloud ai hp-tuning-jobs stream-logs HP_TUNING_JOB --region=REGION '
          '--project=PROJECT_ID` (Adapted; the project is also required: without `--project` or the `core/project` property, gcloud 593.0.0 fails with '
          '"Failed to find attribute [project]"); replace `HP_TUNING_JOB` with the job ID, `REGION` with its region and `PROJECT_ID` with its project')
_IE_UPD = ('Corrected from the official docs: the `update` example ("To update display name of index endpoint 123 under project example in region '
           'us-central1") omits the `INDEX_ENDPOINT` positional argument, which the SYNOPSIS requires (`(INDEX_ENDPOINT : --region=REGION)`; gcloud 593.0.0: '
           '"argument --region: INDEX_ENDPOINT must be specified."). This page writes `gcloud ai index-endpoints update INDEX_ENDPOINT_ID --display-name=new-name '
           '--project=PROJECT_ID --region=us-central1` in the example and its runnable form, and "index endpoint INDEX_ENDPOINT_ID under project PROJECT_ID" in its '
           'description (Adapted); the example already passes `--region` and `--project`')
_AIP_EXPLAIN = ('Corrected from the official docs: the example of `gcloud beta ai-platform explain` repeats the command name (`explain explain --model=...`), '
                'so `explain` is taken as an extra argument (gcloud 593.0.0: "unrecognized arguments: explain"); this page writes '
                '`gcloud beta ai-platform explain --model=model-name ...` (Adapted)')
# mutate-deployed-index の --allowed-issuers の例は issuer1,issuer2 だが、フラグ説明はサービスアカウントの形式を求める（#1268 r3 の Codex P1）
_ISS = ('SERVICE_ACCOUNT_NAME_1@PROJECT_ID.iam.gserviceaccount.com', 'SERVICE_ACCOUNT_NAME_2@PROJECT_ID.iam.gserviceaccount.com')
_IE_ISS = ('Corrected from the official docs: the `mutate-deployed-index` example passes `--allowed-issuers=issuer1,issuer2`, while the `--allowed-issuers` '
           'description on this page says "Each entry must be a valid Google service account, in the following format: '
           'service-account-name@project-id.iam.gserviceaccount.com"; this page writes `--allowed-issuers=' + ','.join(_ISS) + '` in the example and its '
           'runnable form, and the same two service accounts in its description (Adapted). Replace them with the service accounts whose JWTs the deployed '
           'index accepts')
# deploy-index / mutate-deployed-index / undeploy-index の --deployed-index-id の例はハイフンを含む（#1268 r4 の Codex P1）。Discovery の
# GoogleCloudAiplatformV1DeployedIndex.id は "must start with a letter and only contain letters, numbers, and underscores"
_IE_DID = ('Corrected from the official docs: the `deploy-index`, `mutate-deployed-index` and `undeploy-index` examples pass `--deployed-index-id=deployed-index-345` '
           'and `--deployed-index-id=deployed-index-123`, but the `id` field of `GoogleCloudAiplatformV1DeployedIndex` in the Discovery document of the Agent '
           'Platform API (`aiplatform` v1, https://aiplatform.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14) says "The ID can be up to 128 '
           'characters long and must start with a letter and only contain letters, numbers, and underscores."; this page writes `deployed_index_345` in the '
           '`deploy-index` example (the ID that it creates) and the placeholder `DEPLOYED_INDEX_ID` in the `mutate-deployed-index` and `undeploy-index` examples '
           '(an existing deployed index), in the examples, their descriptions and the runnable form (Adapted). The value of `DEPLOYED_INDEX_ID` is the '
           '`deployedIndexes[].id` in the output of `gcloud ai index-endpoints describe`. The `--display-name` value is left as it is')
# undeploy-model の --deployed-model-id=456 は、deploy-model の例で Model Registry のモデル ID に使った 456 と同じ値（#1268 r5 の Codex P1）。
# Discovery の GoogleCloudAiplatformV1Endpoint.deployedModels と GoogleCloudAiplatformV1DeployedModel.id で、値の出どころを確かめた
_EP_DMID = ('Corrected from the official docs: the `undeploy-model` example passes `--deployed-model-id=456`, the value that the `deploy-model` example uses as '
            'the Model Registry model ID (`--model=456`), while the flag takes the ID of the deployed model on the endpoint; this page writes the placeholder '
            '`DEPLOYED_MODEL_ID` in the example and its description (Adapted). The value is the `deployedModels[].id` in the output of '
            '`gcloud ai endpoints describe` (`GoogleCloudAiplatformV1Endpoint.deployedModels` and `GoogleCloudAiplatformV1DeployedModel.id` in the Discovery '
            'document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14)')
# beta tensorboard-runs create の説明・ラベルの例は必須の --display-name を欠く（gcloud 593.0.0: "argument --display-name: Must be specified."）
_TBR_DN = ('Corrected from the official docs: the second `create` example of `gcloud beta ai tensorboard-runs create` ("You may also provide a description '
           'and/or labels") omits `--display-name`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --display-name: Must be specified."); this page adds '
           '`--display-name=DISPLAY_NAME` to it, and to the third `create` example (the one with the full resource name of the experiment), which omits '
           'it too (Adapted)')
# alpha mldiagnostics machine-learning-run create / update の例は、--gke-cluster-name の値（GKE クラスタのリソース名）を 2 回並べる
# （gcloud 593.0.0: "unrecognized arguments: projects/.../clusters/mldiag-prod-gke-cluster"）
_MLR_GKE = ('Corrected from the official docs: the `gcloud-cli-run-id-01` examples of `gcloud alpha mldiagnostics machine-learning-run create` and `update` '
            'repeat the value of `--gke-cluster-name` (`projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster` twice), so gcloud 593.0.0 '
            'rejects the second one ("unrecognized arguments: projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster"); this page passes '
            'the cluster once (Adapted). With the second copy removed, nothing else names the project of the run, so this page also adds `--project=PROJECT_ID` '
            '(the project of the cluster path in the same example), as for the other examples of commands that change resources')
# tensorboards の create（説明・ラベルの例は --display-name も）と list / describe（読み取り専用だが --region が無いと実行できない）の例
_TB_FIX = ('Corrected from the official docs: the `create` examples with `--description` and with `--labels` ("You may also provide a description" / "labels") '
           'omit `--display-name`, which the SYNOPSIS requires (gcloud 593.0.0: "argument --display-name: Must be specified."), and the `create` and '
           '`list` examples give no `--region`; without `--region` or the `ai/region` property, gcloud 593.0.0 fails with "Error parsing [region]". This '
           'page adds `--display-name=DISPLAY_NAME` and `--region=REGION` to those examples (Adapted); the read-only `list` example keeps relying on the '
           '`core/project` property as before')
# indexes create の --encryption-kms-key-name=kms-key-name は、フラグ説明の形式（鍵の完全なリソース名）に合わない（#1269 r1 の Codex P0）。
# 名前は main 収録の他スキルの生成ページで最も多い形（projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY）に合わせる
_KMS_PH = 'projects/PROJECT_ID/locations/KMS_LOCATION/keyRings/KEYRING/cryptoKeys/KEY'
_IX_KMS = ('Corrected from the official docs: the `create` example passes `--encryption-kms-key-name=kms-key-name`, while the `--encryption-kms-key-name` '
           'description on this page says the key "Has the form: projects/my-project/locations/my-region/keyRings/my-kr/cryptoKeys/my-key." and "needs to be in '
           'the same region as where the compute resource is created"; this page writes `--encryption-kms-key-name=' + _KMS_PH + '` in the example, and the '
           'same in its description (Adapted). Replace it with the resource name of your key in the region of the index')
# remove-datapoints の --datapoints-from-file の説明は、upsert と共通の文（"data points that need to be added"）。593.0.0 の api_lib/ai/indexes/client.py
# の RemoveDatapoints は、ファイルの中身を RemoveDatapointsRequest.datapointIds にする（Discovery: "A list of datapoint ids to be deleted."）
_IX_RMF = ('Corrected from the official docs: for `gcloud ai indexes remove-datapoints`, the `--datapoints-from-file` description says "Path to a local '
           'JSON file that contains the data points that need to be added to the index.", the text it shares with `upsert-datapoints` '
           '(`GetDatapointsFilePathArg` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0). The command reads the file as the IDs of the datapoints '
           'to remove: `RemoveDatapoints` in `api_lib/ai/indexes/client.py` loads it with `yaml.load_path` and passes the result as `datapointIds` of '
           '`RemoveDatapointsRequest`, a list of strings that the Discovery document of the Agent Platform API (`aiplatform` v1, retrieved 2026-11-14) '
           'describes as "A list of datapoint ids to be deleted." This page writes the description (in the help text and in the `## Options / Props` '
           'table) as a JSON file that lists those IDs as an array of strings, with the example `["DATAPOINT_ID_1", "DATAPOINT_ID_2"]` (Adapted)')
_IX_RMIDS = ('Corrected from the official docs: the `remove-datapoints` example removes datapoints with fixed IDs (`--datapoint-ids=example1,example2`) '
             'from "an index \'123\'"; as for other examples that change existing resources, this page names them with placeholders '
             '(`--datapoint-ids=DATAPOINT_ID_1,DATAPOINT_ID_2`, and "an index \'INDEX_ID\'" in the descriptions of the `remove-datapoints` and '
             '`upsert-datapoints` examples) (Adapted)')
_IX_UPD = ('Corrected from the official docs: the `update` example ("To update index 123 under project example in region us-central1") omits the `INDEX` '
           'positional argument, which the SYNOPSIS requires (`(INDEX : --region=REGION)`; gcloud 593.0.0: "argument --region: INDEX must be specified."). '
           'This page writes `gcloud ai indexes update INDEX_ID ...` in the example and its runnable form, and "index INDEX_ID under project PROJECT_ID" in '
           'its description (Adapted)')
# model-garden models deploy の --model の説明の Custom Weights の例 gs://-model-garden-public-us/... は、バケット名がハイフンで始まる
_MG_GCS = ('Corrected from the official docs: the `--model` description of `gcloud ai model-garden models deploy` gives the Custom Weights example '
           '`gs://-model-garden-public-us/llama3.1/Meta-Llama-3.1-8B-Instruct`, but a Cloud Storage bucket name must start and end with a number or letter '
           '(bucket naming requirements, https://docs.cloud.google.com/storage/docs/buckets; also in `cloud-storage-basics/buckets.md` of the gcp-storage '
           'skill), so `-model-garden-public-us` is not a valid bucket name; this page writes `gs://BUCKET_NAME/PATH_TO_WEIGHTS` there (Adapted); '
           'and the description of the first `deploy` example names the model `google/gemma2/gemma2-9b`, while its command passes '
           '`--model=google/gemma2@gemma-2-9b`, the `{publisher_name}/{model_name}@{model_version_name}` format that the `--model` description gives, '
           'so this page writes `google/gemma2@gemma-2-9b` in that description (Adapted)')
# ブロック（ファイル名, 見出しのコマンド）の help の直前に置く注意の行
# #1267 r2 で local-run の --requirements は help 本文でもクォートすることにしたため、現在は空（仕組みは残す）
# 例のリソース名の書式の誤りを、ほかの書き換えの前に直す（ページ: [(正規表現, 置換)]。#1272 r1 の Codex P1）
# 例の `$ gcloud` が前の文と同じ行にある help の書式（"To do the same in a particular namespace, run:        $ gcloud ..."）。文の末尾の語（`run:`）の後に
# 2 つ以上の空白を挟んで `$ gcloud` が続くものだけ（"see: $ gcloud beta ..." のような 1 つの空白の文中の参照は対象外）
# get-iam-policy の説明の etag の案内（help の折り返しは空白 1 つに畳んで照合する）
ETAG_RM = re.compile(r'The "etag" field should be removed to be used as set-iam-policy input')
ETAG_CAUTION = ('Caution (not in the official docs): the DESCRIPTION below says that the "etag" field "should be removed to be used as set-iam-policy '
                'input", while the same paragraph says that the etag allows "detection of concurrent policy updates". A policy file without the etag is '
                'not checked against the version you read, so a change that someone else made after your `get-iam-policy` can be overwritten; keep the '
                'etag in the file (see Notes).')


def _etag_source(full):
    """etag の Caution の根拠（Discovery document の Policy.etag の説明。同梱の data/discovery から読み、文言を照合する）。不明な API は ''。"""
    import json as _json
    import os as _os
    w = full.split()
    grp = w[2] if w[1] in ('alpha', 'beta') else w[1]
    api = {'metastore': ('metastore', 'v1', 'Dataproc Metastore API')}.get(grp)
    if not api:
        return ''
    f = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'data', 'discovery', f'{api[0]}.{api[1]}.json')
    d = _json.load(open(f, encoding='utf-8'))
    t = d['schemas']['Policy']['properties']['etag']['description']
    q1 = 'etag is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other.'
    q2 = 'systems are expected to put that etag in the request to setIamPolicy to ensure that their change will be applied to the same version of the policy.'
    q3 = 'If you use IAM Conditions, you must include the etag field whenever you call setIamPolicy.'
    assert q1 in t and q2 in t and q3 in t, t
    return (f'The `Policy` schema of the {api[2]} (`{api[0]}` {api[1]} Discovery document, revision {d["revision"]}) says "{q1}", "{q2}" and '
            f'"{q3}" ')


def _split_or_prose(ex):
    """EXAMPLES の中で、コマンドの最後の引数の行に連結された ` OR`（別の書式の例との区切り）と、次の文（`To list connectors for ...`）を、
    独立した行に分ける。(新しい本文, 分けたか)。help は `        $ gcloud ... \\` と `            <引数> OR` / `            <引数> To list ... for \\` の
    ように、散文をコマンドの行に連結する（そのままコピーすると `OR` や文がコマンドの引数になる。#2372〜#2420 でレビューが分けた形）。"""
    lines = ex.split('\n')
    out, changed, i = [], False, 0
    in_cmd = False
    while i < len(lines):
        ln = lines[i]
        st = ln.strip()
        if st.startswith('$ gcloud'):
            in_cmd = True
        elif not st:
            in_cmd = False
        if in_cmd and not st.startswith(('$', '-')) and out and out[-1].rstrip().endswith('\\'):
            m = re.match(r'^(\s{8,}\S+(?: \S+)*?) OR$', ln)
            if m:
                out += [m.group(1), '', '    OR', '']
                in_cmd = False
                changed = True
                i += 1
                continue
            m = re.match(r'^(\s{8,}\S+) ((?:To|For|If|Run|Use|The|Alternatively)\b[^\\]*?)(?: \\)?$', ln)
            if m and ' ' in m.group(2):
                prose = [m.group(2).rstrip()]
                j = i
                while not prose[-1].rstrip().endswith(':') and j + 1 < len(lines) and not lines[j + 1].strip().startswith('$'):
                    j += 1
                    prose.append(lines[j].strip().rstrip('\\').rstrip())
                if prose[-1].endswith(':'):
                    out += [m.group(1), '', '    ' + prose[0]] + ['    ' + x for x in prose[1:]] + ['']
                    in_cmd = False
                    changed = True
                    i = j + 1
                    continue
        out.append(ln)
        i += 1
    # コマンドの最後の行の直前の行が `\` で終わる（引数の行を分けた）ため、分けた行の直前の行末の `\` は残す（続く引数の行が前にある）
    return '\n'.join(out), changed


# --clear-labels の例を外す理由に引くフラグの説明（help の文の一部）
LABEL_DROP_QUOTE = {
    '--clear-backends': 'Clear existing metastore backends. --clear-backends must be used with --update-backends.',
}
MIDLINE_EX = re.compile(r'(?m)^(    (?:\S.*? )?)(\S+[:,])( {2,})(\$ gcloud )')
# 見出し（`Example of entry_references.yaml file:`）と YAML の先頭行（`- name: ...`）が同じ行に連結された help（dataplex entry-links create）
MIDLINE_YAML = re.compile(r'(?m)^(    Example of [^\n]*?:)( {2,})(- \S+:)')


def _split_see(ex):
    """例のフラグ行の後ろに `\\` で続いて連結された説明文（`See https://... for \\` + `details of policy role and member types.`、dataplex glossaries の
    add / remove-iam-policy-binding）を、コマンドの引数から切り離して例の後ろの段落にする。(変換後の本文, 件数) を返す。"""
    import textwrap
    lines = ex.split('\n')
    out, i, n = [], 0, 0
    while i < len(lines):
        ln = lines[i]
        if re.match(r'\s+See https?://', ln) and out and out[-1].rstrip().endswith('\\'):
            b = len(out) - 1
            while b >= 0 and out[b].strip() and not out[b].lstrip().startswith('$ gcloud'):
                b -= 1
            if b >= 0 and out[b].lstrip().startswith('$ gcloud'):
                j, parts = i, []
                while j < len(lines) and lines[j].strip():
                    parts.append(lines[j].strip().rstrip('\\').strip())
                    j += 1
                out[-1] = out[-1].rstrip()[:-1].rstrip()
                out.append('')
                out.extend(textwrap.wrap(' '.join(parts), width=80, initial_indent='    ', subsequent_indent='    '))
                i, n = j, n + 1
                continue
        out.append(ln)
        i += 1
    return '\n'.join(out), n
EX_PRE_FIXES = {'gemini-cloud-assist.md': [(r'(?<![\w/.-])project/(?=[^\s/\'"]+/locations/[^\s/\'"]+/investigations/)', 'projects/')]}
EX_PRE_PART = {'gemini-cloud-assist.md': 'the investigation names in the examples and their descriptions start with `projects/` instead of `project/` (Notes)'}
EX_PRE_NOTE = {'gemini-cloud-assist.md': (
    'Corrected from the official docs: the IAM policy examples of `gcloud beta gemini cloud-assist investigations` (`add-iam-policy-binding`, '
    '`get-iam-policy`, `remove-iam-policy-binding` and `set-iam-policy`) and their descriptions write the investigation as '
    '`project/my-project/locations/my-location/investigations/my-investigation`, with `project/` in the singular. The help gives the argument as "ID of '
    'the investigation or fully qualified identifier for the investigation", and the collection `geminicloudassist.projects.locations.investigations` '
    'in `generated_clients/apis/geminicloudassist/v1alpha/resources.py` of Google Cloud CLI 593.0.0 has the path '
    '`projects/{projectsId}/locations/{locationsId}/investigations/{investigationsId}` (the `getIamPolicy` and `setIamPolicy` methods there use '
    '`v1alpha/projects/{projectsId}/locations/{locationsId}/investigations/{investigationsId}:getIamPolicy` / `:setIamPolicy`). Parsed by gcloud '
    '593.0.0 without running the command, the help\'s value resolves to '
    '`projects/my-project/locations/global/investigations/project/my-project/locations/my-location/investigations/my-investigation` (taken as the '
    'ID of an investigation in the default location `global`), while `projects/my-project/locations/my-location/investigations/my-investigation` '
    'resolves to itself; this page writes `projects/` in the examples and their descriptions (Adapted), and the rules on this page for the target '
    'project and existing resources then apply to those names')}

# PAGE_CAUTION のページ（終了済みの ml.googleapis.com）では、「実行前に describe で確認」と読める案内を出さず、構文の参照である旨にする（#1271 の後続 P2）
_AIP_SYNTAX_ONLY = ('On this page the examples are a reference for the command syntax only: `ml.googleapis.com` is no longer available on Google Cloud '
                    'after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the `gcloud/ai/` pages '
                    'of this skill).')
# 旧コマンドと対応が自明な現行のコマンド（このスキルの gcloud/ai/ のページに実在するものだけ。(コマンド, ページ)）
AIP_CURRENT = {'gcloud ai-platform jobs cancel': ('gcloud ai custom-jobs cancel', 'ai-custom-jobs.md')}
# ページの全ブロック（GA / beta / alpha）の help の直前に置く 1 文（#1271 r13 の Codex P1）。BLOCK_CAUTION にそのブロックの文があればそちらを使う
_AIP_CAUTION = ('Caution (not in the official docs): this is the command syntax of the legacy AI Platform Training & Prediction (`ml.googleapis.com`), which '
                'is no longer available on Google Cloud after January 31, 2025 (see Notes); for the current service, use `gcloud ai` (the `gcloud/ai/` pages of '
                'this skill).')
PAGE_CAUTION = {_pg: _AIP_CAUTION for _pg in (
    'ai-platform-explain.md', 'ai-platform-jobs-cancel.md', 'ai-platform-jobs-describe.md', 'ai-platform-jobs-list.md',
    'ai-platform-jobs-stream-logs.md', 'ai-platform-jobs-submit.md', 'ai-platform-jobs-update.md', 'ai-platform-local.md',
    'ai-platform-locations.md', 'ai-platform-models.md', 'ai-platform-operations.md', 'ai-platform-predict.md', 'ai-platform-versions.md')}
BLOCK_CAUTION = {
    # #1273 r1 の Codex P0。例の説明は 1 つのリポジトリの branch pattern の変更だが、--repositories は一覧全体を置き換える
    ('gemini-code-repository-indexes-1.md', 'gcloud gemini code-repository-indexes repository-groups update'):
        'Caution (not in the official docs): the `--repositories` flag of this example replaces the whole list of repositories of the group (the help: '
        '"Set repositories to new value. List of repositories to group."), so the repositories that the flag does not name are removed from the group. '
        'For a group with more than one repository, check the current list first with `gcloud gemini code-repository-indexes repository-groups describe` '
        'for the same group, and name every repository to keep in `--repositories`; the help also has `--add-repositories` ("Add new value to '
        'repositories list.") and `--remove-repositories` ("Remove existing value from repositories list.") (see Notes).',
    # #1271 r14 の Codex P1。SYNOPSIS の `(--config=CONFIG --resource-pool-spec=...)` は「少なくとも一方」のグループ（GA の help と、
    # beta / alpha の `--help`（Google Cloud CLI 593.0.0、2026-11-27 に HOME を隔離して取得）が同じ文で述べる）
    ('ai-persistent-resources.md', 'gcloud ai persistent-resources create'):
        'Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at '
        'least one must be specified, as the help text below says ("resource pool specification." and "At least one of these must be specified:"); '
        'the examples pass only `--resource-pool-spec`.',
    ('ai-persistent-resources.md', 'gcloud beta ai persistent-resources create'):
        'Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at '
        'least one must be specified, as `gcloud beta ai persistent-resources create --help` of Google Cloud CLI 593.0.0 says ("resource pool '
        'specification." and "At least one of these must be specified:"), the same as the GA command; the examples of the GA command on this page pass '
        'only `--resource-pool-spec`.',
    ('ai-persistent-resources.md', 'gcloud alpha ai persistent-resources create'):
        'Note (not in the official docs): in the SYNOPSIS, `(--config=CONFIG --resource-pool-spec=[RESOURCE_POOL_SPEC,...])` is a group of which at '
        'least one must be specified, as `gcloud alpha ai persistent-resources create --help` of Google Cloud CLI 593.0.0 says ("resource pool '
        'specification." and "At least one of these must be specified:"), the same as the GA command; the examples of the GA command on this page pass '
        'only `--resource-pool-spec`.',
    # #1271 r5（ユーザー判断: 例は公式のまま、注意で案内）。根拠は Notes の _TJ_RETIRED
    ('ai-tuning-jobs.md', 'gcloud ai tuning-jobs create'):
        # #1271 r18 の Codex P1: リージョンの制約は、出典の supervised-tuning.md（Gemini モデルの supervised fine-tuning）が述べる範囲に限る
        'Caution (not in the official docs): the base model in these examples, `gemini-1.0-pro-002`, cannot be used for new jobs. For supervised '
        'fine-tuning of the Gemini models that `references/tuning/supervised-tuning.md` of this skill covers (Gemini 3.5 Flash, Gemini 3.5 Flash-Lite '
        'and Gemini 3.1 Flash-Lite), that page gives the supported endpoint for model tuning as "`us` and `eu` multi-region endpoints only", and '
        '`tuning-jobs create` of gcloud 593.0.0 rejects `--region=us` and `--region=eu`, so tune those models with the Gen AI SDK or the REST API '
        '(`references/tuning/use.md` of this skill; see Notes). The region limit is from that Gemini page; for other base models, such as the open '
        'model in the `--source-model` description, see their own tuning guides.',
    # #1269 r14 の Codex P1。同じページの create の例は --index-update-method を省略する（既定は batch-update）
    ('ai-indexes.md', 'gcloud ai indexes remove-datapoints'):
        'Caution (not in the official docs): this example is for an index created with `--index-update-method=stream-update`; for the setting at '
        'creation, see `--index-update-method` of `gcloud ai indexes create` (see Notes).',
    ('ai-indexes.md', 'gcloud ai indexes upsert-datapoints'):
        'Caution (not in the official docs): this example is for an index created with `--index-update-method=stream-update`; for the setting at '
        'creation, see `--index-update-method` of `gcloud ai indexes create` (see Notes).',
    # #1269 r10 の Codex P1。例のコマンドは変えない（--accept-eula を足すと、コピーしただけで EULA に同意したことになる）
    ('ai-model-garden.md', 'gcloud ai model-garden models deploy'):
        'Caution (not in the official docs): for a gated Hugging Face model, the Hugging Face account of the token must have been granted access to the '
        'model, and pass `--accept-eula` only after you have read the license of the model and agree to it (see Notes).',
}
# MARK のあるページは process() が PROSE / WARN を書かないため、iam_note() から書くページ別の Notes 行
# help の例が `<path-to-file>` を山括弧のまま残し、runnable form だけが括弧を外すページ（#1332 で main に手で入れた Caution 行と Notes の Corrected 行。
# 2026-12 の全再生成の計測で、この 7 ページ 8 ブロックの Caution 行が再生成で消える後退が見つかった）。
# help の前に Caution を置き（help はそのまま）、runnable form の Corrected 行に、シェルでの挙動と、ページの値（`<path-to-file>` / `PATH_TO_FILE`）を書く
_ANGLE_GENERIC_WHY = ('angle-bracket placeholders such as `<service-name>` are shell redirections when pasted into bash; '
                      'the runnable form writes them as upper-case placeholders (`SERVICE_NAME`)')
_ANGLE_PAGE_WHY = 'angle-bracket placeholders such as `<path-to-file>` are shell redirections when pasted into bash. In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` (such as the next flag, which the command then does not receive). The runnable form writes them as upper-case placeholders (`PATH_TO_FILE`), and a Caution line before the help text points to it'
_ANGLE_CAUTION = 'Caution (not in the official docs): do not paste the example in this help text as it is: its angle-bracket placeholders (`<path-to-file>`) are shell redirections. Use the runnable form after the help text, which writes them as `PATH_TO_FILE` (Notes).'
ANGLE_CAUTION_BLOCKS = {
    ('compute-instances-export.md', 'gcloud compute instances export'),
    ('compute-instances-update-from-file.md', 'gcloud compute instances update-from-file'),
    ('compute-instance-templates-3.md', 'gcloud compute instance-templates export'),
    ('compute-instance-templates-3.md', 'gcloud compute instance-templates import'),
    ('compute-forwarding-rules-import.md', 'gcloud compute forwarding-rules import'),
    ('compute-forwarding-rules-export.md', 'gcloud compute forwarding-rules export'),
    ('compute-network-firewall-policies-import-rules.md', 'gcloud compute network-firewall-policies import-rules'),
    ('compute-network-firewall-policies-export-rules.md', 'gcloud compute network-firewall-policies export-rules'),
}
ANGLE_CAUTION_PAGES = {_b[0] for _b in ANGLE_CAUTION_BLOCKS}
BLOCK_CAUTION.update({_b: _ANGLE_CAUTION for _b in ANGLE_CAUTION_BLOCKS})
PAGE_NOTES = {'ai-custom-jobs.md': [_LR_TREE]}
# undeploy-model の --deployed-model-id は、#1268 r6 から既存リソースの ID の一般の置き換え（id_replacements）が DEPLOYED_MODEL_ID にする。
# 値の出どころ（deployedModels[].id）の行はこのページに残す
PAGE_NOTES['ai-endpoints-1.md'] = [_EP_DMID]
# #1269 r2 の Codex P0（help 本文の誤記）。根拠は同梱 gcloud 593.0.0 の command_lib/ai/flags.py の help 文字列と、同じ gcloud でのパース結果
_IX_RMDP = ('Corrected from the official docs: the `--index-update-method` choices of `gcloud ai indexes create` say ``can update index with gcloud ai '
            'indexes update usingdatapoints files on Cloud Storage.`` (`batch-update`) and ``can update datapoints with upsert-datapoints and`delete-datapoints '
            'and will be applied nearly real-time.`` (`stream-update`). `GetIndexUpdateMethod` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0 joins '
            'its strings without a space (``\'... using\' \'datapoints files ...\'`` and ``\'... and\' \'`delete-datapoints` ...\'``), which leaves '
            '"usingdatapoints" and the unmatched backquote; and `gcloud ai indexes` has no `delete-datapoints` command (593.0.0: "Invalid choice: '
            '\'delete-datapoints\'."), while `remove-datapoints` removes datapoints (the only `*-datapoints` commands in `surface/ai/indexes/` are '
            '`upsert_datapoints` and `remove_datapoints`). This page writes "using datapoints files" and "with upsert-datapoints and remove-datapoints" '
            'there (Adapted)')
_MG_TRACK = ('Corrected from the official docs: the `--hugging-face-access-token` description of `gcloud ai model-garden models list-deployment-config` '
             'says "You can use the gcloud ai alpha/beta model-garden models list command", but the release track comes right after `gcloud`: '
             '`gcloud ai alpha ...` is rejected (Google Cloud CLI 593.0.0: "(gcloud.ai) Invalid choice: \'alpha\'."), while '
             '`gcloud alpha ai model-garden models list` and `gcloud beta ai model-garden models list` exist (both on this page). This page writes those '
             'two commands there with `--can-deploy-hugging-face-models` (in the SYNOPSIS of both): the `models list` DESCRIPTION says that it "lists '
             'either all models in Model Garden or all Hugging Face models supported by Model Garden", and its EXAMPLES give "To list Hugging Face models '
             'that can be deployed in Model Garden, run:" with `gcloud ai model-garden models list --can-deploy-hugging-face-models` (Adapted)')
_MMJ_FAT = ('Corrected from the official docs: the `--feature-attribution-thresholds` description of `gcloud ai model-monitoring-jobs create` and '
            '`update` gives the example `feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2` without the leading `--`, which gcloud reads as '
            'a positional argument (Google Cloud CLI 593.0.0: "unrecognized arguments: feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2 '
            '(did you mean \'--feature-attribution-thresholds\'?)"); this page writes `--feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2` '
            'there (Adapted)')
_CTR_CMD = ('Corrected from the official docs: the `--container-args` description says "If not specified and no --command is provided", but the '
            'command has no `--command` flag; the flag that sets the entrypoint is `--container-command` (SYNOPSIS; Google Cloud CLI 593.0.0: '
            '"unrecognized arguments: --command=... (did you mean \'--container-command\'?)"), so this page writes `--container-command` there '
            '(Adapted)')
_PR_RPS = ('Corrected from the official docs: the `--resource-pool-spec` description of `gcloud ai persistent-resources create` ends with '
           '"Example: --worker-pool-spec=replica-count=1,machine-type=n1-highmem-2", the flag name of `gcloud ai custom-jobs create`; '
           '`persistent-resources create` has no `--worker-pool-spec` flag (Google Cloud CLI 593.0.0: "unrecognized arguments: '
           '--worker-pool-spec=... (did you mean \'--resource-pool-spec\'?)"), so this page writes `--resource-pool-spec=` in that example (Adapted)')
_TJ_OPEN = ('Corrected from the official docs: the GA `gcloud ai tuning-jobs create` help mentions `--custom-base-model` (the `--source-model` '
            'description: "also pass ``--custom-base-model``.") and `--learning-rate` (the `--learning-rate-multiplier` description: "Mutually exclusive '
            'with --learning-rate."), but the GA command has neither flag (Google Cloud CLI 593.0.0: "unrecognized arguments: --custom-base-model=..." and '
            '"--learning-rate=..."; the beta and alpha commands accept both). `surface/ai/tuning_jobs/create.py` says "Open-model-only flags '
            '(`--learning-rate`, `--custom-base-model`, `--output-uri`, `--tuning-mode`, `--batch-size`) are restricted to v1beta1 in the proto, so they '
            'are only exposed in BETA/ALPHA tracks." This page adds "(beta / alpha only: gcloud beta ai tuning-jobs create or gcloud alpha ai '
            'tuning-jobs create; GA rejects it as an unrecognized argument)" after each of the two flags there (Adapted)')
# 固定 ID の Corrected 行（上の「Existing resources that the examples name with fixed numeric IDs ...」）に足すページ別の句。
# 行を増やさずに、フラグ説明の中の例（HELP_TEXT_FIXES）で置き換えた ID もその行で説明する（#1269 r3 の追加指摘）
ID_NOTE_EXTRA = {
    'ai-model-monitoring-jobs.md': (
        ' The `deployedModelId` values in the YAML examples of the `--monitoring-config-from-file` descriptions (`create` and `update`; '
        '`5251549009234886656` and `2945706000021192704`) name existing deployed models, so they are written as `DEPLOYED_MODEL_ID_1` and '
        '`DEPLOYED_MODEL_ID_2` (two placeholders, because the example configures two different deployed models). The value is the '
        '`deployedModels[].id` in the output of `gcloud ai endpoints describe` (`GoogleCloudAiplatformV1Endpoint.deployedModels` and '
        '`GoogleCloudAiplatformV1DeployedModel.id` in the Discovery document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14).'),
}
# 同じ型（GA の help が他トラック・他コマンドにしか無いフラグを案内する）を #1269 r2 の機械走査で見つけたもの。help 本文は verbatim のまま Notes だけを足す
_VS_SCANN = ('Corrected from the official docs: the `--dense-scann-target-recall` description of the GA `gcloud vector-search collections data-objects '
             'search` says it "Cannot be combined with --dense-scann-search-leaves-pct or --dense-scann-initial-candidate-count.", but the GA command has '
             'neither flag (Google Cloud CLI 593.0.0: "unrecognized arguments: --dense-scann-search-leaves-pct=..." and '
             '"--dense-scann-initial-candidate-count=..."; `gcloud beta vector-search collections data-objects search` accepts both). '
             '`surface/vector_search/collections/data_objects/search.py` adds the two flags (the "Low-level Dense ScaNN Overrides" group) only when the '
             'release track is BETA (the beta SYNOPSIS is on `vector-search-collections-data-objects-2.md`). This page adds "(beta only)" after each of the '
             'two flags there (Adapted)')
_AIP_MIU = ('Corrected from the official docs (the help text above is verbatim): the `--runtime-version` description says "Must be specified unless '
            '--master-image-uri is specified instead.", the text that `RUNTIME_VERSION` in `command_lib/ml_engine/flags.py` of Google Cloud CLI 593.0.0 '
            'shares among commands. Of the commands on this page, only `gcloud ai-platform jobs submit training` has `--master-image-uri`; '
            '`gcloud ai-platform jobs submit prediction` has no such flag in any release track (593.0.0: "unrecognized arguments: --master-image-uri=...")')
_AIP_MIU_V = ('Corrected from the official docs (the help text above is verbatim): the `--runtime-version` description of `gcloud ai-platform versions create` '
              'says "Must be specified unless --master-image-uri is specified instead.", the text that `RUNTIME_VERSION` in `command_lib/ml_engine/flags.py` '
              'of Google Cloud CLI 593.0.0 shares with `gcloud ai-platform jobs submit training`. `versions create` has no `--master-image-uri` flag '
              '(593.0.0: "unrecognized arguments: --master-image-uri=..."); the beta and alpha commands take a custom container with `--image` '
              '(their SYNOPSIS is on this page)')
PAGE_NOTES['ai-platform-jobs-submit.md'] = [_AIP_MIU]
_LANG_SUP = ('Source inconsistency: the help descriptions list the supported languages as "Currently English, Spanish, and Japanese are supported." '
             '(`analyze-entities`, `analyze-sentiment`, `analyze-syntax`) and "Currently only English is supported for this feature." '
             '(`analyze-entity-sentiment`, `classify-text`). The Natural Language Language Support page lists `zh`, `zh-Hant`, `en`, `fr`, `de`, `it`, '
             '`ja`, `ko`, `pt`, `ru`, `es` for syntactic analysis and entity analysis; `ar`, `zh`, `zh-Hant`, `nl`, `en`, `fr`, `de`, `id`, `it`, `ja`, '
             '`ko`, `pt`, `es`, `th`, `tr`, `vi` for sentiment analysis; `en`, `ja`, `es` for entity sentiment analysis; and `en` only for the V1 '
             'content classification model that `classify-text` uses (https://docs.cloud.google.com/natural-language/docs/languages, retrieved 2026-11-28). '
             'Check that page for the current list')
PAGE_NOTES['ml-language.md'] = [_LANG_SUP]
_SPEECH_LR = ('Corrected from the official docs: the description says "Get a transcript of audio up to 80 minutes in length." The Speech-to-Text v1 '
              'requests page says "Use asynchronous requests for audio data of any duration up to 480 minutes." and "You can use asynchronous speech '
              'recognition with audio of any length up to 480 minutes." (https://docs.cloud.google.com/speech-to-text/docs/v1/speech-to-text-requests, '
              'retrieved 2026-11-28); the GA command calls `speech/v1` `LongRunningRecognize` ("This command uses the speech/v1 API.")')
PAGE_NOTES['ml-speech-recognize-long-running.md'] = [_SPEECH_LR]
PAGE_NOTES['ai-platform-versions.md'] = [_AIP_MIU_V]
_SPEECH_SR = ('Corrected from the official docs (the help text above is verbatim except the corrected value): the second example of '
              '`gcloud ml speech recognize` writes `--sample-rate=2200` together with `--encoding=OGG_OPUS`. The Speech-to-Text encoding page says of '
              '`OGG_OPUS` "Sample rate must be one of 8000 Hz, 12000 Hz, 16000 Hz, 24000 Hz, or 48000 Hz" '
              '(https://docs.cloud.google.com/speech-to-text/docs/encoding, retrieved 2026-11-28); the example uses 16000. Set the sample rate of your audio')
_VISION_LH = ('Corrected from the official docs (the help text above is verbatim except the added argument): the language hints example '
              '(`gcloud ml vision {command} --language-hints ja,ko`) passes no image, although the SYNOPSIS requires the positional `IMAGE_PATH`; '
              'the example adds `IMAGE_PATH`')
_LANG_CT_MIN = ('Corrected from the official docs (the help text above is verbatim except the corrected example): the first `classify-text` example is '
                "`$ gcloud ml language classify-text --content='Long Political Text.'` (\"To classify text in raw content 'Long Political Text.':\"). "
                'That text has three words; the Natural Language classifying content page says "You must supply a text block (document) with at least twenty '
                'tokens (words) to the `classifyText` method when using the V1 model" (https://docs.cloud.google.com/natural-language/docs/classifying-text, '
                'retrieved 2026-11-28), and `ClassifyTextRequest.classificationModelOptions` in `language.v1.json` says "Defaults to v1 options if not '
                'specified." (the GA command calls `language/v1` and sets no model option). The example uses the English text of that page\'s REST sample')
_LANG_CT_JA = ('Corrected from the official docs (the help text above is verbatim except the corrected example): the third `classify-text` example is '
               '"To classify text in a remote file \'gs://bucket_name/mycontent.html\' for Japanese language:" with `--language=ja-JP`, although the '
               'description says "Currently only English is supported for this feature." The GA command calls `language/v1` `classifyText` without '
               '`classificationModelOptions`, which defaults to the V1 model, and the Language Support page lists only English (`en`) for the V1 '
               'classification model (Japanese only for the V2 model, which this command does not select). The example uses English (`en-US`); '
               'for Japanese, call `documents:classifyText` with `classificationModelOptions.v2Model` (see the classifying content guide of this skill)')
HELP_TEXT_FIXES = {
    'ml-language.md': [
        ("raw content 'Long Political Text.':", "raw content (at least twenty words):",
         'the first `classify-text` example passes an English text of at least twenty words instead of `Long Political Text.` (Notes)', _LANG_CT_MIN),
        ("--content='Long Political Text.'", "--content='Google, headquartered in Mountain View, unveiled the new Android phone at the Consumer Electronic Show. Sundar Pichai said in his keynote that users love their new Android phones.'", ''),
        ("for\n    Japanese language:\n\n        $ gcloud ml language classify-text \\\n            --content-file='gs://bucket_name/mycontent.html' \\\n            --content-type=HTML --language=ja-JP",
         "for\n    English language:\n\n        $ gcloud ml language classify-text \\\n            --content-file='gs://bucket_name/mycontent.html' \\\n            --content-type=HTML --language=en-US",
         'the third `classify-text` example uses English (`--language=en-US`) instead of Japanese, which the V1 classification model does not support (Notes)', _LANG_CT_JA),
    ],
    'ml-speech-recognize.md': [
        ('--language-code=es-ES --sample-rate=2200 --hints=Bueno', '--language-code=es-ES --sample-rate=16000 --hints=Bueno',
         'the second example passes `--sample-rate=16000` instead of `2200`, which is not a sample rate that `OGG_OPUS` supports (Notes)', _SPEECH_SR),
    ],
    'ml-vision-detect-document.md': [
        ('$ gcloud ml vision detect-document --language-hints ja,ko', '$ gcloud ml vision detect-document IMAGE_PATH --language-hints ja,ko',
         'the language hints example passes the required `IMAGE_PATH` (Notes)', _VISION_LH.format(command='detect-document')),
    ],
    'ml-vision-detect-text.md': [
        ('$ gcloud ml vision detect-text --language-hints ja,ko', '$ gcloud ml vision detect-text IMAGE_PATH --language-hints ja,ko',
         'the language hints example passes the required `IMAGE_PATH` (Notes)', _VISION_LH.format(command='detect-text')),
    ],
    'agent-identity-auth-providers-create.md': [(
        '/projects/{PROJECT_ID}/locations/{LOCATIONS}/reasoningEngines/{ID}',
        '/projects/{PROJECT_NUMBER}/locations/{LOCATIONS}/reasoningEngines/{ID}',
        'the example principal in the `--workload-ids` description writes the project number (`{PROJECT_NUMBER}`) instead of `{PROJECT_ID}`, '
        'as the Agent identity page does (Notes)')],
    # bindings create の例は、--auth-provider-binding に Agent Identity の auth provider ではなく `connectors/` のパスを、
    # --source-identifier / --target-identifier に公式の agent identifier の形式と異なる接頭辞（`my-agent-1`）を渡す（#1266 の Codex P1）。
    # 根拠は同梱 gcloud 593.0.0 の定義（surface/agent_registry/bindings/_partials/_create_ga.yaml・_create_alpha.yaml のフラグ説明、
    # generated_clients/apis/agentregistry/v1 の AuthProviderBinding、agentidentity v1 / v1alpha の resources.py に authProviders のみ、
    # surface/agent_identity/connectors は iamconnectors.projects.locations.connectors）と、Agent Registry の identifiers ページ（2026-11-26 取得）
    'ai-custom-jobs.md': [
        # cancel / create の説明文の「under project example」は、#1269 r6 から変更系の例の一般の規則（_adapt_examples）が PROJECT_ID にする
        ('--requirements=pandas,scipy>=1.3.0', "--requirements='pandas,scipy>=1.3.0'",
         'the first `local-run` example single-quotes the `--requirements` value, which the shell would otherwise read as an output redirection (Notes)', _LR_REQ),
        ("specify the 'work-dir' flag", "specify the 'local-package-path' flag",
         "the DESCRIPTION names the 'local-package-path' flag instead of 'work-dir', which is not a flag of this command (Notes)", _LR_WORKDIR),
        ('path to the work-dir and under it', 'path to the local-package-path and under it', '', _LR_WORKDIR),
        ('e.g. --python-package-uri=path1,path2', 'e.g. --python-package-uris=path1,path2',
         'the `--python-package-uris` description gives its example with the flag name `--python-package-uris`, not the singular form that gcloud 593.0.0 rejects (Notes)',
         _CJ_PPU),
        ('workerPoolSpecs:\n                machineSpec:', 'workerPoolSpecs:\n              - machineSpec:',
         'the YAML example in the `--config` description writes `workerPoolSpecs` as a list (`- machineSpec:`), as the API schema defines it (Notes)', _CJ_WPS),
        ('gcr.io/ucaip-test/ucaip-training-test', 'IMAGE_URI',
         'the example and the flag descriptions use the placeholder `IMAGE_URI` instead of the fixed test image `gcr.io/ucaip-test/ucaip-training-test`; '
         'specify an image that you have checked (Notes)', _CJ_IMG),
        ('--base-image=gcr.io/my/image -- --my-arg bar --enable_foo', '--executor-image-uri=gcr.io/my/image -- --my-arg bar --enable_foo',
         'the example in the `[-- ARGS ...]` description passes the required `--executor-image-uri` instead of `--base-image`, which gcloud 593.0.0 rejects (Notes)',
         _LR_BASEIMG),
        # 上の --base-image の訂正の結果も含めて置き換えるため、この順に置く（#1267 r5 の Codex P1: create と表記をそろえる）
        ('--executor-image-uri=gcr.io/my/image', '--executor-image-uri=IMAGE_URI',
         'the `local-run` examples use the placeholder `IMAGE_URI` for the container image, as the `create` example does (Notes)', _CJ_IMG),
        ('--executor-image-uri=gcr.io/my/custom-training-image', '--executor-image-uri=IMAGE_URI', '', _CJ_IMG),
    ],
    'ai-platform-explain.md': [
        ('$ gcloud beta ai-platform explain explain --model=', '$ gcloud beta ai-platform explain --model=',
         'the example passes the command name once (Notes)', _AIP_EXPLAIN),
    ],
    'ai-tensorboards.md': [
        ('$ gcloud ai tensorboards create --display-name="my tensorboard" \\\n            --project=PROJECT_ID\n\n',
         '$ gcloud ai tensorboards create --display-name="my tensorboard" \\\n            --project=PROJECT_ID \\\n            --region=REGION\n\n',
         'the `create` examples add `--region=REGION`, and the ones with `--description` and `--labels` also `--display-name=DISPLAY_NAME`, which the SYNOPSIS requires (Notes)',
         _TB_FIX),
        ('$ gcloud ai tensorboards create --description="my description" \\\n            --project=PROJECT_ID\n\n',
         '$ gcloud ai tensorboards create --display-name=DISPLAY_NAME --description="my description" \\\n            --project=PROJECT_ID \\\n            --region=REGION\n\n',
         '', _TB_FIX),
        # 繰り返しの --labels を 1 つにまとめた後（_merge_repeated）の形に当てる
        ('$ gcloud ai tensorboards create --labels="label1=value1,label2=value2" \\\n            --project=PROJECT_ID',
         '$ gcloud ai tensorboards create --display-name=DISPLAY_NAME --labels="label1=value1,label2=value2" \\\n            --project=PROJECT_ID \\\n            --region=REGION',
         '', _TB_FIX),
        # 短い ID の `describe` の例の --region は、#1271 r1 から読み取り専用の例の一般の規則（missing_resource_attrs）が足す
        ('$ gcloud ai tensorboards list\n', '$ gcloud ai tensorboards list --region=REGION\n',
         'the `list` example adds `--region=REGION` (Notes)', _TB_FIX),
    ],
    'ai-tensorboard-runs.md': [
        # #1269 r9 から --tensorboard-id の数値は TENSORBOARD_ID に置き換わった後に当てる
        ('--tensorboard-id=TENSORBOARD_ID \\\n          --description="my description" --labels="label1=value1,label2=value2"',
         '--tensorboard-id=TENSORBOARD_ID \\\n          --display-name=DISPLAY_NAME --description="my description" --labels="label1=value1,label2=value2"',
         'the second `create` example adds `--display-name=DISPLAY_NAME`, which the SYNOPSIS requires (Notes)', _TBR_DN),
        # #1271 r8 から、親の実験名は固定の名前の規則で TENSORBOARD_EXPERIMENT_ID になった後に当てる
        ('/experiments/TENSORBOARD_EXPERIMENT_ID \\\n            --tensorboard-run-id=my-tensorboard-run',
         '/experiments/TENSORBOARD_EXPERIMENT_ID \\\n            --display-name=DISPLAY_NAME --tensorboard-run-id=my-tensorboard-run',
         'the third `create` example adds `--display-name=DISPLAY_NAME`, which the SYNOPSIS requires (Notes)', _TBR_DN),
    ],
    'mldiagnostics-machine-learning-run.md': [
        # #1269 r9 から help の折り返し（`clusters/\\` の後の改行）は _join_midtoken が先に結合する
        ('mldiag-prod-gke-cluster \\\n            projects/PROJECT_ID/locations/us-central1/clusters/mldiag-prod-gke-cluster --gke-namespace',
         'mldiag-prod-gke-cluster --project=PROJECT_ID --gke-namespace',
         'the `gcloud-cli-run-id-01` example passes the `--gke-cluster-name` value once and names the target project with `--project=PROJECT_ID` (Notes)', _MLR_GKE),
    ],
    'ai-indexes.md': [
        ('--encryption-kms-key-name=kms-key-name', '--encryption-kms-key-name=' + _KMS_PH,
         'the `create` example passes the full resource name of a key to `--encryption-kms-key-name`, the form that the flag description gives, also in its description (Notes)',
         _IX_KMS),
        ('with KMS key kms-key-name, run:', 'with KMS key ' + _KMS_PH + ', run:', '', _IX_KMS),
        ('$ gcloud ai indexes update --display-name=new-name', '$ gcloud ai indexes update INDEX_ID --display-name=new-name',
         'the `update` example passes the `INDEX` positional argument that the SYNOPSIS requires (as `INDEX_ID`), also in its description (Notes)', _IX_UPD),
        ('To update index 123 under project PROJECT_ID in', 'To update index INDEX_ID under project PROJECT_ID in', '', _IX_UPD),
        ('--datapoint-ids=example1,example2', '--datapoint-ids=DATAPOINT_ID_1,DATAPOINT_ID_2',
         'the `remove-datapoints` example names the datapoints to remove with placeholders (`DATAPOINT_ID_1,DATAPOINT_ID_2`), and its description '
         'names the index as `INDEX_ID`, as the command does (Notes)', _IX_RMIDS),
        ("To remove datapoints from an index '123', run:", "To remove datapoints from an index 'INDEX_ID', run:", '', _IX_RMIDS),
        ("To upsert datapoints into an index '123', run:", "To upsert datapoints into an index 'INDEX_ID', run:",
         'the description of the `upsert-datapoints` example names the index as `INDEX_ID`, as the command does (Notes)', _IX_RMIDS),
        ('List of index datapoint ids to be removed from the index.\n\n       --datapoints-from-file=DATAPOINTS_FROM_FILE\n'
         '          Path to a local JSON file that contains the data points that need to\n          be added to the index.',
         'List of index datapoint ids to be removed from the index.\n\n       --datapoints-from-file=DATAPOINTS_FROM_FILE\n'
         '          Path to a local JSON file that lists the IDs of the data points to be\n'
         '          removed from the index, as a JSON array of strings (for example,\n'
         '          ["DATAPOINT_ID_1", "DATAPOINT_ID_2"]).',
         'the `--datapoints-from-file` description says that the file lists the IDs of the datapoints to remove, as the command reads it (Notes)', _IX_RMF),
        ('upsert-datapoints and`delete-datapoints', 'upsert-datapoints and remove-datapoints',
         'the `stream-update` choice of `--index-update-method` names the `remove-datapoints` command instead of `delete-datapoints`, which does not exist, '
         'and both choices of `--index-update-method` have the spaces that the source string drops (Notes)', _IX_RMDP),
        ('gcloud ai indexes update usingdatapoints', 'gcloud ai indexes update using datapoints', '', _IX_RMDP),
    ],
    'ai-model-garden.md': [
        ('gs://-model-garden-public-us/llama3.1/Meta-Llama-3.1-8B-Instruct', 'gs://BUCKET_NAME/PATH_TO_WEIGHTS',
         'the Custom Weights example in the `--model` description uses the placeholder `gs://BUCKET_NAME/PATH_TO_WEIGHTS` instead of an invalid bucket name (Notes)',
         _MG_GCS),
        ('To deploy a Model Garden model google/gemma2/gemma2-9b under project', 'To deploy a Model Garden model google/gemma2@gemma-2-9b under project',
         'the description of the first `deploy` example names the model as the command passes it (`google/gemma2@gemma-2-9b`) (Notes)', _MG_GCS),
        ('the gcloud ai alpha/beta model-garden\n        models list command to find out which ones are verified by Model\n        Garden.',
         'the gcloud alpha ai model-garden\n        models list --can-deploy-hugging-face-models or gcloud beta ai\n        model-garden models list '
         '--can-deploy-hugging-face-models command to\n        find out which ones are verified by Model Garden.',
         'the `--hugging-face-access-token` description names `gcloud alpha ai model-garden models list --can-deploy-hugging-face-models` and '
         '`gcloud beta ai model-garden models list --can-deploy-hugging-face-models`, with the release track right after `gcloud` (Notes)', _MG_TRACK),
        ('no --command is provided', 'no --container-command is provided',
         'the `--container-args` description names the `--container-command` flag instead of `--command`, which is not a flag of this command (Notes)', _CTR_CMD),
    ],
    'ai-models.md': [
        ('no --command is provided', 'no --container-command is provided',
         'the `--container-args` description names the `--container-command` flag instead of `--command`, which is not a flag of this command (Notes)', _CTR_CMD),
    ],
    'ai-model-monitoring-jobs.md': [
        ("- deployedModelId: '5251549009234886656'", "- deployedModelId: 'DEPLOYED_MODEL_ID_1'",
         'the YAML example in the `--monitoring-config-from-file` description names the existing deployed models with placeholders '
         '(`DEPLOYED_MODEL_ID_1`, `DEPLOYED_MODEL_ID_2`) (Notes)'),
        ("- deployedModelId: '2945706000021192704'", "- deployedModelId: 'DEPLOYED_MODEL_ID_2'", ''),
        ('For example:\n            feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2',
         'For example:\n            --feature-attribution-thresholds=feat1=0.1,feat2,feat3=0.2',
         'the example in the `--feature-attribution-thresholds` description writes the flag with its leading `--` (Notes)', _MMJ_FAT),
    ],
    'ai-persistent-resources.md': [
        ('Example: --worker-pool-spec=replica-count=1,machine-type=n1-highmem-2', 'Example: --resource-pool-spec=replica-count=1,machine-type=n1-highmem-2',
         'the example in the `--resource-pool-spec` description uses the flag name `--resource-pool-spec` instead of `--worker-pool-spec`, which is not a flag of this command (Notes)',
         _PR_RPS),
    ],
    'ai-hp-tuning-jobs.md': [
        ('$ gcloud ai hp-tuning-jobs stream-logs stream-logs HP_TUNING_JOB', '$ gcloud ai hp-tuning-jobs stream-logs HP_TUNING_JOB --region=REGION --project=PROJECT_ID',
         'the `stream-logs` example passes the job once and adds `--region=REGION`, which the SYNOPSIS requires, and the project (`--project=PROJECT_ID`) (Notes)', _HP_SL),
        ('imageUri: gcr.io/ucaip-test/ucaip-training-test', 'imageUri: IMAGE_URI',
         'the YAML example in the `--config` description uses the placeholder `IMAGE_URI` instead of the fixed test image '
         '`gcr.io/ucaip-test/ucaip-training-test`; specify an image that you have checked (Notes)', _HP_IMG),
    ],
    'ai-index-endpoints.md': [
        # undeploy-index の行は deploy-index と同じ値を使うため、前後の文字列で区別して先に置き換える
        ('--region=us-central1 --deployed-index-id=deployed-index-345', '--region=us-central1 --deployed-index-id=DEPLOYED_INDEX_ID',
         'the `undeploy-index` example names the existing deployed index with the `DEPLOYED_INDEX_ID` placeholder, also in its description (Notes)', _IE_DID),
        ('deployed-index deployed-index-345', 'deployed-index DEPLOYED_INDEX_ID', '', _IE_DID),
        ('--deployed-index-id=deployed-index-345', '--deployed-index-id=deployed_index_345',
         'the deployed index ID uses underscores instead of hyphens, as the API requires (Notes)', _IE_DID),
        ('--deployed-index-id=deployed-index-123', '--deployed-index-id=DEPLOYED_INDEX_ID',
         'the `mutate-deployed-index` example names the existing deployed index with the `DEPLOYED_INDEX_ID` placeholder, also in its description (Notes)', _IE_DID),
        ('deployed index deployed-index-123', 'deployed index DEPLOYED_INDEX_ID', '', _IE_DID),
        ('--allowed-issuers=issuer1,issuer2', '--allowed-issuers=' + ','.join(_ISS),
         'the `mutate-deployed-index` example passes service accounts to `--allowed-issuers`, the format that the flag description requires, also in its description (Notes)',
         _IE_ISS),
        ('JWT issuers issuer1 and issuer2', 'JWT issuers ' + _ISS[0] + ' and ' + _ISS[1], '', _IE_ISS),
        ('$ gcloud ai index-endpoints update --display-name=new-name', '$ gcloud ai index-endpoints update INDEX_ENDPOINT_ID --display-name=new-name',
         'the `update` example passes the `INDEX_ENDPOINT` positional argument that the SYNOPSIS requires (as `INDEX_ENDPOINT_ID`), also in its description (Notes)', _IE_UPD),
        ('index endpoint 123 under project PROJECT_ID in', 'index endpoint INDEX_ENDPOINT_ID under project PROJECT_ID in', '', _IE_UPD),
        ('gcloud ai index-endpoints update 123 --display-name=new-name', 'gcloud ai index-endpoints update INDEX_ENDPOINT_ID --display-name=new-name', '', _IE_UPD),
        ('projects/123/global/networks/test-network', 'projects/PROJECT_NUMBER/global/networks/NETWORK',
         'the `create` example and its description write the peered network as `projects/PROJECT_NUMBER/global/networks/NETWORK`, the format of the '
         '`network` field in the API (Notes)', _IE_NET),
    ],
    'agent-registry-bindings.md': [
        # #1271 r8 から、`connectors/my-connector` は固定の名前の規則で `connectors/CONNECTOR_ID` になった後に当てる
        ('us-central1/connectors/CONNECTOR_ID', 'us-central1/authProviders/AUTH_PROVIDER_ID',
         'the `create` example passes an auth provider (`.../authProviders/AUTH_PROVIDER_ID`) to `--auth-provider-binding`, the format that the flag description gives: '
         'the resource name of an `AuthProvider`, listed by `gcloud agent-identity auth-providers list --location=LOCATION` (Notes)',
         _BIND_AP),
        # help 本文の値の途中の折り返しは、#1269 r9 から _join_midtoken が先に結合するため、結合済みの形だけを置き換える（runnable form も同じ形）
        ('urn:agent:my-agent-1:projects:123:locations:us-central1:aiplatform:reasoningEngines:123', 'SOURCE_AGENT_URN',
         'the `create` example passes the placeholders `SOURCE_AGENT_URN` and `TARGET_AGENT_URN` for the agent identifiers: take each from the `agentId` field '
         'that `gcloud agent-registry agents list --location=LOCATION` or `agents describe` prints for the registered agent (Notes)',
         _BIND_URN),
        ('urn:agent:my-agent-2:projects:123:locations:us-central1:aiplatform:reasoningEngines:456', 'TARGET_AGENT_URN', '', _BIND_URN),
    ],
}

# #1269 r4 の Codex P1。HELP_TEXT_FIXES の上の定義に、ページ別の訂正を足す（ページの既存の訂正の後に当てる）
# --container-health-probe-exec / --container-startup-probe-exec は type=arg_parsers.ArgList()（command_lib/ai/flags.py）。
# 同梱 gcloud 593.0.0 の ArgList()('cat,/tmp/healthy') は ['cat', '/tmp/healthy']、help の書き方 '["cat", "/tmp/healthy"]' は
# ['["cat"', ' "/tmp/healthy"]'] になる
_PROBE = ('Corrected from the official docs: the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions say "An example of this '
          'argument would be ["cat", "/tmp/healthy"].", but both flags are comma-separated lists (`[HEALTH_PROBE_EXEC,...]` / `[STARTUP_PROBE_EXEC,...]` in the '
          'SYNOPSIS; `type=arg_parsers.ArgList()` in `command_lib/ai/flags.py` of Google Cloud CLI 593.0.0): `ArgList()` turns `cat,/tmp/healthy` into the '
          'two-element list `cat`, `/tmp/healthy`, while it turns the JSON-style value into the elements `["cat"` and ` "/tmp/healthy"]`. This page writes '
          '`cat,/tmp/healthy` there (Adapted)')
_PROBE_FIX = ('this argument would be ["cat", "/tmp/healthy"].', 'this argument would be cat,/tmp/healthy.',
              'the `--container-health-probe-exec` and `--container-startup-probe-exec` descriptions give their example as the comma-separated list '
              '`cat,/tmp/healthy` that the flags take (Notes)', _PROBE)
_MU_UP = ('Corrected from the official docs: the `upload` example passes a fixed container image (`--container-image-uri="gcr.io/example/my-image"`) and a '
          'fixed Cloud Storage path (`--artifact-uri=\'gs://bucket/path\'`, in a bucket named `bucket`); this page writes the placeholders of the SYNOPSIS, '
          '`CONTAINER_IMAGE_URI` and `ARTIFACT_URI`, there (Adapted). Specify an image and a path that you have checked')


def _gs_note(where, olds):
    """固定のバケット名を BUCKET_NAME にしたページの Corrected 行（#1269 r4 の Codex P1）。"""
    return ('Corrected from the official docs: ' + where + ' name Cloud Storage buckets with fixed names ('
            + ', '.join(f'`{o}`' for o in olds) + '). Bucket names are global, so a copied command or file could read or write a same-named bucket '
            'that someone else owns; this page writes the placeholder `BUCKET_NAME` for the bucket and keeps the rest of the path (Adapted)')


_GS_MMJ = _gs_note('the `create` example (`--gcs-uris`) and the YAML examples of the `--monitoring-config-from-file` descriptions (`create` and `update`)',
                   ['gs://test-bucket/dataset.csv', 'gs://fake-bucket/training_data.csv'])
_GS_TJ = _gs_note('the `create` examples (`--training-dataset-uri` and `--validation-dataset-uri`)',
                  ['gs://my-bucket/training.jsonl', 'gs://my-bucket/validation.jsonl'])
_GS_JST = _gs_note('the two examples in the DESCRIPTION of `gcloud ai-platform jobs submit training` (`--staging-bucket`) and the JSON and YAML '
                   'examples of its `--config` description (`packageUris`)', ['gs://my-bucket', 'gs://my/package/path']) + (
    '. `--staging-bucket` checks the bucket name when the command is parsed (Google Cloud CLI 593.0.0 rejects `gs://BUCKET_NAME` with "Invalid bucket '
    'name [BUCKET_NAME]: Bucket names must contain only lowercase letters, numbers, dashes (-), underscores (_), and dots (.)."), so replace '
    '`BUCKET_NAME` with the name of your bucket before running the examples')
_GS_VER = _gs_note('the YAML example of the `--config` description of `gcloud ai-platform versions create` (`deploymentUri`; the bucket there is named `path`)',
                   ['gs://path/to/source'])
_GS_MLR = _gs_note('the `create` and `update` examples (`--gcs-path`) and the description of the second `create` example',
                   ['gs://diagon-prod-data-bucket', 'gs://diagon-prod-data-bucket/my-parent-directory'])
_GS_VSE = _gs_note('the `export-data-objects` example (`--gcs-destination-export-uri`)', ['gs://my-bucket/export/'])
_GS_VSI = _gs_note('the `import-data-objects` example (`--gcs-import-contents-uri` and `--gcs-import-error-uri`)',
                   ['gs://my-bucket/contents/', 'gs://my-bucket/errors/'])
_GS_PART = 'names the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes)'
_GS_PARTS = 'name the Cloud Storage bucket with the placeholder `BUCKET_NAME` (Notes)'
for _pg, _fx in {
    'ai-model-garden.md': [_PROBE_FIX],
    'ai-models.md': [
        _PROBE_FIX,
        ('--container-image-uri="gcr.io/example/my-image"', '--container-image-uri=CONTAINER_IMAGE_URI',
         'the `upload` example passes the placeholders `CONTAINER_IMAGE_URI` and `ARTIFACT_URI` of the SYNOPSIS (Notes)', _MU_UP),
        ("--artifact-uri='gs://bucket/path'", '--artifact-uri=ARTIFACT_URI', '', _MU_UP),
    ],
    'ai-model-monitoring-jobs.md': [
        ('--gcs-uris=gs://test-bucket/dataset.csv', '--gcs-uris=gs://BUCKET_NAME/dataset.csv', 'the `create` example ' + _GS_PART, _GS_MMJ),
        ('- gs://fake-bucket/training_data.csv', '- gs://BUCKET_NAME/training_data.csv',
         'the YAML example in the `--monitoring-config-from-file` description ' + _GS_PART, _GS_MMJ),
    ],
    'ai-tuning-jobs.md': [('=gs://my-bucket/', '=gs://BUCKET_NAME/', 'the `create` examples ' + _GS_PARTS, _GS_TJ)],
    'ai-platform-jobs-submit.md': [
        ('--staging-bucket gs://my-bucket \\', '--staging-bucket gs://BUCKET_NAME \\', 'the examples in the DESCRIPTION ' + _GS_PARTS, _GS_JST),
        ('gs://my/package/path', 'gs://BUCKET_NAME/package/path', 'the JSON and YAML examples in the `--config` description ' + _GS_PARTS, _GS_JST),
    ],
    'ai-platform-versions.md': [
        ('deploymentUri: gs://path/to/source', 'deploymentUri: gs://BUCKET_NAME/path/to/source',
         'the YAML example in the `--config` description ' + _GS_PART, _GS_VER),
    ],
    'mldiagnostics-machine-learning-run.md': [
        ('captured under gs://diagon-prod-data-bucket/', 'captured under gs://BUCKET_NAME/',
         'the description of the second example names the bucket `BUCKET_NAME` as its command does (Notes)', _GS_MLR),
        ('gs://diagon-prod-data-bucket', 'gs://BUCKET_NAME', 'the `--gcs-path` values ' + _GS_PARTS, _GS_MLR),
    ],
    'vector-search-collections-export-data-objects.md': [('=gs://my-bucket/', '=gs://BUCKET_NAME/', 'the example ' + _GS_PART, _GS_VSE)],
    'vector-search-collections-import-data-objects.md': [('=gs://my-bucket/', '=gs://BUCKET_NAME/', 'the example ' + _GS_PART, _GS_VSI)],
}.items():
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(_fx)
# #1269 r5 / r8 の Codex P1 / P2: help 本文の説明が、ほかのコマンドから写した文になっている型。r5 では Notes の Corrected 行だけにしたが、
# r8 で help 本文の文も直して Adapted にした（remove-datapoints の --datapoints-from-file と同じ扱い）。置き換えの文は、同じ help の
# NAME / DESCRIPTION の正しい文に合わせる。根拠は同梱 gcloud 593.0.0 の surface の定義と、同じ help の POSITIONAL ARGUMENTS・フラグ説明
_OPS_DESC = ('Corrected from the official docs: the NAME line of `gcloud ai operations describe` (GA, beta and alpha) says that it "gets detailed index '
             'information about the given operation id", the summary of `gcloud ai indexes describe` ("gets detailed index information about the given '
             'index id"; `surface/ai/operations/describe.py` of Google Cloud CLI 593.0.0 has the same docstring). The command describes the operation that '
             '`OPERATION` names: POSITIONAL ARGUMENTS gives "Operation resource - The ID of the operation." and `OPERATION` is the "ID of the operation or '
             'fully qualified identifier for the operation."; `--index` ("ID of the index. Applies to operations belongs to an index resource. Do not set '
             'otherwise.") and `--index-endpoint` ("ID of the index endpoint. Applies to operations belongs to an index endpoint resource. Do not set '
             'otherwise.") only name the parent resource of that operation. This page drops "index" from the NAME line: "gets detailed information about '
             'the given operation id" (Adapted)')
_IX_UPS = ('Corrected from the official docs: the `INDEX` resource of `gcloud ai indexes upsert-datapoints` is described as "Index to upsert data points '
           'from." (`flags.AddIndexResourceArg(parser, \'to upsert data points from\')` in `surface/ai/indexes/upsert_datapoints.py` of Google Cloud CLI '
           '593.0.0), but `INDEX` is the index that the data points are upserted into (the NAME line: "upsert data points into the specified index"); '
           'they come from the file that `--datapoints-from-file` names. This page writes "Index to upsert data points into." (Adapted). The '
           '`remove-datapoints` text ("Index to remove data points from.") is correct and left as it is')
_MG_LDC = ('Corrected from the official docs: the `--model` description of `gcloud ai model-garden models list-deployment-config` begins with "The model '
           'to be deployed.", the text of `gcloud ai model-garden models deploy`. This command does not deploy the model: its help has no DESCRIPTION '
           'section, and its NAME line says that it lists "the machine specifications supported by and verified for a model in Model Garden" '
           '(`surface/ai/model_garden/models/list_deployment_config.py` of Google Cloud CLI 593.0.0: "The command lists the deployment configurations of '
           'a given model supported by Model Garden."). This page writes "The model whose supported machine specifications are listed." there, and the '
           'rest of that description as it is, rewrapped (Adapted)')
_AIP_GIP = ('Corrected from the official docs: the `MODEL` resource of `gcloud ai-platform models get-iam-policy` is described as "The AI Platform model '
            'to set IAM policy for." (`verb=\'to set IAM policy for\'` in `surface/ai_platform/models/get_iam_policy.py` of Google Cloud CLI 593.0.0), the '
            'wording of `set-iam-policy`; `get-iam-policy` only reads the policy (DESCRIPTION: "Gets the IAM policy for the given model."). This page '
            'writes "The AI Platform model to get IAM policy for." (Adapted)')
_GM_SIP = ('Corrected from the official docs: the NAME line of `gcloud gemini code-repository-indexes repository-groups set-iam-policy` says "get the IAM '
           'policy for a code repository index repository group" (`brief` in `surface/gemini/code_repository_indexes/repository_groups/set_iam_policy.yaml` '
           'of Google Cloud CLI 593.0.0), the summary of `get-iam-policy`. The command sets the policy: its DESCRIPTION says that it "sets the IAM policy '
           'for a code repository index repository group as defined in a JSON or YAML file", and its resource is "The repository group for which to set '
           'the IAM policy." This page writes "set the IAM policy for a code repository index repository group" in the NAME line (Adapted)')
for _pg, _fx in {
    'ai-operations.md': [('gets detailed index information about', 'gets detailed information about',
                          'the NAME line drops "index" ("gets detailed information about the given operation id") (Notes)', _OPS_DESC)],
    'ai-indexes.md': [('Index resource - Index to upsert data points from.', 'Index resource - Index to upsert data points into.',
                       'the `INDEX` resource is described as the index that the data points are upserted into (Notes)', _IX_UPS)],
    'ai-model-garden.md': [(
        '     --model=MODEL\n        The model to be deployed. If it is a Model Garden model, it should be\n        in the format of '
        '{publisher_name}/{model_name}@{model_version_name},\n        e.g. google/gemma2@gemma-2-2b. If it is a Hugging Face model, it should\n'
        '        be in the convention of Hugging Face models, e.g.\n        meta-llama/Meta-Llama-3-8B.\n\nFLAGS',
        '     --model=MODEL\n        The model whose supported machine specifications are listed. If it is a\n        Model Garden model, it should be in '
        'the format of\n        {publisher_name}/{model_name}@{model_version_name}, e.g.\n        google/gemma2@gemma-2-2b. If it is a Hugging Face model, '
        'it should be in\n        the convention of Hugging Face models, e.g. meta-llama/Meta-Llama-3-8B.\n\nFLAGS',
        'the `--model` description names the model whose supported machine specifications are listed, not a model to deploy (Notes)', _MG_LDC)],
    'ai-platform-models.md': [(
        'get-iam-policy my_model \\\n            --project=PROJECT_ID\n\nPOSITIONAL ARGUMENTS\n     Model resource - The AI Platform model to set IAM policy for.',
        'get-iam-policy my_model \\\n            --project=PROJECT_ID\n\nPOSITIONAL ARGUMENTS\n     Model resource - The AI Platform model to get IAM policy for.',
        'the `MODEL` resource is described as the model to get the IAM policy for (Notes)', _AIP_GIP)],
    'gemini-code-repository-indexes-1.md': [(
        'set-iam-policy -\n        get the IAM policy for a code repository index repository group',
        'set-iam-policy -\n        set the IAM policy for a code repository index repository group',
        'the NAME line says that the command sets the IAM policy, as its DESCRIPTION does (Notes)', _GM_SIP)],
}.items():
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(_fx)
# #1269 r6 の Codex P1。models list の最初の例は「To list all models」と書くが、引数なしでは既定の上限がかかる（例は verbatim のまま）
_MG_ALL = ('Corrected from the official docs: the first `gcloud ai model-garden models list` example says "To list all models in Model Garden, run:" '
           'with `gcloud ai model-garden models list` and no flags, but `--limit` has "The default is 1000." and the Note in the same EXAMPLES says "Since '
           'the number of Hugging Face models is large, the default limit is set to 500 with a page size of 100 when listing supported Hugging Face '
           'models." and "To list all models in Model Garden, use --limit=unlimited." Run without flags, the command returns at most 1000 models (500 '
           'when listing Hugging Face models), so this page adds `--limit=unlimited` to that example, as the Note says (Adapted)')
HELP_TEXT_FIXES.setdefault('ai-model-garden.md', []).append((
    'To list all models in Model Garden, run:\n\n        $ gcloud ai model-garden models list\n',
    'To list all models in Model Garden, run:\n\n        $ gcloud ai model-garden models list --limit=unlimited\n',
    'the first `models list` example adds `--limit=unlimited`, as the Note in the same EXAMPLES says ("To list all models in Model Garden, use '
    '--limit=unlimited.") (Notes)', _MG_ALL))
# #1269 r7 の Codex P1。help の「in the Container Registry」「must be in Container Registry」は本文のまま、停止と移行先を Notes に出す。
# 引用は main に収録済みの gcp-devops スキル（artifact-registry-docker-gcr-transition/transition-from-gcr.md の本文、retrieved 2026-11-19）と同じ公式の文
def _gcr_note(where):
    return ('Caution (the help text above is verbatim): ' + where + '. Container Registry has been shut down: "Container Registry is deprecated. Effective '
            'March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable. `gcr.io` URLs hosted on Artifact '
            'Registry, including Google-owned images with `gcr.io` URLs, are not affected by the shutdown. Artifact Registry is the recommended service for '
            'container image storage and management and provides the same container management features plus more." '
            '(https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19; also in '
            '`artifact-registry-docker-gcr-transition/transition-from-gcr.md` of the gcp-devops skill). Use an image stored in Artifact Registry; a `gcr.io` '
            'URL keeps working only when that `gcr.io` repository is hosted on Artifact Registry')


for _pg, _w in (('ai-models.md', 'the `--container-image-uri` description of `gcloud ai models upload` says "URI of the Model serving container file in '
                                  'the Container Registry (e.g. gcr.io/myproject/server:latest)."'),
                ('ai-model-garden.md', 'the `--container-image-uri` description of `gcloud ai model-garden models deploy` says "URI of the Model serving '
                                       'container file in the Container Registry (e.g. gcr.io/myproject/server:latest)."'),
                ('ai-platform-jobs-submit.md', 'the `--master-image-uri`, `--parameter-server-image-uri` and `--worker-image-uri` descriptions of '
                                               '`gcloud ai-platform jobs submit training` say "This image must be in Container Registry."')):
    PAGE_NOTES[_pg] = PAGE_NOTES.get(_pg, []) + [_gcr_note(_w)]
_IX_DPF = ('Corrected from the official docs: the `remove-datapoints` and `upsert-datapoints` examples both pass `--datapoints-from-file=example.json`, '
           'although the two files hold different contents (the IDs of the datapoints to remove, and the datapoints to upsert); this page names them '
           '`datapoint-ids.json` and `datapoints.json` (Adapted)')
HELP_TEXT_FIXES.setdefault('ai-indexes.md', []).extend([
    ('remove-datapoints INDEX_ID \\\n            --datapoints-from-file=example.json', 'remove-datapoints INDEX_ID \\\n            --datapoints-from-file=datapoint-ids.json',
     'the `remove-datapoints` example names its file `datapoint-ids.json` (Notes)', _IX_DPF),
    ('upsert-datapoints INDEX_ID \\\n            --datapoints-from-file=example.json', 'upsert-datapoints INDEX_ID \\\n            --datapoints-from-file=datapoints.json',
     'the `upsert-datapoints` example names its file `datapoints.json` (Notes)', _IX_DPF),
])
# ゲート付きモデルと EULA の Notes の根拠。Model Garden のガイドと Hugging Face のドキュメントは、取得したファイルから引用（#1269 r10）
_MG_GATED = ('Caution (gated Hugging Face models and the EULA; the examples above are left as they are): the `--hugging-face-access-token` description '
             'of `deploy` says "The access token from Hugging Face needed to read the model artifacts of gated models. It is only needed when the Hugging '
             'Face model to deploy is gated.", and the Hugging Face documentation says "As a user, if you want to use a gated model, you will need to '
             'request access to it." and "To download files from a gated model you\'ll need to be authenticated." '
             '(https://huggingface.co/docs/hub/models-gated; `docs/hub/models-gated.md` of huggingface/hub-docs at commit '
             'b21c081349e2025cd0b117e24d272dc3747021dd). The Model Garden guide says "If the model is gated, provide an access token" and its REST and '
             'SDK deploy examples set `accept_eula` to true (https://docs.cloud.google.com/vertex-ai/generative-ai/docs/model-garden/use-models, '
             'retrieved 2026-11-27). The `--accept-eula` description says "When set, the user accepts the End User License Agreement (EULA) of the '
             'model.", so the examples here do not add it')
PAGE_NOTES['ai-model-garden.md'] = PAGE_NOTES.get('ai-model-garden.md', []) + [_MG_GATED]
# #1269 r11 の走査で見つけた元の help の誤り（idx 14・15・18）。ソースは同梱 gcloud 593.0.0 の surface
_CRI_BT = ('Corrected from the official docs: the `update` example wraps the instance ID in backticks (`` `my-instance` ``), which a shell runs as command '
           'substitution, so no `CODE_REPOSITORY_INDEX` argument reaches gcloud; this page writes `my-instance` without backticks in the example and its '
           'runnable form, as the `create` and `delete` examples on these pages do (Adapted)')
_CA_NAME = ('Corrected from the official docs: the description of the `update` example says ``time of the existing investigation with the '
            'name`example-foo-bar-1:`` (`surface/gemini/cloud_assist/investigations/update.py` of Google Cloud CLI 593.0.0 writes '
            '``name`example-foo-bar-1`:`` without the space before the backquote); this page writes ``with the name `example-foo-bar-1`:`` (Adapted)')
_MLR_BT = ('Corrected from the official docs: the "Sample output" of the `describe` example ends with a line that holds a single backquote. In '
           '`surface/mldiagnostics/machine_learning_run/describe.yaml` of Google Cloud CLI 593.0.0, that line follows the line of three backquotes '
           'that closes the sample, '
           'so it is not part of the output; this page drops it (Adapted)')
_PS_OUT = ('Corrected from the official docs: in the "Sample output" of the `capture` example, the `storageFolderUri` line ends with spaces and three '
           'backquotes (in `surface/mldiagnostics/profiler_session/capture.yaml` of Google Cloud CLI 593.0.0, the three backquotes that close the sample '
           'are put at the end of that line, and another line of three backquotes follows), and the `name` and `profilerTargets` values write `locations/us-central1machineLearningRuns/` while the same '
           'file gives the format "projects/{project}/locations/{location}/machineLearningRuns/{machine_learning_run}/profilerSessions/{profiler_session}". '
           'This page drops the trailing backquotes and writes `locations/us-central1/machineLearningRuns/` (Adapted)')
_PS_OP = ('Caution: the "Waiting for operation" line of the same sample output writes `projects/PROJECT_ID/locations/us-central1operations/...` (also in '
          'the source); the help does not give the format of the operation name, so this page leaves it as it is')
for _pg, _fx in {
    'gemini-code-repository-indexes-2.md': [
        ('update `my-instance` \\', 'update my-instance \\', 'the `update` example passes `my-instance` without backticks (Notes)', _CRI_BT),
        # runnable form は行を結合した形（`update 'my-instance' --project=...`）で照合する
        ("update 'my-instance' ", 'update my-instance ', '', _CRI_BT),
    ],
    'gemini-cloud-assist.md': [
        ('with the name`example-foo-bar-1:', 'with the name `example-foo-bar-1`:',
         'the description of the `update` example has the space before the backquoted name that the source drops (Notes)', _CA_NAME),
    ],
    'mldiagnostics-machine-learning-run.md': [
        ('          }\n        `', '          }', 'the "Sample output" drops the single backquote after the end of the output (Notes)', _MLR_BT),
    ],
    'mldiagnostics-profiler-session.md': [
        ('164642          ```', '164642', 'the "Sample output" drops the three backquotes at the end of the `storageFolderUri` line and writes '
         '`locations/us-central1/machineLearningRuns/`, the format that the same help gives (Notes)', _PS_OUT),
        ('locations/us-central1machineLearningRuns/', 'locations/us-central1/machineLearningRuns/', '', _PS_OUT),
    ],
}.items():
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(_fx)
PAGE_NOTES['mldiagnostics-profiler-session.md'] = PAGE_NOTES.get('mldiagnostics-profiler-session.md', []) + [_PS_OP]
# runnable form だけを直した旧い Corrected 行は、help 本文も直した上の行に置き換える
_STALE_LINES['gemini-code-repository-indexes-2.md'] = [
    '- Corrected from the official docs (runnable form only; the help text above is verbatim): the `update` example wraps the instance ID in backticks '
    '(`` `my-instance` ``), which a shell runs as command substitution, so no `CODE_REPOSITORY_INDEX` argument reaches gcloud; the runnable form quotes '
    'the ID with single quotes.\n']
# remove-datapoints / upsert-datapoints の直前の注意（BLOCK_CAUTION）の根拠（#1269 r14）。choices の文は、このページで区切りを直した後の形
_IX_STREAM = ('Caution (`remove-datapoints` and `upsert-datapoints`): the `create` example omits `--index-update-method`, whose description says "If not set, '
              'batch update will be used by default."; the choices say that `batch-update` "can update index with gcloud ai indexes update using '
              'datapoints files on Cloud Storage." and `stream-update` "can update datapoints with upsert-datapoints and remove-datapoints and will be '
              'applied nearly real-time." (as corrected on this page). The `remove-datapoints` and `upsert-datapoints` examples are for an index created '
              'with `--index-update-method=stream-update`')
PAGE_NOTES['ai-indexes.md'] = PAGE_NOTES.get('ai-indexes.md', []) + [_IX_STREAM]
# #1271 r2 の Codex P0 / P1。出典は coordinator が取得した Model Garden / Agent Platform のページ（scratchpad の dl/r1271、取得 2026-11-27）と、同梱 gcloud 593.0.0
# #1271 r5: 出典は現行の model versions ページ（このスキルの references/tuning/supervised-tuning.md の Notes に引用、取得 2026-11-21）。
# 旧 URL（vertex-ai/generative-ai/docs/learn/model-versions）の内容は根拠にしない
_TJ_RETIRED = ('Caution (the model in the `create` examples, left as the help gives it): the help gives `gemini-1.0-pro-002` as the base model, which '
               'is not among the models that the supervised tuning page lists as supported (`references/tuning/supervised-tuning.md` of this skill; '
               '`gemini-2.5-flash` and the other Gemini 2.5 models are listed there with the retirement date October 20, 2026). Current models on the '
               'model versions page are `gemini-3.5-flash` (May 19, 2027 or later), `gemini-3.5-flash-lite` (July 21, 2027 or later) and '
               '`gemini-3.1-flash-lite` (May 7, 2027 or later) (https://docs.cloud.google.com/gemini-enterprise-agent-platform/models/model-versions, '
               'retrieved 2026-11-21), and for supervised fine-tuning of Gemini 3.5 Flash, Gemini 3.5 Flash-Lite and Gemini 3.1 Flash-Lite the '
               'supervised tuning page gives the supported endpoint for model tuning as "`us` and `eu` multi-region endpoints only". '
               '`gcloud ai tuning-jobs create` of Google Cloud CLI 593.0.0 checks the region with `ValidateRegion` against `SUPPORTED_TRAINING_REGIONS`, '
               'which has neither `us` nor `eu` ("Invalid value for [region]" for `--region=us` and `--region=eu`), so tune those Gemini models with the '
               'Gen AI SDK or the REST API (`references/tuning/use.md` of this skill). The region limit is what that page says for those Gemini models; '
               'this page does not state it for other base models, such as `meta/llama3_1@llama-3.1-8b` in the `--source-model` description (see their '
               'own tuning guides). The descriptions of the two `create` examples say so in a short phrase; the commands are left as the help gives them '
               '(Adapted)')
PAGE_NOTES['ai-tuning-jobs.md'] = PAGE_NOTES.get('ai-tuning-jobs.md', []) + [_TJ_RETIRED]
# #1271 r10 の Codex P1。explain の例には --region が無い。--region の help の書き方を 1 句で案内する（既定値は help に無いので書かない）
_AIP_EXPLAIN_REGION = ('The `gcloud beta ai-platform explain` example passes no `--region`; for the syntax, the help of `--region` says "Google Cloud region '
                       'of the regional endpoint to use for this command. For the global endpoint, the region needs to be specified as global." '
                       '(`gcloud beta ai-platform explain --help`, Google Cloud CLI 593.0.0; the command syntax only, see the About line)')
PAGE_NOTES['ai-platform-explain.md'] = PAGE_NOTES.get('ai-platform-explain.md', []) + [_AIP_EXPLAIN_REGION]
# #1271 r12 の Codex P1。update の --gateway-config の dns-zone-name は DNS 名ではなくマネージドゾーン自身の名前（Discovery の説明）。
# network / subnetwork は Discovery が URI の書式を示す。値は gcloud がそのまま API に渡す（command_lib/ai/semantic_governance_policies/util.py）
_SGE_GW = ('Corrected from the official docs: the `update` example passes `dns-zone-name=my-zone.example.com.` in `--gateway-config`, a DNS name, but the '
           'Discovery document of `aiplatform` v1 describes `GoogleCloudAiplatformV1GatewayConfig.dnsZoneName` as "Name of the private Cloud DNS managed '
           'zone in which to create the gateway\'s A-record. This is the managed zone\'s own name, not its DNS name", so this page writes the placeholder '
           '`DNS_ZONE_NAME` for the name of the zone (Adapted). The same schema gives `network` and `subnetwork` as URIs ("Format: '
           'projects/{project}/global/networks/{network}" and "Format: projects/{project}/regions/{region}/subnetworks/{subnetwork}"), and '
           '`util.py` in `command_lib/ai/semantic_governance_policies` of Google Cloud CLI 593.0.0 passes the values of `--gateway-config` to the API '
           'as they are, so this page writes them in that form, with `PROJECT_ID`, the region of the example\'s `--location` (`us-central1`) and the '
           'placeholders `NETWORK` and `SUBNETWORK` (`network=projects/PROJECT_ID/global/networks/NETWORK`, '
           '`subnetwork=projects/PROJECT_ID/regions/us-central1/subnetworks/SUBNETWORK`) (Adapted)')
PAGE_NOTES['ai-semantic-governance-policy-engine.md'] = PAGE_NOTES.get('ai-semantic-governance-policy-engine.md', []) + [_SGE_GW]
_CRI_REPLACE = ('Corrected from the official docs: the `repository-groups update` example says that it updates the repository group "with a new branch '
                'pattern for one of the Git repositories", but it passes `--repositories`, which the help describes as "Set repositories to new value. List '
                'of repositories to group."; the list in the flag replaces the whole list of the group, so a repository that the command does not name is '
                'removed from the group. This page adds a Caution before the help text and a short phrase to the description of the example (Adapted); the '
                'command is left as the help gives it. Before running it on a group with more than one repository, check the current list with '
                '`gcloud gemini code-repository-indexes repository-groups describe` for the same group and name every repository to keep; the help also has '
                '`--add-repositories` and `--remove-repositories`, which change the list instead of replacing it')
# Notes の行は HELP_TEXT_FIXES の 4 要素目から出す（PAGE_NOTES にも入れると同じ行が 2 回足される）
HELP_TEXT_FIXES.setdefault('gemini-code-repository-indexes-1.md', []).append((
    '    new branch pattern for one of the Git repositories, run:',
    '    new branch pattern for one of the Git repositories (this replaces the\n    whole list of repositories; see the Caution before this help text), run:',
    'the description of the `repository-groups update` example says that the command replaces the whole list of repositories (Notes)', _CRI_REPLACE))
# #1271 r19 の Codex P1。CLI のリリーストラック（GA / beta）と機能の提供段階（Preview）を取り違えないよう、両ページに提供段階を書く。
# 文面は hand の agent-gateway-governance/semantic-governance-overview.md の Preview 行（原文の引用）と同じ出典
_SG_STAGE = ('Launch stage: semantic governance is in Preview (the source: subject to the "Pre-GA Offerings Terms"; Pre-GA features are available '
             '"as is" and might have limited support), although Google Cloud CLI 593.0.0 has the commands in the GA track (`gcloud ai '
             'semantic-governance-policies`, `gcloud ai semantic-governance-policy-engine`) as well as in beta; the release track of a gcloud command is '
             'not the launch stage of the feature. See [semantic-governance-overview.md](../../agent-gateway-governance/semantic-governance-overview.md) '
             'of this skill. Source: https://docs.cloud.google.com/gemini-enterprise-agent-platform/govern/policies/semantic-governance-overview '
             '(retrieved 2026-11-21)')
for _pg in ('ai-semantic-governance-policies.md', 'ai-semantic-governance-policy-engine.md'):
    PAGE_NOTES[_pg] = PAGE_NOTES.get(_pg, []) + [_SG_STAGE]
_PR_RPOOL = ('Corrected from the official docs: the YAML example in the `--config` description of `gcloud ai persistent-resources create` writes '
             '`resourcePoolSpecs:` with a single mapping under it, while the description says "This file should be a YAML document containing a list of '
             'ResourcePool" and the field of `PersistentResource` is `resourcePools` (`array` of `GoogleCloudAiplatformV1ResourcePool` in the Discovery '
             'document of the Agent Platform API, `aiplatform` v1, retrieved 2026-11-14). With Google Cloud CLI 593.0.0, the command reads `--config` with '
             '`export_util.Import` into `PersistentResource`, which keeps `resourcePoolSpecs` as an unrecognized field and leaves `resourcePools` empty; '
             'the list form under `resourcePools` reads as one `ResourcePool` (measured with the bundled libraries). This page writes `resourcePools:` with a '
             'one-item list (`- machineSpec:`) (Adapted)')
_PR_PRID = ('Corrected from the official docs: the first `create` example omits `--persistent-resource-id`, a required flag (SYNOPSIS and REQUIRED '
            'FLAGS: "User-specified ID of the Persistent Resource"; gcloud 593.0.0: "argument --persistent-resource-id: Must be specified."); the help '
            'gives no sample ID, so this page adds the SYNOPSIS placeholder `--persistent-resource-id=PERSISTENT_RESOURCE_ID` to the example and its '
            'runnable form (Adapted)')
_PR_CFG = ('Corrected from the official docs: the `--config` description says "This file should be a YAML document containing a list of ResourcePool", '
           'but the file is read as a `PersistentResource` (see the line on the YAML example), a mapping whose `resourcePools` field holds the list; this '
           'page writes "a YAML document containing a PersistentResource whose resourcePools field is a list of ResourcePool" there (Adapted)')
_STALE_LINES['ai-persistent-resources.md'] = [
    '- Corrected from the official docs (runnable form only; the help text above is verbatim): the `create` example omits `--persistent-resource-id`, '
    'a required flag (SYNOPSIS and REQUIRED FLAGS: "User-specified ID of the Persistent Resource"; gcloud 593.0.0: "argument --persistent-resource-id: '
    'Must be specified."); the help gives no sample ID, so the runnable form uses the SYNOPSIS placeholder `PERSISTENT_RESOURCE_ID`.\n']
for _pg, _fx in {
    'ai-tuning-jobs.md': [
        ('also pass\n        ``--custom-base-model``.',
         'also pass\n        ``--custom-base-model`` (beta / alpha only: gcloud beta ai tuning-jobs\n        create or gcloud alpha ai tuning-jobs create; GA rejects it as an\n'
         '        unrecognized argument).',
         'the `--source-model` and `--learning-rate-multiplier` descriptions mark `--custom-base-model` and `--learning-rate` as beta / alpha only, '
         'with the commands that take them (Notes)', _TJ_OPEN),
        ('Gemini models. Mutually exclusive with --learning-rate. If neither flag\n        is set, a default value will be calculated based on the training\n'
         '        dataset size.',
         'Gemini models. Mutually exclusive with --learning-rate (beta / alpha\n        only: gcloud beta ai tuning-jobs create or gcloud alpha ai tuning-jobs\n'
         '        create; GA rejects it as an unrecognized argument). If neither flag is\n        set, a default value will be calculated based on the training dataset\n'
         '        size.', '', _TJ_OPEN),
        # 例の説明文に、例のモデルが新しいジョブに使えないことを足す（#1271 r7、ユーザー判断。コマンド行は help のまま）
        ('    To create a tuning job that fine-tunes gemini-1.0-pro-002 in region\n    us-central1, run:',
         '    To create a tuning job that fine-tunes gemini-1.0-pro-002 in region\n    us-central1 (a historical example: gemini-1.0-pro-002 cannot be used for\n'
         '    new jobs; for current Gemini models use the Gen AI SDK or the REST API,\n    see the Caution before this help text and in Notes;\n'
         '    references/tuning/use.md of this skill), run:',
         'the descriptions of the `create` examples say that `gemini-1.0-pro-002` is a historical example that cannot be used for new jobs (Notes)', _TJ_RETIRED),
        ('    To create a tuning job with labels and hyperparameters:',
         '    To create a tuning job with labels and hyperparameters (a historical\n    example: gemini-1.0-pro-002 cannot be used for new jobs; for current Gemini\n'
         '    models use the Gen AI SDK or the REST API, see the Caution before this\n    help text and in Notes; references/tuning/use.md of this skill):', '', _TJ_RETIRED),
        # 例のモデル（gemini-1.0-pro-002）と --region は、ユーザー判断で help の原文のまま（#1271 r5。注意は BLOCK_CAUTION と _TJ_RETIRED）
    ],
    'ai-persistent-resources.md': [
        ('$ gcloud ai persistent-resources create --region=us-central1 \\',
         '$ gcloud ai persistent-resources create \\\n            --persistent-resource-id=PERSISTENT_RESOURCE_ID --region=us-central1 \\',
         'the first `create` example adds `--persistent-resource-id=PERSISTENT_RESOURCE_ID`, which the SYNOPSIS requires (Notes)', _PR_PRID),
        ('be a YAML document containing a list of ResourcePool If an option is',
         'be a YAML document containing a PersistentResource whose resourcePools\n          field is a list of ResourcePool If an option is',
         'the `--config` description says that the file is a `PersistentResource` whose `resourcePools` field is the list (Notes)', _PR_CFG),
        ('resourcePoolSpecs:\n                machineSpec:\n                  machineType: n1-standard-4\n                replicaCount: 1',
         'resourcePools:\n              - machineSpec:\n                  machineType: n1-standard-4\n                replicaCount: 1',
         'the YAML example in the `--config` description writes the `resourcePools` field of `PersistentResource` as a list (`- machineSpec:`) (Notes)',
         _PR_RPOOL),
    ],
}.items():
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(_fx)
# gcloud ai-platform の全ページに共通の 1 行（#1271 r2 の Codex P1）。#1271 r11 の Codex P1 で、「help・Discovery に終了の告知が無い」は誤りだったため削除し、
# VPC Service Controls の supported-products ページ（Markdown twin、2026-11-27 取得）の AI Platform Prediction / Training の告知を verbatim で引く
# （各製品の deprecations ページは HTML に飛び本文が取れないため出典にしない）
_AIP_ABOUT = ('About `gcloud ai-platform`: its commands manage resources of AI Platform Training & Prediction (`ml.googleapis.com`; `api_lib/ml_engine` of '
              'Google Cloud CLI 593.0.0 calls `apis.GetClientInstance(\'ml\', \'v1\')`, and the group docstring in `surface/ai_platform/__init__.py` is '
              '"Manage AI Platform jobs and models."). The service has been shut down: the VPC Service Controls page of supported products '
              '(https://docs.cloud.google.com/vpc-service-controls/docs/supported-products, retrieved 2026-11-27) says for AI Platform Prediction "This legacy '
              'version of AI Platform Prediction is deprecated and will no longer be available on Google Cloud after January 31, 2025. All models, associated '
              'metadata, and deployments will be deleted after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform to get new machine '
              'learning features that are unavailable in AI Platform." and for AI Platform Training "This legacy version of AI Platform Training is deprecated '
              'and will no longer be available on Google Cloud after January 31, 2025. Migrate your resources to Gemini Enterprise Agent Platform Managed '
              'Training to get new machine learning features that are unavailable in AI Platform." The examples on this page are a reference for the command '
              'syntax of Google Cloud CLI 593.0.0, which still has the `ai-platform` group; they cannot be run against the service after January 31, 2025. '
              'For resources of Agent Platform (Vertex AI, `aiplatform.googleapis.com`), use the `gcloud ai` commands such as `custom-jobs`, `models` and '
              '`endpoints` (the `gcloud/ai/` category of this skill). The AI Platform documentation (for example '
              'https://docs.cloud.google.com/ai-platform/training/docs/overview) redirected to '
              'https://docs.cloud.google.com/gemini-enterprise-agent-platform/machine-learning when checked on 2026-11-27 (HTTP 301)')
for _pg in ('ai-platform-explain.md', 'ai-platform-jobs-cancel.md', 'ai-platform-jobs-describe.md', 'ai-platform-jobs-list.md',
            'ai-platform-jobs-stream-logs.md', 'ai-platform-jobs-submit.md', 'ai-platform-jobs-update.md', 'ai-platform-local.md',
            'ai-platform-locations.md', 'ai-platform-models.md', 'ai-platform-operations.md', 'ai-platform-predict.md', 'ai-platform-versions.md'):
    PAGE_NOTES[_pg] = PAGE_NOTES.get(_pg, []) + [_AIP_ABOUT]
# GA の search が beta 専用のフラグを案内する文に「(beta only)」を足す（#1271 の後続、tuning-jobs の --custom-base-model と同じ扱い）
HELP_TEXT_FIXES.setdefault('vector-search-collections-data-objects-1.md', []).append((
    '--dense-scann-search-leaves-pct or\n            --dense-scann-initial-candidate-count.',
    '--dense-scann-search-leaves-pct (beta only) or\n            --dense-scann-initial-candidate-count (beta only).',
    'the `--dense-scann-target-recall` description marks `--dense-scann-search-leaves-pct` and `--dense-scann-initial-candidate-count` as beta only '
    '(Notes)', _VS_SCANN))
# #1271 r4 の Codex P1 と、シェルのメタ文字の走査（idx 13〜50 の EXAMPLES と runnable form）で見つけたもの
_SGP_MCP = ('Corrected from the official docs: the `--mcp-tools` description of `create` and `update` gives the syntax `--mcp-tools=mcp-server=S1,tools=T1;T2` '
            'without quotes; a shell ends the command at `;`, so gcloud receives only `--mcp-tools=mcp-server=S1,tools=T1` and the shell then runs `T2` as a '
            'command (measured with `/bin/bash`). `mcp_tools_parser` in `command_lib/ai/semantic_governance_policies/util.py` of Google Cloud CLI 593.0.0 says '
            '"The \'tools\' key is optional and should be a semi-colon separated list of tool names." and parses the quoted value '
            '`mcp-server=S1,tools=T1;T2` into `{\'mcpServer\': \'S1\', \'tools\': [\'T1\', \'T2\']}` (measured; `create` and `update` with that value reach the '
            'authentication step). This page writes `--mcp-tools=\'mcp-server=S1,tools=T1;T2\'` there; the help has no runnable form of it (Adapted)')
_CRI_REPO = ('Corrected from the official docs: the `repository-groups create` and `update` examples write the Developer Connect repository as '
             '`projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>` in an unquoted `--repositories` value; '
             'the angle-bracket placeholders are shell redirections when pasted into a shell (and `branchPattern=.*` is a glob pattern), so this page '
             'writes them as upper-case placeholders (`PROJECT`, `LOCATION`, `CONNECTION`, `REPOSITORY`) and single-quotes the value, in the examples and '
             'in the runnable form where one follows (Adapted)')
_CRI_KMS = ('Corrected from the official docs: the `create` example passes `--kms-key=projects/*/locations/*/keyRings/*/cryptoKeys/*`, the format that the '
            '`--kms-key` description gives ("in the format projects/*/locations/*/keyRings/*/cryptoKeys/*"); unquoted, a shell expands the `*` as a glob '
            '(zsh stops with "no matches found"), and `*` is not a key name. This page writes `--kms-key=' + _KMS_PH + '` (the full resource name of a '
            'key, with the same placeholders as the other pages of this skill) (Adapted)')
_DEVC = 'developerconnect.googleapis.com/projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>'
_DEVC_PH = 'developerconnect.googleapis.com/projects/PROJECT/locations/LOCATION/connections/CONNECTION/gitRepositoryLinks/REPOSITORY'
for _pg, _fx in {
    'ai-semantic-governance-policies.md': [
        ('Syntax:\n        --mcp-tools=mcp-server=S1,tools=T1;T2', "Syntax:\n        --mcp-tools='mcp-server=S1,tools=T1;T2'",
         'the `--mcp-tools` syntax single-quotes the value, which has a `;` (Notes)', _SGP_MCP),
    ],
    'gemini-code-repository-indexes-1.md': [
        ('--repositories=branchPattern=.*,resource=' + _DEVC, "--repositories='branchPattern=.*,resource=" + _DEVC_PH + "'",
         'the `--repositories` value is single-quoted, with upper-case placeholders instead of the angle-bracket ones (Notes)', _CRI_REPO),
        ('--repositories=branchPattern=new_branch,resource=' + _DEVC, "--repositories='branchPattern=new_branch,resource=" + _DEVC_PH + "'",
         'the `--repositories` value is single-quoted, with upper-case placeholders instead of the angle-bracket ones (Notes)', _CRI_REPO),
        ('--kms-key=projects/*/locations/*/keyRings/*/cryptoKeys/*\n', '--kms-key=' + _KMS_PH + '\n',
         'the `create` example passes the full resource name of a key to `--kms-key` (Notes)', _CRI_KMS),
    ],
}.items():
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(_fx)
_STALE_LINES['gemini-code-repository-indexes-1.md'] = _STALE_LINES.get('gemini-code-repository-indexes-1.md', []) + [
    '- Corrected from the official docs (runnable form only; the help text above is verbatim): the `repository-groups delete` example ("from a code repository '
    'index instance my-instance in project my-project and location us-central1") omits `--location`, which the SYNOPSIS requires '
    '(`(REPOSITORY_GROUP : --code-repository-index=CODE_REPOSITORY_INDEX --location=LOCATION)`; gcloud 593.0.0: "Error parsing [repository_group]"); the runnable '
    'form adds `--location=us-central1`, the location named in the text of the example.\n'] + ['- Corrected from the official docs (runnable form only; the help text above is verbatim): the `repository-groups create` and `update` examples write the Developer Connect repository as `projects/<PROJECT>/locations/<LOCATION>/connections/<CONNECTION>/gitRepositoryLinks/<REPOSITORY>` in an unquoted `--repositories` value; the angle-bracket placeholders are shell redirections when pasted into bash (and `branchPattern=.*` is a glob pattern), so the runnable form writes them as upper-case placeholders (`PROJECT`, `LOCATION`, `CONNECTION`, `REPOSITORY`) and single-quotes the value.\n']
# #1271 r9 の Codex P2 と同じ型（説明文とコマンドのロケーションの不一致）。describe・list の例の説明が us-central、コマンドは --location=us-central1
_CRI_LOC = ('Corrected from the official docs: the `describe` and `list` examples of `gcloud gemini code-repository-indexes` say "location us-central" in their '
            'descriptions, but the commands pass `--location=us-central1`; this page writes "location us-central1" in those descriptions, the location '
            'that the commands pass (Adapted)')
HELP_TEXT_FIXES.setdefault('gemini-code-repository-indexes-1.md', []).append((
    'location us-central, run:', 'location us-central1, run:',
    'the description names the location that the command passes, `us-central1` (Notes)', _CRI_LOC))
# Hugging Face のトークンを例のとおりコマンドラインに書かずに、--flags-file で渡す（#1269 r7、ユーザー判断）。
# 根拠は同梱 gcloud 593.0.0 の `gcloud topic flags-file` と、ダミーのトークンでのパース（scratchpad の rv/tools/ff_test.py）
_MG_HFT = ('Corrected from the official docs: the Hugging Face `deploy` example passes the token on the command line (`--hugging-face-access-token={hf_token}`); '
           'a token written directly on the command line can remain in the shell history and in the process arguments, so this page passes it with '
           '`--flags-file=FLAGS_FILE` (Adapted). `gcloud topic flags-file` of Google Cloud CLI 593.0.0 says "The --flags-file=YAML-FILE flag solves this '
           'problem by allowing command line flags to be specified in a YAML/JSON file." and "Flag specification uses dictionary notation.", and its example '
           'writes each key with the leading `--` (`--string: A string value.`), so FLAGS_FILE is a YAML file with the single line '
           '`--hugging-face-access-token: HF_TOKEN`; create it outside the repository with `mktemp` (macOS mktemp(1): "If mktemp can successfully '
           'generate a unique file name, the file is created with mode 0600 (unless the -u flag is given) and the filename is printed to standard '
           'output."), use the path that it prints as FLAGS_FILE, write the token with an editor, and delete it after use. With a dummy token, gcloud 593.0.0 accepts that file as `--hugging-face-access-token` (the same key '
           'without the leading `--` is rejected as "unrecognized arguments"), and when the file is missing or unreadable it stops with an error '
           '("--flags-file [...] not found." / "Unable to read file [...]") before running the command')
HELP_TEXT_FIXES.setdefault('ai-model-garden.md', []).append((
    '--hugging-face-access-token={hf_token}', '--flags-file=FLAGS_FILE',
    'the Hugging Face `deploy` example passes the token from a flags file (`--flags-file=FLAGS_FILE`) instead of the command line: FLAGS_FILE is a YAML '
    'file with the single line `--hugging-face-access-token: HF_TOKEN`: create it outside the repository with `mktemp` (FLAGS_FILE is the path it prints), '
    'write the token with an editor (not in the shell), and delete it after use (Notes)', _MG_HFT))
# agents search の --search-string の説明にある agentId の例は `aiplatform:` を欠く（#1266 r4 の Codex P1）。help は verbatim のまま、食い違いを Notes に出す。
# 例の値はこのページの EXAMPLES・runnable form には使われていない（EXAMPLES は displayName の検索のみ）ため、例の書き換えは無い
WARN['agent-registry-agents.md'] = (
    'Source inconsistency: the `--search-string` description of `gcloud agent-registry agents search` gives the example '
    '`agentId="urn:agent:projects-123:projects:123:locations:us-central1:reasoningEngines:1234"`, without the `aiplatform:` segment, while the Agent Registry '
    'identifiers page gives the Agent Runtime format `urn:agent:projects-PROJECT_NUMBER:projects:PROJECT_NUMBER:locations:REGION:aiplatform:reasoningEngines:AGENT_ID` '
    '(https://docs.cloud.google.com/agent-registry/identity-and-identifiers, retrieved 2026-11-26) and the `searchString` field of `SearchAgentsRequest` in the '
    'Agent Registry API Discovery document gives `agentId="urn:agent:projects-123:projects:123:locations:us-central1:aiplatform:reasoningEngines:1234"` '
    '(https://agentregistry.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14). The help text above is left verbatim. The search guide '
    'says that `agentId` "also supports exact matches with `=`" (https://docs.cloud.google.com/agent-registry/search-agents-and-tools, retrieved 2026-11-21), so a value copied from '
    'the help example does not match the documented identifier format: use the `agentId` of the registered agent exactly as '
    '`gcloud agent-registry agents list --location=LOCATION` or `gcloud agent-registry agents describe AGENT --location=LOCATION` prints it')
WARN['agent-identity-auth-providers-create.md'] = (
    'Corrected from the official docs: the `--workload-ids` description in `gcloud help` gives the example principal '
    '`principal://agents.global.org-${ORG_ID}.system.id.goog/resources/aiplatform/projects/{PROJECT_ID}/locations/{LOCATIONS}/reasoningEngines/{ID}`, '
    'while the Agent identity page writes the `projects/` part of the same principal as the project number '
    '(`principal://agents.global.org-ORGANIZATION_ID.system.id.goog/resources/aiplatform/projects/PROJECT_NUMBER/locations/LOCATION/reasoningEngines/AGENT_ENGINE_ID`, '
    'https://docs.cloud.google.com/gemini-enterprise-agent-platform/scale/runtime/agent-identity); this page writes `{PROJECT_NUMBER}` there (Adapted), '
    'so do not reuse the project ID that you pass to `--project`. '
    'Not in the official docs: take the exact principal of each agent from the agent itself, as `agent-identity-registry/agent-identity.md` '
    'in this skill describes, rather than building it by hand')

# help の DESCRIPTION が書かない操作の範囲を、Agent Identity API の Discovery document（agentidentity v1、gcp-foundation スキルの
# rest/agentidentity に収録）の説明文から Notes に出す（#1265 r24 の Codex P1: 認可の作成と全件取り消し）
_AI_DISC = ('the Agent Identity API Discovery document (`agentidentity` v1, https://agentidentity.googleapis.com/$discovery/rest?version=v1, retrieved 2026-11-14; '
            'also in the `rest/agentidentity` page of the gcp-foundation skill)')
WARN['agent-identity-auth-providers-resolve-authorization.md'] = (
    'Not in the help text: ' + _AI_DISC + ' describes `authProviders.resolveAuthorization` as "Resolves an authorization for a user on an auth provider, '
    'creating one if it does not exist or returning an existing one.", so this command can create an authorization record for the user; '
    'replace the project, auth provider and user ID in the example with your values before running it')
WARN['agent-identity-auth-providers-revoke-authorization.md'] = (
    'Not in the help text: ' + _AI_DISC + ' describes `authProviders.revokeAuthorization` as "Revokes all authorizations for a specific user on an auth provider. '
    'This deletes all authorization records associated with the user and auth provider, effectively revoking access across all agents."; '
    'the command takes no argument that selects one record. To delete a single authorization, use `gcloud agent-identity auth-providers authorizations delete` '
    '(the `agent-identity-auth-providers-authorizations` page in this category)')

# EXAMPLES の無いコマンドに足す最小の例（#1271 の Codex レビュー、ユーザー判断: 指摘どおりに直す）
MINEX = 'Adapted (not in the official docs): minimal example built from the SYNOPSIS (the help has no EXAMPLES)'
_MINEX_BLOCK = re.compile(r'^### (gcloud [^\n]+)\n\n(?:[^`\n][^\n]*\n\n)*```text\n(.*?)\n```\n', re.S | re.M)


def _prevhelp(full):
    """alpha / beta のコマンドの `--help` のキャッシュ（durable/prevhelp-*/）。無ければ ''。"""
    import glob as _g
    import os as _os
    w = full.split()
    if len(w) < 3 or w[1] not in ('alpha', 'beta'):
        return ''
    here = _os.path.dirname(_os.path.abspath(__file__))
    # スキルごとのキャッシュ（`durable/<skill>/prevhelp/` など）は環境変数 GCP_PREVHELP で渡す（未設定なら従来の durable/prevhelp-* のみ）
    _env = [x for x in _os.environ.get('GCP_PREVHELP', '').split(':') if x]
    for f in [_os.path.join(x, f'{w[1]}_{"_".join(w[2:])}.txt') for x in _env if _os.path.exists(_os.path.join(x, f'{w[1]}_{"_".join(w[2:])}.txt'))] + \
            _g.glob(_os.path.join(here, 'durable', 'prevhelp-*', f'{w[1]}_{"_".join(w[2:])}.txt')):
        return re.sub(r'\x1b\[[0-9;]*m', '', open(f, encoding='utf-8', errors='replace').read())
    # キャッシュに無いときは HELP（`--help-text-dir` の出力）の alpha / beta を読む。読み漏らすと、EXAMPLES を持つ
    # コマンドに「the help has no EXAMPLES」の最小例を作ってしまう（AGENTS.md の gcp-* 例外 (4) の範囲外）
    f = _os.path.join(_os.environ.get('HELP', ''), *w[1:])
    if _os.environ.get('HELP') and _os.path.isfile(f):
        return re.sub(r'\x1b\[[0-9;]*m', '', open(f, encoding='utf-8', errors='replace').read())
    return ''


def _choice_first(helptext, flag, ph):
    """列挙値のフラグ（`PH must be one of: a, b, ...`）の最初の値。列挙値でなければ None。"""
    m = re.search(r'^ +' + re.escape(f'{flag}={ph}') + r'\n(.*?)(?=^ +--|^[A-Z][A-Z /-]+\n|\Z)', helptext or '', re.S | re.M)
    if not m:
        return None
    # 一覧の形（"PH must be one of:" の次の行から、字下げした値と説明が並ぶ）と、同じ行にカンマ区切りで並ぶ形の両方
    ml = re.search(re.escape(ph) + r' must be one of:?[ \t]*\n\s*\n?( +)(\S+)', m.group(1))
    if ml:
        return ml.group(2).strip('`\'".,') or None
    mm = re.search(re.escape(ph) + r' must be one of:? ([^.]*?)(?:\.(?:\s|$)|$)', ' '.join(m.group(1).split()))
    if not mm:
        return None
    first = mm.group(1).split(',')[0].strip().strip('`\'"')
    return first or None


def _shape_value(helptext, flag, ph):
    """help のフラグ説明が値の形を決めている引数（gcloud が引数解析で値を検証するもの）に、そのまま解析を通るプレースホルダーを返す。
    決まっていなければ None（呼び出し側は metavar のまま使う）。gcp-data-pipelines のパース検査で、`--gcs-location=GCS_LOCATION`（"Must be a URL
    beginning with 'gs://'"）、`--batch=BATCH_ID`（"must contain only lowercase"）、int のフラグの metavar（"invalid int value"）が拒否された。"""
    d = _flag_desc(helptext, flag)
    if not d:
        return None
    if re.search(r"(?:beginning|begin|start|starting) with '?gs://", d, re.I):
        return 'gs://BUCKET_NAME/PATH'
    if re.search(r'\bonly lowercase\b|\bcontain only lowercase\b', d, re.I) and re.fullmatch(r'[A-Z][A-Z0-9_]*', ph or ''):
        return ph.lower().replace('_', '-')
    if re.match(r'(?:The )?(?:new )?number of\b', d, re.I) or re.search(r'\b(?:an |a positive |a non-negative )?integer\b', d, re.I):
        # help が挙げる値（Default / 下限 / 本文の最初の 0 以外の整数）を使う。無ければ 1（0 は「無効にする」値として書かれることが多いので選ばない）
        m = (re.search(r'\b[Dd]efault(?:s to| is|:)?\s*(\d+)\b', d) or re.search(r'(?:>=|at least|minimum(?: of| is)?)\s*(\d+)\b', d)
             or re.search(r'(?<![\w.-])([1-9]\d*)(?![\w.])', d))
        return m.group(1) if m else '1'
    return None


_NONID_POS = ('QUERY',)


# 更新フラグ無しで実行すると止まることを SDK のソースで確かめたコマンド（文の続き）
MINEX_NO_PROPERTY = {
    'gcloud compute backend-buckets update': '; without one, the command stops with "At least one property must be modified." (read in the source of Google Cloud CLI 596.0.1, `lib/surface/compute/backend_buckets/update.py`; not run).',
    'gcloud compute backend-services update': '; without one, the command stops with "At least one property must be modified." (read in the source of Google Cloud CLI 596.0.1, `lib/surface/compute/backend_services/update.py`; not run).',
    'gcloud compute http-health-checks update': '; without one, the command stops with "At least one property must be modified." (read in the source of Google Cloud CLI 596.0.1, `lib/surface/compute/http_health_checks/update.py`; not run).',
    'gcloud compute https-health-checks update': '; without one, the command stops with "At least one property must be modified." (read in the source of Google Cloud CLI 596.0.1, `lib/surface/compute/https_health_checks/update.py`; not run).',
}


def minimal_example(full, syn, helptext):
    """SYNOPSIS の必須の位置引数・必須フラグだけで最小の例を作る。(コマンド, 選んだ選択肢, 少なくとも一方のグループから選んだもの) か None。"""
    t = ' '.join((syn or '').split())
    if not t.startswith(full):
        return None
    t = t[len(full):]
    if re.search(r'\b(?:GROUP|COMMAND)\b', t):
        return None  # コマンドグループの見出し
    req = _strip_optional(t)
    req = req.replace('GCLOUD_WIDE_FLAG ...', '').strip()
    choice, first = [], []
    while True:
        m = re.search(r'\(([^()]*\|[^()]*)\)', req)
        if not m:
            break
        alts = [a.strip() for a in m.group(1).split('|')]
        choice.append(alts[0])
        # 選んだ選択肢は印（\x01）で囲み、下の「少なくとも一方」の規則で落とさない（`(--destination-name=X (--a=A | --b=B))` は
        # 外側のフラグと選択肢の両方が要る。gcp-data-pipelines の beta datastream streams create で選択肢が例から落ちていた）
        req = req[:m.start()] + '\x01' + alts[0].replace(' ', '\x02') + '\x01' + req[m.end():]
    while True:
        # `(--a=A --b=B)`（区切りの ` : ` が無い括弧）は「少なくとも一方」のグループ。最初のフラグだけを使う
        m = re.search(r'\((--[a-z][a-z0-9-]*(?:=\S+)?)((?: --[a-z][a-z0-9-]*(?:=\S+)?)+)\)', req)
        if not m:
            break
        first.append(m.group(1))
        req = req[:m.start()] + m.group(1) + req[m.end():]
    req = req.replace('\x01', ' ').replace('\x02', ' ')
    if '|' in req or '[' in req.replace('=[', '='):
        return None
    toks = req.replace('(', ' ').replace(')', ' ').replace(' : ', ' ').split()
    out = []
    for tk in toks:
        mf = re.fullmatch(r'(--[a-z][a-z0-9-]*)=\[?([A-Z][A-Z0-9_]*)(?:=([A-Z][A-Z0-9_]*))?(?:,\.\.\.)?\]?', tk)
        if mf:
            fl, ph = mf.group(1), mf.group(2)
            if re.search(r'secret|password|token|api-key', fl):
                return None
            c = _choice_first(helptext, fl, ph)
            sv = None if c or mf.group(3) else _shape_value(helptext, fl, ph)
            if c:
                out.append(f'{fl}={c}')
            elif sv:
                out.append(f'{fl}={sv}')
            else:
                out.append(f'{fl}={ph}' + (f'={mf.group(3)}' if mf.group(3) else ''))
        elif re.fullmatch(r'--[a-z][a-z0-9-]*', tk):
            out.append(tk)
        elif re.fullmatch(r'[A-Z][A-Z0-9_]*', tk):
            # 最初の位置引数（主リソース）だけを既存リソースの ID の名前（`JOB` → `JOB_ID`）にし、ほか（`POLICY_FILE` 等）は metavar のまま
            # 検索クエリの位置引数（`QUERY`）は既存リソースの ID ではないため `_ID` を付けない（#2197 のレビュー: entries search の `QUERY_ID`）
            out.append(_id_name(tk) if not any(re.fullmatch(r'[A-Z][A-Z0-9_]*', x) for x in out) and tk not in _NONID_POS else tk)
        elif tk in ('...',):
            continue
        else:
            return None
    upd = ''
    if full.split()[-1] in ('update', 'patch', 'delete'):
        # 既存のリソースを変える・消すコマンドで、SYNOPSIS の必須部分に対象を名指す位置引数が無いもの（リソースを `--api` 等の任意のフラグで
        # 渡す形）は、対象を決められないので最小の例を作らない。update は更新するフィールドも 1 つ足し、足せなければ作らない
        # （#1453 r1 の Codex P1: alpha apihub apis update の最小の例が `--project` だけだった。labels の例の規則と同じく、補えなければ外す）
        if not any(re.fullmatch(r'[A-Z][A-Z0-9_]*', x) for x in out):
            return 'notarget'
        if full.split()[-1] in ('update', 'patch'):
            upd, _uc = _update_pick(t, helptext)
            if not upd:
                return 'nofield'
    # SYNOPSIS が必須として持つ `--project=PROJECT` は PROJECT_ID にし、一律の `--project=PROJECT_ID` を重ねない（#2197 のレビュー: entries search に二重）
    out = ['--project=PROJECT_ID' if re.fullmatch(r'--project=\[?PROJECT\]?', x) else x for x in out]
    # AGENTS.md の gcp-* 例外 (4): SYNOPSIS が必須とする引数・フラグだけを渡す。SYNOPSIS が必須としない `--project` は足さない
    # （組織・フォルダー・排他フラグで対象を決めるコマンドでは gcloud が拒否する。収録済み main の最小例にも `--project` は無い）
    return (full + ' ' + ' '.join(out)).strip(), choice, first, upd


def _aip_current(path, full):
    """旧 ai-platform のコマンドに対応する現行のコマンドの案内。AIP_CURRENT にあり、そのページ（../ai/）に見出しが実在するときだけ具体名を出す。"""
    import os as _os
    cur = AIP_CURRENT.get(full)
    if cur:
        pg = _os.path.join(_os.path.dirname(_os.path.dirname(_os.path.abspath(path))), 'ai', cur[1])
        if _os.path.exists(pg) and re.search(r'^### ' + re.escape(cur[0]) + r'$', open(pg).read(), re.M):
            return f'`{cur[0]}` (`gcloud/ai/{cur[1]}` of this skill)'
    return '`gcloud ai` (the `gcloud/ai/` pages of this skill)'


def _deprecated_cmds(s):
    """ページの非推奨のコマンド: gen_machine.py の「Deprecated alpha / beta commands」の行に挙がるものと、GA の help の DESCRIPTION が
    (DEPRECATED) で始まるもの。"""
    out = set()
    for ln in re.findall(r'^- Deprecated alpha / beta commands \([^\n]*$', s, re.M):
        out |= set(re.findall(r'`(gcloud [a-z0-9 -]+)`: "', ln))
    for m in GA_BLOCK.finditer(s):
        if re.search(r'^DESCRIPTION\n +(?:\([A-Z]+\) )*\(DEPRECATED\) ', m.group(2), re.M):
            out.add(m.group(1).strip())
    return out


# SYNOPSIS の metavar のままでは gcloud の解析を通らない最小の例の値（596.0.1 のパース検査で確認）。値は入れず（AGENTS.md の gcp-* 例外 (4)）、足すのは必須フラグのプレースホルダーだけ。
# キーは track を除いたコマンド、値は (置き換える引数, 置き換え後, Adapted 行に足す句)
MINEX_VALUE = {
    'gcloud workbench instances restore': ('--snapshot=SNAPSHOT', '--snapshot=SNAPSHOT --snapshot-project=SNAPSHOT_PROJECT',
        'gcloud also requires `--snapshot-project` together with `--snapshot`, so both are passed'),
}


def minex(path, check=False):
    """ページのどのトラックの help にも EXAMPLES が無いコマンドに、SYNOPSIS から作った最小の例を足す（冪等）。
    GA があれば GA の help の後ろ、無ければ例を載せるトラック（beta があれば beta、無ければ alpha）の help の後ろに置く。"""
    s = open(path).read()
    blocks = list(_MINEX_BLOCK.finditer(s))
    bycmd = {}
    for m in blocks:
        w = m.group(1).split()
        tr = w[1] if len(w) > 1 and w[1] in ('alpha', 'beta') else 'ga'
        base = ' '.join(x for x in w if x not in ('alpha', 'beta')) if tr != 'ga' else m.group(1)
        bycmd.setdefault(base, {})[tr] = m
    ins, added, mut, upds, skipped = [], [], [], [], []
    deps = _deprecated_cmds(s)
    for base, tr in bycmd.items():
        if any('\nEXAMPLES\n' in '\n' + mm.group(2) for mm in tr.values()):
            continue
        # 非推奨のコマンド（gen_machine.py の Notes 行に挙がる alpha / beta、DESCRIPTION が (DEPRECATED) の GA）には例を作らない
        if any(mm.group(1) in deps for mm in tr.values()) and all(mm.group(1) in deps for mm in tr.values()):
            continue
        # コマンドグループの見出し（同じページの別の見出しがその下のコマンド）と、IAM ポリシー全体を置き換える set-iam-policy
        # （help の例を外した理由と同じ。Notes の Removed 行）には足さない
        if any(b.startswith(base + ' ') for b in bycmd) or base.split()[-1] == 'set-iam-policy':
            continue
        if any(re.search(r'^EXAMPLES$', _prevhelp(mm.group(1)), re.M) for k, mm in tr.items() if k != 'ga'):
            continue
        # help の例を外したコマンド（Notes の Removed 行に名前が出るもの。#1453 r1 の apihub plugins create 等）は、EXAMPLES の見出しが消えていても
        # 最小の例を作らない（「help に EXAMPLES が無い」と書くことになり、外した理由とも食い違う）
        if any(ln.startswith('- Removed from the official examples:') and any(f'`{mm.group(1)}`' in ln for mm in tr.values())
               for ln in s.splitlines()):
            continue
        m = tr.get('ga') or tr.get('beta') or tr.get('alpha')
        if s[m.end():].startswith('\n' + MINEX):
            continue
        body = m.group(2)
        syn = re.search(r'^SYNOPSIS\n(.*?)(?=^[A-Z][A-Z /-]+\n|\Z)', body, re.S | re.M)
        if not syn:
            continue
        helptext = body if m is tr.get('ga') else (_prevhelp(m.group(1)) or body)
        r = minimal_example(m.group(1), syn.group(1), helptext)
        if r in ('notarget', 'nofield'):
            skipped.append((m.group(1), r))
            continue
        if not r:
            continue
        cmd, choice, first, upd = r
        _mv = MINEX_VALUE.get(' '.join(x for x in m.group(1).split() if x not in ('alpha', 'beta')))
        if _mv and _mv[0] in cmd:
            cmd = cmd.replace(_mv[0], _mv[1])
        else:
            _mv = None
        verb = m.group(1).split()[-1]
        what = 'it passes only the arguments and flags that the SYNOPSIS requires, with placeholders'
        for _q in _NONID_POS:
            if re.search(r'(?<!\S)' + _q + r'(?!\S)', cmd):
                what += f'; `{_q}` is a search query string, not a resource ID, so it is not written as `{_q}_ID`'
        if choice:
            what += '; for each required choice it uses the first alternative (`' + '`, `'.join(choice) + '`)'
        if first:
            what += '; for each group of which at least one is required it uses the first flag (`' + '`, `'.join(first) + '`)'
        if _mv:
            what += '; ' + _mv[2]
        if upd:
            what += '; the SYNOPSIS marks every update flag as optional, so add the flag for the field you want to change before running it, since the command needs at least one'
            upds.append((m.group(1), upd))
        if path.rsplit('/', 1)[-1] in PAGE_CAUTION:
            what += ('; syntax reference only: `ml.googleapis.com` is no longer available on Google Cloud after January 31, 2025 (Caution above and '
                     'Notes); for the current service, use ' + _aip_current(path, m.group(1)))
        elif _mutating(verb, cmd):
            what += '; check the target first with the `describe` command of the same group where it exists (see Notes)'
            mut.append(m.group(1))
        ins.append((m.end(), '\n' + MINEX + '; ' + what + '.\n\n```bash\n' + render(cmd) + '\n```\n'))
        added.append(m.group(1))
    if not ins and not skipped:
        return False
    ns = s
    for pos, txt in sorted(ins, reverse=True):
        ns = ns[:pos] + txt + ns[pos:]
    note = ''
    if ins:
        note = ('- Adapted from the official docs: the help of ' + ' / '.join(f'`{x}`' for x in sorted(added))
                + (' has' if len(added) == 1 else ' have') + ' no EXAMPLES in any release track on this page; this page adds a minimal example after '
                + ('its' if len(added) == 1 else 'each') + ' help text, built from the SYNOPSIS: the required positional arguments and flags only, with '
                'placeholders (`*_ID` for resource arguments, the metavar for flags, and the first value for flags that take one of a list of values)'
                + '; optional arguments are left out.'
                + (' Before running ' + ' / '.join(f'`{x}`' for x in sorted(mut)) + ', which change resources or send a request, check the target with '
                   'the `describe` command of the same group where it exists, with the same project, location and ID as the change.' if mut else '')
                + (' These examples, like the help text, are a reference for the command syntax only: `ml.googleapis.com` is no longer available on '
                   'Google Cloud after January 31, 2025 (see the Caution lines and the About line); for the current service, use `gcloud ai` (the '
                   '`gcloud/ai/` pages of this skill)'
                   + ''.join(f'; for `{x}`, `{AIP_CURRENT[x][0]}`' for x in sorted(added) if x in AIP_CURRENT and _aip_current(path, x) != '`gcloud ai` (the `gcloud/ai/` pages of this skill)')
                   + '.' if path.rsplit('/', 1)[-1] in PAGE_CAUTION else '')
                + ''.join(f' The minimal example of `{c}` has no update flag, because the SYNOPSIS marks every update flag as optional: add the flag for '
                          'the field to change (see the update flags on this page) before running it' + MINEX_NO_PROPERTY.get(c, '.') for c, u in upds)
                + '\n')
    for c, why in skipped:
        note += (f'- No example (not in the official docs): the help of `{c}` has no EXAMPLES in any release track on this page, and '
                 + ('its SYNOPSIS has no required argument that names the resource to change (the resource is given with optional flags)'
                    if why == 'notarget' else 'its SYNOPSIS has no update flag that takes a single value to use as a placeholder')
                 + ', so this page adds no minimal example for it; see the SYNOPSIS and the flag descriptions above'
                 + (' and the help text and EXAMPLES of the GA command on the page linked below' if re.search(r'^- The alpha / beta commands on this page have GA versions', s, re.M) else '')
                 + '.\n')
    if note not in ns and '## Notes\n\n' in ns:
        i = ns.index('## Notes\n\n') + len('## Notes\n\n')
        ns = ns[:i] + note + ns[i:]
    # 共通の「Examples are verbatim from `gcloud help`」行にも、最小の例は help に無いものである旨を添える（ページ内の記述が矛盾しないように）
    _vx = ' The minimal examples after the help text of commands without EXAMPLES are not from `gcloud help` (see the Adapted from line above).'
    if ins and _vx not in ns:
        ns = re.sub(r'^(- Examples are verbatim from `gcloud help`[^\n]*)$', lambda _m: _m.group(1) + _vx, ns, count=1, flags=re.M)
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


# runnable form が 1 つも無いページで、Notes が runnable form を案内する句（#1271 r18 の Codex P2 の後続: 重複した runnable form を外した後に残る）
_RUN_REFS = [(' in the example and its runnable form', ' in the example'), (' in the example and in its runnable form', ' in the example'),
             (' to the example and its runnable form', ' to the example'), (', those descriptions and the runnable forms', ' and those descriptions'),
             (', in the examples, their descriptions and the runnable form', ', in the examples and their descriptions')]
_GA_ON = ' (including their runnable forms)'


def runnable_refs(path, check=False):
    """runnable form（MARK）が無いページの Notes から、runnable form を案内する句を外す（冪等）。別ページの GA を案内する行の
    「(including their runnable forms)」は、案内先のどのページにも runnable form が無ければ外す。"""
    import os as _os
    s = open(path).read()
    ns = s
    if MARK not in s:
        for a, b in _RUN_REFS:
            ns = ns.replace(a, b)
    for ln in re.findall(r'^- The alpha / beta commands on this page have GA versions;[^\n]*$', ns, re.M):
        if _GA_ON not in ln:
            continue
        hosts = re.findall(r'\]\(\./([^)]+\.md)\)', ln)
        d = _os.path.dirname(path)
        if hosts and not any(_os.path.exists(_os.path.join(d, h)) and MARK in open(_os.path.join(d, h)).read() for h in hosts):
            ns = ns.replace(ln, ln.replace(_GA_ON, ''))
    if ns == s:
        return False
    if check:
        print(path)
    else:
        open(path, 'w').write(ns)
    return True


# ---------------------------------------------------------------- gcp-data-pipelines（2026-11-28、gcloud 593.0.0 のパース検査で失敗した help の例）
# runnable form（GA の EXAMPLES）は FILE_FIXES で直し、Notes に Corrected 行が付く。alpha / beta の EXAMPLES や、1 つのコマンドに直せない例は WARN で注記する
FILE_FIXES += [
    (re.compile(r'^dataproc-workflow-templates-(?:set|remove)-dag-timeout\.md$'), re.compile(r'(?<=[0-9a-z])"$'), '',
     'the example ends with a stray double quote (`--dag-timeout=2h"` / `--region=us-central1"`), which leaves an unterminated quoted string in bash '
     '(the command does not run); the runnable form removes it'),
    (re.compile(r'^dataproc-clusters-gke\.md$'), re.compile(r"(--pools='name=workers,roles=spark-drivers;spark-executors,machineType=n2-standard-8)$"), r"\1'",
     "the last example wraps the second `--pools` value inside its single quotes and has no closing quote (`machin\\` + `eType=n2-standard-8` at the end), "
     "so the shell waits for the end of the string; the runnable form joins the value and closes the quote"),
    (re.compile(r'^dataflow-jobs\.md$'), re.compile(r'^gcloud dataflow jobs update-options (?=--)'), 'gcloud dataflow jobs update-options JOB_ID ',
     'the `update-options` examples give no job, but the SYNOPSIS requires the `JOB_ID` positional argument (gcloud 593.0.0: "argument JOB_ID: Must be specified."); '
     'the runnable forms add `JOB_ID` (replace it with the ID of the running job; `--region` defaults to `us-central1`)'),
    (re.compile(r'^dataflow-flex-template\.md$'), re.compile(r'--image-gcr-path=gcr://path-to-store-image'), '--image-gcr-path=us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE',
     "the example passes `--image-gcr-path=gcr://path-to-store-image`; gcloud 593.0.0 rejects it (\"Must begin with '[multi-region.]gcr.io/' or '[region.]-docker.pkg.dev/'\"), "
     'and Container Registry (`gcr.io`) was shut down on March 18, 2025 (https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr), '
     'so the runnable form uses an Artifact Registry path (`us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE`)'),
    (re.compile(r'^dataflow-flex-template\.md$'), re.compile(r'--image=gcr://image-path'), '--image=us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG',
     'the example passes `--image=gcr://image-path`, which is not an image path (an image path has no `gcr://` scheme), and Container Registry was shut down on March 18, 2025; '
     'the runnable form uses an Artifact Registry image path (`us-central1-docker.pkg.dev/PROJECT_ID/REPOSITORY/IMAGE:TAG`). The `--metadata-file` in these examples '
     'is a local file, which must exist when the command runs'),
    (re.compile(r'^dataproc-workflow-templates-add-job-1\.md$'), re.compile(r'(add-job hadoop --step-id=\S+) --class=my-class --jar=my-jar\.jar'), r'\1 --class=my-class --jars=my-jar.jar',
     'the Hadoop example passes both `--class` and `--jar`, which the SYNOPSIS makes mutually exclusive (`(--class=MAIN_CLASS | --jar=MAIN_JAR)`; gcloud 593.0.0: '
     '"Exactly one of (--class | --jar) must be specified."). The text runs the main method of `my-class` from `my-jar`, so the runnable form passes the class with '
     '`--class` and the jar with `--jars` (the jar files on the classpath)'),
    (re.compile(r'^dataproc-workflow-templates-add-job-1\.md$'), re.compile(r'^(gcloud dataproc workflow-templates add-job pyspark) (?=--step-id=)'), r'\1 PY_FILE ',
     'the PySpark example gives no main Python file, but the SYNOPSIS requires the `PY_FILE` positional argument (gcloud 593.0.0: "argument PY_FILE: Must be specified."); '
     'the runnable form adds `PY_FILE` (replace it with the main `.py` file of the job)'),
    (re.compile(r'^dataproc-workflow-templates-export\.md$'), re.compile(r'--version=1\.0\b'), '--version=1',
     'the example passes `--version=1.0`; the template version is an integer, and gcloud 593.0.0 rejects `1.0` ("argument --version: invalid int value: \'1.0\'"), '
     'so the runnable form uses `--version=1`'),
    (re.compile(r'^datastream-connection-profiles-1\.md$'), re.compile(r'^(gcloud datastream connection-profiles discover) CONNECTION_PROFILE (?=--location=)'), r'\1 ',
     'the `discover` examples pass a `CONNECTION_PROFILE` positional argument, but the SYNOPSIS of `discover` has no positional argument (the profile is named with '
     '`--connection-profile-name` or given with `--connection-profile-object-file`; gcloud 593.0.0: "unrecognized arguments: CONNECTION_PROFILE"); the runnable forms drop it'),
    (re.compile(r'^datastream-connection-profiles-1\.md$'), re.compile(r'--recursive=true\b'), '--full-hierarchy',
     'the first `discover` example passes `--recursive=true`; `--recursive` is a boolean flag that takes no value (gcloud 593.0.0: "argument --recursive: ignored explicit '
     'argument \'true\'"), and the help marks it as deprecated ("The --recursive option is deprecated; use --full-hierarchy instead."), so the runnable form uses `--full-hierarchy`'),
    (re.compile(r'^datastream-connection-profiles-1\.md$'), re.compile(r'(--type=mongodb) (--mongodb-password=fakepassword .*--mongodb-host-addresses=\S+)$'),
     r'\1 \2 --mongodb-standard-connection-format',
     'the MongoDB `create` example omits the connection format, which the SYNOPSIS requires (`(--mongodb-srv-connection-format | --mongodb-standard-connection-format)`; '
     'gcloud 593.0.0 rejects the example), so the runnable form adds `--mongodb-standard-connection-format` (the example gives a host and port, not an SRV record)'),
]


# datastream connection-profiles create / update の help の例は、パスワード・Salesforce のセキュリティ トークン・OAuth 2.0 クライアント シークレットを
# コマンドラインに直書きする（見本値 fakepassword / fakesecuritytoken / fakesecret）。実際の値はシェル履歴とプロセス一覧に残るため、
# 同じコマンドの SYNOPSIS で同じグループの選択肢になっている prompt 系のフラグ（gcloud 593.0.0 の help にある）へ、help の例と runnable form の両方で置き換える
# （2026-11-28 の gcp-data-pipelines の PR 前検査。MongoDB の runnable form は FILE_FIXES が先に同じ置き換えをする）
_DS_SECRET = [
    ('--oracle-password=fakepassword', '--oracle-prompt-for-password'),
    ('--mysql-password=fakepassword', '--mysql-prompt-for-password'),
    ('--postgresql-password=fakepassword', '--postgresql-prompt-for-password'),
    ('--sqlserver-password=fakepassword', '--sqlserver-prompt-for-password'),
    ('--salesforce-password=fakepassword', '--salesforce-prompt-for-password'),
    ('--salesforce-security-token=fakesecuritytoken', '--salesforce-prompt-for-security-token'),
    ('--salesforce-oauth2-client-secret=fakesecret', '--salesforce-prompt-for-oauth2-client-secret'),
    ('--mongodb-password=fakepassword', '--mongodb-prompt-for-password'),
]


def _ds_secret_fixes(verb, pairs):
    """HELP_TEXT_FIXES の項目列（最初の 1 つにだけ Adapted 行の説明と Notes の Corrected 行を付ける）。Notes は値を `=` で続けて書かない
    （秘密情報パターンの検査に一致させないため。見本値の名前は別に挙げる）。"""
    flags = ', '.join(f'`{o.split('=')[0]}`' for o, _ in pairs)
    _v = list(dict.fromkeys(o.split('=')[1] for o, _ in pairs))
    vals = ('the sample values ' if len(_v) > 1 else 'the sample value ') + ', '.join(f'`{v}`' for v in _v)
    news = ', '.join(f'`{n}`' for _, n in pairs)
    what = 'passwords' + (', the Salesforce security token and the Salesforce OAuth 2.0 client secret' if any('security-token' in o for o, _ in pairs) else '')
    part = (f'the `{verb}` examples ask for the {what} with the prompt flags of the same command instead of passing them on the command line (Notes)')
    note = (f'Corrected from the official docs: the `{verb}` examples in `gcloud help` pass the {what} on the command line '
            f'({flags}, with {vals}), where a real value stays in the shell history and is visible in the process list; the examples here, and the runnable '
            f'form where the page has one, use {news} instead, the alternatives that the SYNOPSIS of the same command lists in the same group (the help describes them as "Prompt for the ..." '
            'flags, for example "Prompt for the password used to connect to the database."), so gcloud asks for the value when the command runs. To read the value from Secret Manager instead, use the '
            '`--*-secret-manager-stored-*` flag of the same group (see FLAGS)')
    return [(o, n, part if i == 0 else '', note) if i == 0 else (o, n, '') for i, (o, n) in enumerate(pairs)]


HELP_TEXT_FIXES.setdefault('datastream-connection-profiles-1.md', []).extend(_ds_secret_fixes('create', _DS_SECRET))
HELP_TEXT_FIXES.setdefault('datastream-connection-profiles-2.md', []).extend(_ds_secret_fixes('update', [x for x in _DS_SECRET if x[0].split('=')[1] == 'fakepassword']))
# composer environments storage dags / data / plugins の export / import の例は、環境を位置引数（`export myenv ...`）で渡すが、SYNOPSIS に位置引数は無く
# `(--environment=ENVIRONMENT : --location=LOCATION)` で指定する（gcloud 593.0.0: "unrecognized arguments: myenv"。#1342 の Codex P0）。
# 例は `$ ` の無い行で、_adapt_examples() の対象外のため、help 本文の文字列で直す。前置きの部分一致（`<verb> myenv `）で 1 ページ 4 つの例をまとめて直す
# （import の 2 つ目は 1 つ目の行の後ろに `--destination=bar` が続く形）。plugins の 2 つ目の export は位置引数の `file2.py subdir1/file3.py` も
# 受け付けられない（--source は 1 つのパス）。例の後の結果の木に file2.py が無く、dags / data の同じ例は `--source=subdir1/file3.py` なので、それに合わせる
_CMP_ST_WHY = ('Corrected from the official docs: the `export` and `import` examples of `gcloud composer environments storage {g}` pass the environment as a '
               'positional argument (for example `gcloud composer environments storage {g} export myenv --destination=/foo` and '
               '`gcloud composer environments storage {g} import myenv --source=/foo`), but the SYNOPSIS of these commands has no positional argument and '
               'takes the environment with `(--environment=ENVIRONMENT : --location=LOCATION)`; gcloud 593.0.0 rejects the examples ("unrecognized arguments: '
               'myenv"). This page writes `--environment=myenv --location=LOCATION` in the four examples (Adapted; `LOCATION` is the region of the environment)')
_CMP_PLUGINS_SRC = ('Corrected from the official docs: the second `export` example of `gcloud composer environments storage plugins` also passes the files to export '
                    'as positional arguments (`gcloud composer environments storage plugins export myenv file2.py subdir1/file3.py --destination=/foo`); the command '
                    'takes them with `--source=SOURCE`, a single path ("An optional relative path to a file or directory to be exported from the plugins/ '
                    'subdirectory in the environment\'s Cloud Storage bucket."), and gcloud 593.0.0 rejects `file2.py subdir1/file3.py` even with `--environment` '
                    '("unrecognized arguments: ..."). The resulting directory structure that the help shows after the example has `/foo/file3.py` but no '
                    '`file2.py`, and the same example of `storage dags export` passes `--source=subdir1/file3.py`, so this page writes '
                    '`--environment=myenv --location=LOCATION --source=subdir1/file3.py --destination=/foo` there (Adapted)')
for _g in ('dags', 'data', 'plugins'):
    HELP_TEXT_FIXES.setdefault(f'composer-environments-storage-{_g}.md', []).extend(
        ([(f'storage plugins export myenv file2.py subdir1/file3.py --destination=/foo',
           'storage plugins export --environment=myenv --location=LOCATION --source=subdir1/file3.py --destination=/foo',
           'the second `export` example passes the file to export with `--source` (Notes)', _CMP_PLUGINS_SRC)] if _g == 'plugins' else [])
        # export と import は別の GA ブロックなので、Adapted 行の説明はそれぞれに書く（Notes の Corrected 行は同じ文を両方に付け、hnotes の重複除去で 1 行にする）。
        # import はバケットを書き換える変更系の操作なので、変更系の例の一般規則（_mutate_rewrite()、`$ ` の行にだけ当たる）と同じく末尾に
        # `--project=PROJECT_ID` を足し、5 要素目の 'mutate:import' で Notes の --project の Corrected 行（`delete` / `import`）にも載せる。
        # export はローカル（または指定先）に書くだけなので足さない（2026-11-28 の coordinator 判断）。行末の改行まで一致させ、2 つの例を別々に直す
        + [(f'storage {_g} export myenv ', f'storage {_g} export --environment=myenv --location=LOCATION ',
            'the `export` examples name the environment with `--environment=myenv --location=LOCATION` instead of a positional argument (Notes)',
            _CMP_ST_WHY.format(g=_g)),
           (f'storage {_g} import myenv --source=/foo\n',
            f'storage {_g} import --environment=myenv --location=LOCATION --source=/foo --project=PROJECT_ID\n',
            'the `import` examples name the environment with `--environment=myenv --location=LOCATION` instead of a positional argument, and name the '
            'target project with the `PROJECT_ID` placeholder (Notes)',
            _CMP_ST_WHY.format(g=_g), ('mutate:import',)),
           (f'storage {_g} import myenv --source=/foo --destination=bar\n',
            f'storage {_g} import --environment=myenv --location=LOCATION --source=/foo --destination=bar --project=PROJECT_ID\n',
            '', _CMP_ST_WHY.format(g=_g), ('mutate:import',))])
# storage data / plugins export の例の後の説明は、書き出したオブジェクトを `gs://the-bucket/dags/subdir1/file3.*` と書く（dags のページの文の写し）。
# 同じ例の構成図と `--source` の説明は data/（plugins/）なので、そのページのディレクトリに直す（#1342 の Codex P2）
for _g, _ext in (('data', 'txt'), ('plugins', 'py')):
    HELP_TEXT_FIXES.setdefault(f'composer-environments-storage-{_g}.md', []).append((
        f"'gs://the-bucket/dags/subdir1/file3.{_ext}'", f"'gs://the-bucket/{_g}/subdir1/file3.{_ext}'",
        f'the sentence after the second `export` example names the exported object in the `{_g}/` directory (Notes)',
        f"Corrected from the official docs: after the second `export` example, the help says \"No local files would be overwritten since "
        f"'gs://the-bucket/dags/subdir1/file3.{_ext}' was written to '/foo/file3.{_ext}' instead of 'foo/subdir1/file3.{_ext}'.\", naming the `dags/` "
        f"directory, while the bucket structure in the same example has the file under `{_g}/` (`+-- {_g}` / `subdir1` / `file3.{_ext}`) and the `--source` "
        f"description says \"to be exported from the {_g}/ subdirectory in the environment's Cloud Storage bucket\"; this page writes "
        f"`'gs://the-bucket/{_g}/subdir1/file3.{_ext}'` there (Adapted)"))
# composer environments の database-failover / fetch-database-properties / list-workloads の help は、例の `$ gcloud ...` を前の文の `run:` と
# 同じ行に置く（help の書式の崩れ）。`$ ` で始まる行だけが例として扱われ、変更系の --project・SYNOPSIS が求める --location の規則が当たらない
# （#1342 の Codex P2: 短い ID の例に --location が無い）。例の前処理（EX_PRE_FIXES）で `$ gcloud` を独立した行に分け、一般の規則に任せる
# → #1344 で一般規則（MIDLINE_EX、iam_note() の例の前処理）に置き換えた。出力の Adapted 行・Notes の文言は同じ
# composer environments run の例は `$ ` の無い行で（EXAMPLES の 3 つと `[-- CMD_ARGS ...]` の説明の 1 つ）、短い ID の環境 `myenv` に
# SYNOPSIS が求める --location（"To set the location attribute" に default は無く、composer/location のプロパティか完全修飾名）が無い（#1342 の Codex P2）。
# `$ ` の行と同じく、変更系の動詞（run）の規則で `--project=PROJECT_ID` と `--location=LOCATION` を `--` の前（_add_flag と同じ位置）に足す
_CMP_RUN_WHY = ('Corrected from the official docs: the examples of `gcloud composer environments run` (the three in EXAMPLES and the one in the '
                '`[-- CMD_ARGS ...]` description) are lines without `$ `, which name the environment by the short ID `myenv` and pass neither `--location` nor '
                'the project; the SYNOPSIS is `(ENVIRONMENT : --location=LOCATION)`, and the help lists for the location attribute only a fully specified '
                'name, `--location` or the property `composer/location`. This page adds `--project=PROJECT_ID` and `--location=LOCATION` before `--` (or at '
                'the end), as for the other examples that change resources (Adapted)')
HELP_TEXT_FIXES.setdefault('composer-environments-run.md', []).extend([
    ('run myenv dags trigger -- some_dag --run_id=foo', 'run myenv dags trigger --project=PROJECT_ID --location=LOCATION -- some_dag --run_id=foo',
     'the examples, and the example in the `[-- CMD_ARGS ...]` description, add `--project=PROJECT_ID` and `--location=LOCATION` (Notes)', _CMP_RUN_WHY,
     ('mutate:run', 'attr:--location=LOCATION')),
    ('run myenv trigger_dag -- some_dag', 'run myenv trigger_dag --project=PROJECT_ID --location=LOCATION -- some_dag', '', _CMP_RUN_WHY),
    ('run myenv dags list\n', 'run myenv dags list --project=PROJECT_ID --location=LOCATION\n', '', _CMP_RUN_WHY),
])
# dataproc clusters create / workflow-templates set-managed-cluster の `--scopes` の説明の例（`$ ` の行だがフラグの説明の中で、一般の規則は EXAMPLES だけに当たる）も
# 短い ID だけで --region が無い。EXAMPLES の例と同じく --project=PROJECT_ID と --region=REGION を足す（#1342 の Codex P2 の同型）
_DP_SCOPES_WHY = ('Corrected from the official docs: the two examples in the `--scopes` description of `{c}` give only {what} and `--scopes`, without '
                  '`--region`, which the SYNOPSIS requires with the short name (`({pos} : --region=REGION)`; the help lists for the region attribute only a '
                  'fully specified name, `--region` or the property `dataproc/region`), and without the project; this page adds `--project=PROJECT_ID` and '
                  '`--region=REGION` to both, as for the examples in EXAMPLES (Adapted)')
_I16 = ' ' * 16
for _pg, _c, _vb, _what, _pos, _pairs in (
        ('dataproc-clusters-create.md', 'gcloud dataproc clusters create', 'create', 'the cluster name', 'CLUSTER',
         [(_I16 + '--scopes https://www.googleapis.com/auth/bigtable.admin\n', _I16 + '--scopes https://www.googleapis.com/auth/bigtable.admin \\\n'
           + _I16 + '--project=PROJECT_ID \\\n' + _I16 + '--region=REGION\n'),
          (_I16 + '--scopes sqlservice,bigquery\n', _I16 + '--scopes sqlservice,bigquery \\\n' + _I16 + '--project=PROJECT_ID \\\n' + _I16 + '--region=REGION\n')]),
        ('dataproc-workflow-templates-set-managed-cluster.md', 'gcloud dataproc workflow-templates set-managed-cluster', 'set-managed-cluster',
         'the template name', 'TEMPLATE',
         [(_I16 + '--scopes https://www.googleapis.com/auth/bigtable.admin\n', _I16 + '--scopes https://www.googleapis.com/auth/bigtable.admin \\\n'
           + _I16 + '--project=PROJECT_ID \\\n' + _I16 + '--region=REGION\n'),
          (_I16 + 'example-cluster --scopes sqlservice,bigquery\n', _I16 + 'example-cluster --scopes sqlservice,bigquery \\\n' + _I16
           + '--project=PROJECT_ID \\\n' + _I16 + '--region=REGION\n')])):
    _w = _DP_SCOPES_WHY.format(c=_c, what=_what, pos=_pos)
    HELP_TEXT_FIXES.setdefault(_pg, []).extend([
        (_pairs[0][0], _pairs[0][1], 'the examples in the `--scopes` description add `--project=PROJECT_ID` and `--region=REGION` (Notes)', _w,
         ('mutate:' + _vb, 'attr:--region=REGION')),
        (_pairs[1][0], _pairs[1][1], '', _w)])
# data-fusion remove-iam-policy-binding の 1 つ目の例の説明は、add-iam-policy-binding の説明の写しで「付与する」と書く（"To set someone@example.com to have
# roles/datafusion.admin permission for ..."）。例は binding を外すコマンドなので、説明を remove に直す（#1344 の Codex P0）。namespace の例の説明は
# "To run the same command ..." で 1 つ目を指すので、そのままで同じ意味になる。_adapt_examples() が INSTANCE_ID にした後の文に当てる
HELP_TEXT_FIXES.setdefault('data-fusion-remove-iam-policy-binding.md', []).append((
    'To set someone@example.com to have roles/datafusion.admin permission for\n    instance INSTANCE_ID',
    'To remove the roles/datafusion.admin permission of someone@example.com for\n    instance INSTANCE_ID',
    'the description of the first example says that it removes the binding (Notes)',
    'Corrected from the official docs: the description of the first `gcloud beta data-fusion remove-iam-policy-binding` example says "To set someone@example.com '
    'to have roles/datafusion.admin permission for instance my-instance in project my-project, location in my-location, run:", the description of the '
    '`add-iam-policy-binding` example, while the command removes that binding (NAME: "removes an IAM policy binding to a Cloud Data Fusion instance"); this page '
    'writes "To remove the roles/datafusion.admin permission of someone@example.com for instance INSTANCE_ID ..." there (Adapted). The namespace example after it '
    'is described as "the same command" and is left as it is'))
# dataproc clusters gke create の 2 つ目の --pools の例は `roles=spark-drivers;spark-executors`（複数形）だが、同じ help の --pools の表は
# "Valid values are `default`, `controller`, `spark-driver`, `spark-executor`." と単数形を挙げる。同梱 gcloud 593.0.0 の
# command_lib/dataproc/gke_clusters.py の _ARG_ROLE_TO_API_ROLE も単数形だけで、_SplitRoles() は複数形を 'Unrecognized role "spark-drivers".' で拒否する
# （パース検査は --pools の中身を見ないので通る）。help 本文と runnable form の両方を単数形にする（#1346 の Codex P0）
HELP_TEXT_FIXES.setdefault('dataproc-clusters-gke.md', []).append((
    'roles=spark-drivers;spark-executors', 'roles=spark-driver;spark-executor',
    'the second `--pools` value of the last example uses the role names `spark-driver` and `spark-executor` that the `--pools` description lists (Notes)',
    'Corrected from the official docs: the last `gcloud dataproc clusters gke create` example passes `--pools=\'name=workers,roles=spark-drivers;spark-executors,'
    'machineType=n2-standard-8\'`, with the role names in the plural, while the `--pools` description on this page says "Valid values are `default`, '
    '`controller`, `spark-driver`, `spark-executor`."; `_GkeNodePoolTargetParser._SplitRoles()` in `command_lib/dataproc/gke_clusters.py` of Google Cloud '
    'CLI 593.0.0 accepts only those names and rejects the plural ones (\'Invalid value for [--pools]: Unrecognized role "spark-drivers".\'). This page '
    'writes `roles=spark-driver;spark-executor` in the example and its runnable form (Adapted)'))
# datastream streams create / update の --bigquery-destination-config の説明の JSON の例 2 つは、`"merge": {}` の後にカンマが無い（#1350 の Codex P1）。
# json.loads も、gcloud が設定ファイルを読む googlecloudsdk.core.yaml.load（api_lib/datastream/util.py の ParseMessageAndValidateSchema）も読めない。
# 同じ説明の他の例（`"appendOnly": {},`）と同じくカンマを補う。説明の他の JSON の例の末尾のカンマ（`"objectName": "Account", }`）は
# YAML の flow mapping として gcloud が読めるため直さない
for _pg, _ind in (('datastream-streams-1.md', ' ' * 18), ('datastream-streams-2.md', ' ' * 16)):
    HELP_TEXT_FIXES.setdefault(_pg, []).append((
        '"merge": {}\n' + _ind + '"dataFreshness"', '"merge": {},\n' + _ind + '"dataFreshness"',
        'the JSON examples with `"merge": {}` in the `--bigquery-destination-config` description add the comma after it (Notes)',
        'Corrected from the official docs: the two JSON examples with merge mode in the `--bigquery-destination-config` description ("BigQuery configuration '
        'with source hierarchy datasets and merge mode" and "BigQuery configuration with single target dataset and merge mode") write `"merge": {}` and '
        '`"dataFreshness": "3600s"` on consecutive lines without a comma between them, so neither `json.loads` nor `googlecloudsdk.core.yaml.load` (which '
        '`api_lib/datastream/util.py` of Google Cloud CLI 593.0.0 uses to read the file) can parse them ("Expecting \',\' delimiter"); this page writes '
        '`"merge": {},` there, as the append-only examples write `"appendOnly": {},` (Adapted)'))
# metastore services create の --network-config-from-file の説明の YAML の例は、gcloud help の描画で崩れている（#1351 の Codex P1）。
# 定義（同梱 gcloud 593.0.0 の surface/metastore/services/create.yaml の help_text）は "YAML:" の後に `consumers:` と `- subnetwork: ...` の行を
# 並べるが、help は段落を詰めて `YAML: consumers:` とし、`- ` の行をマークダウンの箇条書きとして `+ ` に変えた。定義のとおりの YAML に戻す
HELP_TEXT_FIXES.setdefault('metastore-services-create.md', []).append((
    '          YAML: consumers:\n          + subnetwork:\n            projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}\n'
    '          + subnetwork:\n            projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}\n            ...\n',
    '          YAML:\n\n              consumers:\n              - subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}\n'
    '              - subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}\n              ...\n',
    'the YAML example in the `--network-config-from-file` description is written as in the flag definition (`consumers:` with `- subnetwork:` items; Notes)',
    'Corrected from the official docs: the YAML example in the `--network-config-from-file` description of `gcloud metastore services create` reads '
    '"YAML: consumers: + subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id} + subnetwork: ... ..." in the help, which is not '
    'valid YAML. The flag definition (`help_text` of `network-config-from-file` in `surface/metastore/services/create.yaml` of Google Cloud CLI 593.0.0) '
    'writes "YAML:" followed by the lines `consumers:`, `- subnetwork: projects/{project_id}/regions/{region_id}/subnetworks/{subnetwork_id}` (twice) and '
    '`...`; the help rendering joined the first two lines and turned the `- ` items into `+ ` bullets. This page writes the example as in the definition '
    '(Adapted)'))
# composer environments create の例は --service-account を渡さないが、同じ help の --service-account の説明は "You must explicitly specify a service account." と書く
# （#1342 の Codex P1。SYNOPSIS では任意で、gcloud 593.0.0 のパースは無くても通る）。_adapt_examples() が --project / --location を足した後の形に当てる
_CMP_CREATE_SA = ('Corrected from the official docs: the two `create` examples of `gcloud composer environments create` pass no `--service-account`, while the '
                  '`--service-account` description on this page says "The Google Cloud Platform service account to be used by the node VMs. You must explicitly '
                  'specify a service account. Cannot be updated." (the beta and alpha help say the same). The SYNOPSIS lists the flag in brackets, and '
                  'gcloud 593.0.0 parses the examples with or without it; this page adds `--service-account=SERVICE_ACCOUNT` to both examples (Adapted; replace '
                  '`SERVICE_ACCOUNT` with the service account for the environment, which cannot be changed later)')
HELP_TEXT_FIXES.setdefault('composer-environments-create.md', []).append((
    '            --project=PROJECT_ID \\\n            --location=LOCATION\n',
    '            --project=PROJECT_ID \\\n            --location=LOCATION \\\n            --service-account=SERVICE_ACCOUNT\n',
    'the `create` examples add `--service-account=SERVICE_ACCOUNT`, which the `--service-account` description says must be specified explicitly (Notes)',
    _CMP_CREATE_SA))
WARN['composer-environments-update.md'] = (
    'Incompatible flags: the `gcloud composer environments update env-1 --node-count=8 --remove-labels=production` example combines `--node-count` and '
    '`--remove-labels`, which belong to the group that the help heads "Exactly one of these must be specified"; gcloud 593.0.0 rejects it ("Exactly one of (...) '
    'must be specified."). Run one command per change: `--node-count=8` in one `update` and `--remove-labels=production` in another (with the same '
    '`--location` and project)')
WARN['dataflow-logs.md'] = (
    'Incomplete example: the `gcloud beta dataflow logs list` examples omit the `JOB_ID` positional argument, which the SYNOPSIS requires (gcloud 593.0.0: '
    '"argument JOB_ID: Must be specified."). Add the ID of the job before the flags')
WARN['datapipelines-pipeline.md'] = (
    'Extra argument: the `gcloud beta datapipelines pipeline update abc PIPELINE_NAME` example passes two positional arguments, but the SYNOPSIS takes one (`PIPELINE`); '
    'gcloud 593.0.0 rejects the second ("unrecognized arguments: PIPELINE_NAME"). Pass only the ID of the pipeline')
# Dataproc on GKE runtime 2.0 の非推奨（lifecycle.json の dataproc エントリの quote。生成のたびに照合する）
def _life_entry(svc):
    import json as _json
    import os as _os
    for x in _json.load(open(_os.path.join(_os.path.dirname(_os.path.abspath(__file__)), 'data', 'lifecycle.json'), encoding='utf-8')):
        if x['svc'] == svc:
            return x
    raise KeyError(svc)
_DPGKE = _life_entry('dataproc')
assert 'Dataproc on GKE runtime versions](' in _DPGKE['quote'] and _DPGKE['quote'].endswith(' 2.0 (Spark 3.1) is deprecated.'), _DPGKE['quote']
WARN['dataproc-clusters-gke.md'] = (
    'Deprecated version in an example: the example that passes `--spark-engine-version=\'dataproc-2.0\'` uses Dataproc on GKE runtime version 2.0; the Managed Service '
    'for Apache Spark release notes (September 03, 2024) say "Dataproc on GKE runtime versions 2.0 (Spark 3.1) is deprecated." '
    f'({_DPGKE["url"].removesuffix(".md.txt")}, retrieved {_DPGKE["retrieved"]}); the `--spark-engine-version=3.1` example names Spark 3.1, the Spark version of that '
    'runtime in the same release note. The examples are kept as in the help; for a new cluster, choose a version that the Dataproc on GKE versions page '
    '(https://docs.cloud.google.com/managed-spark/docs/guides/dpgke/gke-versions) does not mark as deprecated')

# iam workload-identity-pools providers create-* / update-*（aws / oidc / saml / x509）の --attribute-mapping の説明にある AWS の既定の
# マッピングは、`attribute.aws_role` の値を 5 つの文字列リテラルを並べて書く（C の連結の書き方。定義の command_lib/iam/flags.yaml も同じ）。
# json.loads も googlecloudsdk.core.yaml.load も読めない（gcp-data-pipelines の反映で scan_struct.py / yaml_gcloud_check.py が検出）。
# カンマを足すと 1 つのキーに値が並ぶだけなので、5 つを連結した 1 つの文字列にする（空白も連結のとおり）。`}` の前のカンマは、
# datastream の例と同じく gcloud の YAML ローダーが読めるため残す。このブロックは既定値の説明で、コマンドが読むファイルではない
_WIP_AWS_OLD = ('              "attribute.aws_role":\n'
                '                  "assertion.arn.contains(\'assumed-role\')"\n'
                '                  " ? assertion.arn.extract(\'{account_arn}assumed-role/\')"\n'
                '                  "   + \'assumed-role/\'"\n'
                '                  "   + assertion.arn.extract(\'assumed-role/{role_name}/\')"\n'
                '                  " : assertion.arn",\n')
_WIP_AWS_NEW = ('              "attribute.aws_role":\n'
                '                  "assertion.arn.contains(\'assumed-role\') ? assertion.arn.extract(\'{account_arn}assumed-role/\')   + \'assumed-role/\'   '
                '+ assertion.arn.extract(\'assumed-role/{role_name}/\') : assertion.arn",\n')
_WIP_AWS_WHY = (
    'Corrected from the official docs: the default attribute mapping for AWS providers in the `--attribute-mapping` description (a JSON block in the flag '
    'definition, `command_lib/iam/flags.yaml` of Google Cloud CLI 593.0.0) writes the value of `"attribute.aws_role"` as five adjacent string literals on '
    'separate lines (`"assertion.arn.contains(\'assumed-role\')"`, `" ? assertion.arn.extract(\'{account_arn}assumed-role/\')"`, `"   + \'assumed-role/\'"`, '
    '`"   + assertion.arn.extract(\'assumed-role/{role_name}/\')"` and `" : assertion.arn"`), which neither `json.loads` nor `googlecloudsdk.core.yaml.load` '
    'of Google Cloud CLI 593.0.0 can parse ("Expecting \',\' delimiter"; "while parsing a flow mapping"). This page writes them as one string, their '
    'concatenation with the spaces inside the literals (Adapted); the comma before `}` is left as in the help, which `googlecloudsdk.core.yaml.load` '
    'reads. The block shows the mapping that applies when no attribute mapping is defined; it is not a file that this command reads, and '
    '`--attribute-mapping` itself takes `KEY=VALUE` pairs (`[KEY=VALUE,...]`)')
for _v in ('create', 'update'):
    for _k in ('aws', 'oidc', 'saml', 'x509'):
        HELP_TEXT_FIXES.setdefault(f'iam-workload-identity-pools-providers-{_v}-{_k}.md', []).append((
            _WIP_AWS_OLD, _WIP_AWS_NEW,
            'the default mapping for AWS providers in the `--attribute-mapping` description writes the value of `"attribute.aws_role"` as one string (Notes)',
            _WIP_AWS_WHY))
# container fleet / hub scopes rbacrolebindings create / update の viewer の例は `--role=viewer` を渡すが、--role の値は admin / edit / view だけ
# （同梱 gcloud 593.0.0 の surface/container/fleet/scopes/rbacrolebindings/create.py・update.py の choices=['admin', 'edit', 'view']。
# `container hub` は fleet の旧称で同じ定義）。以前は runnable form だけを直していた（FILE_FIXES）が、gcp-data-pipelines の反映で
# help 本文の例ごと直す（scan_enum.py が help 本文の 4 行を検出）。runnable form にも同じ置換が当たる
_RBRB_WHY = ('Corrected from the official docs: the viewer examples of `create` and `update` pass `--role=viewer`, but `--role` must be one of `admin`, '
             '`edit` and `view` (the help: "Predefined role to assign to principal (admin, edit, view)"; `choices=[\'admin\', \'edit\', \'view\']` in '
             '`surface/container/fleet/scopes/rbacrolebindings/create.py` and `update.py` of Google Cloud CLI 593.0.0, which `gcloud_main.py` also loads as '
             '`container hub`), and gcloud 593.0.0 rejects the value '
             '("Invalid choice: \'viewer\'. Did you mean \'view\'?"); this page uses `--role=view` in those examples (Adapted)')
for _g in ('fleet', 'hub'):
    HELP_TEXT_FIXES.setdefault(f'container-{_g}-scopes-rbacrolebindings.md', []).append((
        '--scope=SCOPE --role=viewer', '--scope=SCOPE --role=view',
        'the viewer example passes `--role=view`, one of the values that `--role` accepts (Notes)', _RBRB_WHY))
# alloydb instances describe の例の `--view=BASIC/FULL` は 2 つの値を 1 つに書いたもの（VIEW must be one of: basic, full）。
# gcloud 593.0.0 は "Invalid choice: 'basic/full'" で拒否する。以前は runnable form だけを直していた（FILE_FIXES）
_ADB_VIEW_WHY = ('Corrected from the official docs: the `describe` example passes `--view=BASIC/FULL`, the two alternatives written as one value; '
                 '`VIEW must be one of: basic, full` and gcloud 593.0.0 rejects the combined value ("Invalid choice: \'basic/full\'. Did you mean '
                 '\'basic\'?"), so this page passes `--view=basic` in the example (Adapted; use `--view=full` for the full view)')
# iam workforce-pools providers create-oidc / update-oidc の例は --web-sso-assertion-claims-behavior の値を二重引用符の中で折り返す
# （`"merge-user-info-over-id-tok\` + 字下げした `en-claims"`）。結合は既定モードの _join_midtoken() が行うが、その定型の Notes 行は
# 「引数が 2 つに割れる」と書くだけで、二重引用符の中では字下げが値に残る（"Invalid choice"）ことを書かないため、ページ別に補う
_WFP_OIDC_WHY = ('Corrected from the official docs: the example wraps the `--web-sso-assertion-claims-behavior` value inside its double quotes '
                 '(`"merge-user-info-over-id-tok\\` and, indented on the next line, `en-claims"`). Inside double quotes a shell removes the backslash and the '
                 'line break but keeps the indentation in the value, so gcloud 593.0.0 gets `merge-user-info-over-id-tok        en-claims` and rejects it '
                 '("Invalid choice"; `WEB_SSO_ASSERTION_CLAIMS_BEHAVIOR must be one of: assertion-claims-behavior-unspecified, '
                 'merge-user-info-over-id-token-claims, only-id-token-claims`); this page writes the value as `merge-user-info-over-id-token-claims` on one line '
                 '(Adapted)')
for _v in ('create', 'update'):
    PAGE_NOTES.setdefault(f'iam-workforce-pools-providers-{_v}-oidc.md', []).append(_WFP_OIDC_WHY)
for _pg in ('alloydb-instances.md', 'alloydb-instances-1.md'):
    HELP_TEXT_FIXES.setdefault(_pg, []).append((
        '--region=us-central1 --view=BASIC/FULL', '--region=us-central1 --view=basic',
        'the `describe` example passes `--view=basic` instead of the two alternatives `BASIC/FULL` written as one value (Notes)', _ADB_VIEW_WHY))

# ---- agent-platform-ml（gcp-agent-platform-ml: colab / notebooks / workbench）----
# 2026-11-28 のパース検査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した help 例の訂正。ファイル名はすべて gcp-agent-platform-ml にだけ存在する
# （ページの分割で番号が変わっても当たるよう、-1 / -2 の両方に登録する。`old in nb` の照合で、例の無いページには何もしない）。
# colab executions create の例は SYNOPSIS に無い `--runtime-template` を渡す（フラグは `--notebook-runtime-template`）
_COLAB_EXEC_WHY = ('Corrected from the official docs: the `create` example of `gcloud colab executions create` passes '
                   '`--runtime-template=my-runtime-template-id`, but the flag is `--notebook-runtime-template` (SYNOPSIS and REQUIRED FLAGS: '
                   '`--notebook-runtime-template=NOTEBOOK_RUNTIME_TEMPLATE`); gcloud 593.0.0 rejects the example ("unrecognized arguments: '
                   '--runtime-template=my-runtime-template-id (did you mean \'--notebook-runtime-template\'?)"). This page writes '
                   '`--notebook-runtime-template=my-runtime-template-id` in the example (Adapted)')
HELP_TEXT_FIXES.setdefault('colab-executions.md', []).append((
    '--runtime-template=my-runtime-template-id', '--notebook-runtime-template=my-runtime-template-id',
    'the `create` example passes `--notebook-runtime-template` instead of `--runtime-template`, which is not a flag of this command (Notes)', _COLAB_EXEC_WHY))
# notebooks / workbench の diagnose の `--gcs-bucket` の説明は、存在しない IAM 権限 `storage.buckets.writer` を挙げる（Cloud Storage の
# roles-permissions に無い。オブジェクトの書き込みは storage.objects.create）。そのまま権限を探すと設定できない（#1370 r2 の Codex P0）
_GCSB_OLD = 'stored. storage.buckets.writer permissions'
_GCSB_NEW = 'stored. Permission to write objects to the bucket (storage.objects.create)'
for _pg, _cmds in (('workbench-instances-1.md', '`gcloud workbench instances diagnose`'),):
    HELP_TEXT_FIXES.setdefault(_pg, []).append((
        _GCSB_OLD, _GCSB_NEW,
        'the `--gcs-bucket` description of `diagnose` names the Cloud Storage permission `storage.objects.create` (Notes)',
        f'Corrected from the official docs: the `--gcs-bucket` description of {_cmds} in `gcloud help` says "storage.buckets.writer permissions '
        "must be given to project's service account or user credential\". Cloud Storage has no IAM permission named `storage.buckets.writer` "
        '(https://docs.cloud.google.com/iam/docs/roles-permissions/storage, retrieved 2026-11-14, lists the `storage.buckets.*` and `storage.objects.*` '
        'permissions); writing the log files to the bucket takes `storage.objects.create`, which is in, for example, Storage Object Creator '
        '(`roles/storage.objectCreator`) and Storage Legacy Bucket Writer (`roles/storage.legacyBucketWriter`). The help does not say which other '
        'permissions `diagnose` uses (Adapted)'))
# colab / workbench schedules の `--cron-schedule` の説明の cron 式の例は、gcloud のヘルプ描画で `*` が 1 つ落ち 4 フィールドになる
# （SDK のソース command_lib/notebook_executor/flags.py は "1 * * * *" の 5 フィールド）。そのまま使うと作成・更新が失敗する（#1370 の Codex P0）
_CRON_OLD = '"CRON_TZ=America/New_York 1 * * * ", or "TZ=America/New_York 1 * * *\n          ".'
_CRON_NEW = '"CRON_TZ=America/New_York 1 * * * *", or "TZ=America/New_York 1 * * *\n          *".'
for _g in ('colab', 'workbench'):
    HELP_TEXT_FIXES.setdefault(f'{_g}-schedules.md', []).append((
        _CRON_OLD, _CRON_NEW,
        'the cron expressions in the `--cron-schedule` description have five fields (Notes)',
        f'Corrected from the official docs: the `--cron-schedule` description of `gcloud {_g} schedules create` / `update` in `gcloud help` gives '
        'the examples as `CRON_TZ=America/New_York 1 * * *` and `TZ=America/New_York 1 * * *` with four fields; the help text in the '
        'Google Cloud CLI 593.0.0 source (`googlecloudsdk/command_lib/notebook_executor/flags.py`) writes both as `1 * * * *` with five fields, '
        'and one `*` is lost when the help is rendered. A four-field expression is not a valid cron schedule, so this page writes the five-field '
        'form of the source (Adapted)'))
# notebooks / workbench instances rollback の例は `--` の無い `target-snapshot=...` を渡す（位置引数として扱われ、拒否される）
for _g in ('workbench',):
    _why = (f'Corrected from the official docs: the `rollback` example of `gcloud {_g} instances rollback` passes '
            '`target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf` without the leading `--`; the SYNOPSIS requires '
            '`--target-snapshot=TARGET_SNAPSHOT`, and gcloud 593.0.0 rejects the example ("unrecognized arguments: '
            'target-snapshot=projects/example-project/global/snapshots/aorlbjvpavvf (did you mean \'--target-snapshot\'?)"). This page writes '
            '`--target-snapshot=...` in the example (Adapted)')
    for _pg in (f'{_g}-instances-1.md', f'{_g}-instances-2.md'):
        HELP_TEXT_FIXES.setdefault(_pg, []).append((
            '          target-snapshot=projects/example-project/', '          --target-snapshot=projects/example-project/',
            'the `rollback` example passes `--target-snapshot=` instead of `target-snapshot=` without the leading `--` (Notes)', _why))
# colab runtime-templates get-iam-policy の例は SYNOPSIS に無い `--location`・`--member`・`--role` を渡す（region は `--region`）。
# 一般の規則（_adapt_examples）より先に直す（後で直すと、一般の規則が SYNOPSIS の求める `--region` を「足した」と Adapted 行に書き、原文の
# `--location` の誤りが説明されない）。原文の例は EX_PRE_NOTE で Notes に引用する
_COLAB_GIP_RX = (r'(\$ gcloud colab runtime-templates get-iam-policy \\\n\s+my-runtime-template) --location=us-central1 \\\n\s+'
                 r'--member=user:someone@example\.com \\\n\s+--role=roles/aiplatform\.notebookRuntimeUser(?=\n|$)')
EX_PRE_FIXES['colab-runtime-templates.md'] = [(_COLAB_GIP_RX, r'\1 --region=us-central1')]
EX_PRE_PART['colab-runtime-templates.md'] = ('the `get-iam-policy` example passes the region with `--region=us-central1` instead of `--location=us-central1` '
                                             'and leaves out `--member` and `--role`, which are not flags of this command (Notes)')
EX_PRE_NOTE['colab-runtime-templates.md'] = (
    'Corrected from the official docs: the `get-iam-policy` example of `gcloud colab runtime-templates get-iam-policy` in `gcloud help` is '
    '"gcloud colab runtime-templates get-iam-policy my-runtime-template --location=us-central1 --member=user:someone@example.com '
    '--role=roles/aiplatform.notebookRuntimeUser". The SYNOPSIS is `(RUNTIME_TEMPLATE : --region=REGION) [--filter=EXPRESSION] [--limit=LIMIT] '
    '[--page-size=PAGE_SIZE] [--sort-by=[FIELD,...]]`, and gcloud 593.0.0 rejects `--location`, `--member` and `--role` ("unrecognized arguments"). '
    'This page passes the region of the example (`us-central1`) with `--region` and leaves out `--member` and `--role`; reading a policy takes no '
    'principal or role (Adapted)')


# ---- ai-apis（gcp-ai-apis / gcp-dialogflow / gcp-sdp-fraud-defense の gcloud）----
# 2026-11-28 のパース検査（同梱 gcloud 593.0.0 で引数解析まで実行）で失敗した help 例の訂正。ファイル名はこの 3 スキルにだけ存在する。
# beta ml video transcribe-speech の例は SYNOPSIS が必須とする `--language-code` を渡さない（old は原文の例の末尾までにする。_adapt_examples() が足す ` \` と --project を含めると、原文の EXAMPLES に当たらず Notes が「flag descriptions」の表記になる）
_AA_TS_WHY = ('Corrected from the official docs: the example of `gcloud beta ml video transcribe-speech` in `gcloud help` passes only the video '
              '(`gs://my_bucket/input_file.mp4`), but the SYNOPSIS requires `--language-code=LANGUAGE_CODE` (REQUIRED FLAGS), and gcloud 593.0.0 rejects '
              'the example ("argument --language-code: Must be specified."). This page adds `--language-code=en-US`, the example value given in the '
              '`--language-code` description ("Example: \"en-US\"") (Adapted; use the language of the audio)')
HELP_TEXT_FIXES.setdefault('ml-video.md', []).append((
    'transcribe-speech \\\n            gs://my_bucket/input_file.mp4',
    'transcribe-speech \\\n            gs://my_bucket/input_file.mp4 --language-code=en-US',
    'the `transcribe-speech` example passes the required `--language-code` (Notes)', _AA_TS_WHY))
# alpha dialogflow entity-types update の例は SYNOPSIS が必須とする位置引数 ENTITY_TYPE を渡さない
_AA_DF_WHY = ('Corrected from the official docs: the example of `gcloud alpha dialogflow entity-types update` in `gcloud help` is '
              '`gcloud alpha dialogflow entity-types update --display-name="color"`, but the SYNOPSIS requires the positional `ENTITY_TYPE` ("This must be '
              'specified."), and gcloud 593.0.0 rejects the example ("argument ENTITY_TYPE: Must be specified."). This page adds the `ENTITY_TYPE` '
              'placeholder (Adapted; replace it with the ID of the entity type)')
HELP_TEXT_FIXES.setdefault('dialogflow-entity-types.md', []).append((
    'entity-types update --display-name="color"', 'entity-types update ENTITY_TYPE --display-name="color"',
    'the `update` example passes the required `ENTITY_TYPE` (Notes)', _AA_DF_WHY))
# alpha dlp datasources datastore inspect の例は位置引数をバッククォートで囲む（シェルはコマンド置換として実行し、kind が渡らない）
_AA_DLP_WHY = ('Corrected from the official docs: the example of `gcloud alpha dlp datasources datastore inspect` in `gcloud help` writes the positional '
               '`DATASTORE_KIND` as `` `myds:mykind` `` with backticks; a shell runs the backticked text as a command substitution (`/bin/bash` reports '
               '"myds:mykind: command not found" and passes no argument), so the kind does not reach gcloud. This page writes `myds:mykind` without the '
               'backticks (Adapted)')
HELP_TEXT_FIXES.setdefault('dlp-datasources.md', []).append((
    'datastore inspect `myds:mykind` \\', 'datastore inspect myds:mykind \\',
    'the `datastore inspect` example passes `myds:mykind` without the backticks, which a shell would run as a command (Notes)', _AA_DLP_WHY))
# bigquery analyze / bigquery inspect / gcs inspect の例も位置引数をバッククォートで囲む（#1382 r1 の Codex P0）。シングルクォートにする
# （gcs のパスの `*` をシェルに展開させない）。old は原文の EXAMPLES の文字列に限り、bigquery の 2 例は同じ行を持つためコマンド名から行をまたいで当てる。
# datastore の訂正（上）はそのまま残し、Notes の Corrected 行は 3 例で 1 行にする（hnotes の重複除去）
_AA_DLP3_WHY = ('Corrected from the official docs: the examples of `gcloud alpha dlp datasources bigquery analyze`, `gcloud alpha dlp datasources bigquery inspect` '
                'and `gcloud alpha dlp datasources gcs inspect` in `gcloud help` write the positional argument (`INPUT_TABLE`, `PATH`) with backticks: '
                '`` `myproject.myds.mytable` `` and `` `gs://testproject/dlp/*` ``. A shell runs the backticked text as a command substitution '
                '(`/bin/bash` reports "myproject.myds.mytable: command not found" and "gs://testproject/dlp/*: No such file or directory" and the '
                'substitution yields no argument), so the table or path does not reach gcloud. This page writes them in single quotes, '
                "`'myproject.myds.mytable'` and `'gs://testproject/dlp/*'`, which also keep the shell from expanding the `*` (Adapted)")
HELP_TEXT_FIXES['dlp-datasources.md'].extend([
    ('bigquery analyze \\\n            `myproject.myds.mytable` --job-id', "bigquery analyze \\\n            'myproject.myds.mytable' --job-id",
     'the `bigquery analyze` example passes `myproject.myds.mytable` in single quotes instead of backticks, which a shell would run as a command (Notes)',
     _AA_DLP3_WHY),
    ('bigquery inspect \\\n            `myproject.myds.mytable` --job-id', "bigquery inspect \\\n            'myproject.myds.mytable' --job-id",
     'the `bigquery inspect` example passes `myproject.myds.mytable` in single quotes instead of backticks, which a shell would run as a command (Notes)',
     _AA_DLP3_WHY),
    ('gcs inspect \\\n            `gs://testproject/dlp/*` --job-id', "gcs inspect \\\n            'gs://testproject/dlp/*' --job-id",
     'the `gcs inspect` example passes `gs://testproject/dlp/*` in single quotes instead of backticks, which a shell would run as a command (Notes)',
     _AA_DLP3_WHY),
])



# ---- apimig（gcp-api-management / gcp-hybrid-migration / gcp-vmware-engine、2026-11-30）: gcloud 593.0.0 のパーサーが拒否する help の例 ----
# パース検査（同梱 gcloud 593.0.0）で、help の原文の例が拒否されることを確かめたものだけを直す。サーバー側の挙動は確かめていない
_APIMIG_SURF = 'the command definition in gcloud 593.0.0 (`lib/surface/apihub/{path}/_partials/_create_ga.yaml`) maps that positional argument to `{idf}`'
def _apimig_pos(cmd, flag, val, pos, path, idf):
    return (f'Corrected from the official docs: the example of `gcloud apihub {cmd}` in `gcloud help` passes the new ID as `--{flag}={val}`, but the SYNOPSIS '
            f'takes it as the positional `{pos}` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --{flag}={val}"); '
            + _APIMIG_SURF.format(path=path, idf=idf) + f'. This page passes `{val}` as the positional argument (Adapted; the parse was checked with gcloud '
            '593.0.0, the service behavior was not)')
HELP_TEXT_FIXES.setdefault('apihub-apis-versions-create.md', []).append((
    'versions create --version=my-version \\', 'versions create my-version \\',
    'the `create` example passes the version ID as the positional argument (Notes)',
    _apimig_pos('apis versions create', 'version', 'my-version', 'VERSION', 'apis/versions', 'versionId')))
HELP_TEXT_FIXES.setdefault('apihub-attributes.md', []).append((
    'attributes create --attribute=my-attribute \\', 'attributes create my-attribute \\',
    'the `create` example passes the attribute ID as the positional argument (Notes)',
    _apimig_pos('attributes create', 'attribute', 'my-attribute', 'ATTRIBUTE', 'attributes', 'attributeId')))
HELP_TEXT_FIXES.setdefault('apihub-external-apis.md', []).append((
    '\n            --external-api=my-external-api \\\n', '\n            my-external-api \\\n',
    'the `create` example passes the external API ID as the positional argument (Notes)',
    _apimig_pos('external-apis create', 'external-api', 'my-external-api', 'EXTERNAL_API', 'external_apis', 'externalApiId')))
_APIMIG_AHI = ('Corrected from the official docs: the `delete` and `describe` examples of `gcloud apihub api-hub-instances` in `gcloud help` pass only `--project` and '
               '`--location`, but the SYNOPSIS requires the positional `API_HUB_INSTANCE`, and gcloud 593.0.0 rejects them ("argument --location: '
               'API_HUB_INSTANCE must be specified."). This page adds the `API_HUB_INSTANCE_ID` placeholder (Adapted; replace it with the ID of the API hub '
               'instance)')
HELP_TEXT_FIXES.setdefault('apihub-api-hub-instances.md', []).extend([
    ('api-hub-instances delete --project=', 'api-hub-instances delete API_HUB_INSTANCE_ID --project=',
     'the `delete` and `describe` examples pass the required `API_HUB_INSTANCE` (Notes)', _APIMIG_AHI),
    ('api-hub-instances describe --project=', 'api-hub-instances describe API_HUB_INSTANCE_ID --project=', ''),
])
_APIMIG_DAO = ('Corrected from the official docs: the `describe` and `list` examples of `gcloud apihub discovered-api-observations discovered-api-operations` '
               'in `gcloud help` write `discovered-api-observations \\        discovered-api-operations`, a backslash followed by spaces in the middle of '
               'a line; a shell turns the backslash and the next space into an argument that is a single space, and gcloud 593.0.0 rejects the example '
               '("Invalid choice: \' \'."). This page writes the two command words separated by one space (Adapted)')
HELP_TEXT_FIXES.setdefault('apihub-discovered-api-observations.md', []).append((
    'discovered-api-observations \\        discovered-api-operations', 'discovered-api-observations discovered-api-operations',
    'the `discovered-api-operations` examples write the command words without the backslash in the middle of the line (Notes)', _APIMIG_DAO))
_APIMIG_IAM = ('Corrected from the official docs: the `add-iam-policy-binding` example of `gcloud api-gateway {g} add-iam-policy-binding` in `gcloud help` '
               "does not close the quote of `--role='ROLE_ID`, so a shell waits for more input (gcloud 593.0.0 parse: \"No closing quotation\"). "
               'This page closes the quote (Adapted)')
for _g in ('apis', 'gateways'):
    HELP_TEXT_FIXES.setdefault(f'api-gateway-{_g}.md', []).extend([
        ("--role='ROLE_ID\n", "--role='ROLE_ID'\n", 'the `add-iam-policy-binding` example closes the quote of `--role` (Notes)', _APIMIG_IAM.format(g=_g)),
    ])
_APIMIG_EPQ = ('Corrected from the official docs: in the alpha `gcloud alpha endpoints quota` help, the fourth `create` example writes `metric=...` '
               'without `--`, the `update` examples pass `--override-id=hello123` although the `update` SYNOPSIS has no `--override-id` flag, and the '
               '`delete` examples omit `--override-id`, which the `delete` SYNOPSIS requires; gcloud 593.0.0 rejects them ("unrecognized arguments: '
               'metric=...", "unrecognized arguments: --override-id=hello123", "argument --override-id: Must be specified."). This page writes '
               '`--metric=`, drops `--override-id` from `update` and adds `--override-id=OVERRIDE_ID` to `delete` (Adapted; the help says "The override ID can '
               'be found from list command output.")')
HELP_TEXT_FIXES.setdefault('endpoints-quota.md', []).extend([
    ('\n            metric=example.googleapis.com/default_requests', '\n            --metric=example.googleapis.com/default_requests',
     'the `create`, `update` and `delete` examples follow their SYNOPSIS for `--metric` and `--override-id` (Notes)', _APIMIG_EPQ),
    ('--unit=1/min/{project} --override-id=hello123 \\', '--unit=1/min/{project} \\', ''),
    ('--unit=1/min/{project} --override-id=hello123 --value=360', '--unit=1/min/{project} --value=360', ''),
    ('--unit=1/min/{project} \\\n            --project=PROJECT_ID', '--unit=1/min/{project} --override-id=OVERRIDE_ID \\\n            --project=PROJECT_ID', ''),
    ('--unit=1/min/{project} --force \\\n            --project=PROJECT_ID', '--unit=1/min/{project} --override-id=OVERRIDE_ID --force \\\n            --project=PROJECT_ID', ''),
])
# #1466 r1（Codex P2）: alpha `endpoints quota list` の 2 例は、説明の consumer と `--consumer` の値が違う（hello-world / helloworld、organizations / folders）。
# 説明の consumer に例を合わせる（説明が「何を一覧するか」を述べ、値の綴りだけが食い違うため）
HELP_TEXT_FIXES.setdefault('endpoints-quota.md', []).extend([
    ('--consumer=projects/helloworld', '--consumer=projects/hello-world',
     'the second and fourth `list` examples pass the consumers that their descriptions name (Notes)',
     'Corrected from the official docs: two `list` examples of `gcloud alpha endpoints quota list` in `gcloud help` pass a consumer other than the one '
     'their description names: "To list the quota metrics for service \'example.googleapis.com\' and consumer \'projects/hello-world\', run:" passes '
     '`--consumer=projects/helloworld`, and "To list the quota metrics for service \'example.googleapis.com\' and consumer \'organizations/54321\', run:" '
     'passes `--consumer=folders/54321` (a folder, not an organization). This page passes the consumers that the descriptions name, '
     '`--consumer=projects/hello-world` and `--consumer=organizations/54321` (Adapted; the parse was checked with gcloud 593.0.0)'),
    ('--consumer=folders/54321', '--consumer=organizations/54321', ''),
])
# #1466 r2（Codex P2 の横断）: 例の名前をプレースホルダーにしたのに、説明の「in my-project」が残る例と、help 自身の例が説明と別の名前を渡す例。
# 説明を書き換え後の例に合わせる（説明が対象を述べ、例の値だけが食い違うため。endpoints-quota の #1466 r1 と同型）
_APIMIG_DMD = ('Corrected from the official docs: the `delete` example of `gcloud alpha migration vms disk-migrations delete` in `gcloud help` passes '
               '`my-image-import` (the name used for image imports on the `image-imports` pages) although its description says "To delete my-disk-migration '
               'resource in us-central1 in the AWS source my-aws-source in the default project". This page names the disk migration with the '
               '`DISK_MIGRATION_ID` placeholder in both the example and its description (Adapted)')
HELP_TEXT_FIXES.setdefault('migration-vms-disk-migrations.md', []).extend([
    ('disk migration resource in my-project in us-central1,', 'disk migration resource in PROJECT_ID in us-central1,', ''),
    ('To delete my-disk-migration resource in us-central1', 'To delete DISK_MIGRATION_ID resource in us-central1',
     'the description of the `delete` example names the disk migration that the example deletes (Notes)', _APIMIG_DMD),
])
HELP_TEXT_FIXES.setdefault('migration-vms-image-imports.md', []).append(
    ('create my-image-import resource in my-project in us-central1.', 'create my-image-import resource in PROJECT_ID in us-central1.', ''))
_APIMIG_MII = ('Corrected from the official docs: the `create` example of `gcloud migration vms machine-image-imports create` in `gcloud help` creates '
               '`my-machine-image-import` although its description says "create my-image-import resource in my-project in us-central1". This page names the '
               'machine image import with the `IMAGE_IMPORT_NAME_ID` placeholder and the project with `PROJECT_ID` in both the example and its description '
               '(Adapted)')
HELP_TEXT_FIXES.setdefault('migration-vms-machine-image-imports.md', []).append(
    ('create my-image-import resource in my-project in us-central1.', 'create IMAGE_IMPORT_NAME_ID resource in PROJECT_ID in us-central1.',
     'the description of the `create` example names the machine image import that the example creates (Notes)', _APIMIG_MII))
# #1466 r3（Bugbot）と横断点検: help の位置引数の説明が別のリソースの名詞を書いている（他のコマンドからの写し）。説明はコマンドのリソースの名詞に直し、原文の語を Notes に残す
_APIMIG_EPS_RM = ('Corrected from the official docs: the positional argument description of `gcloud endpoints services remove-iam-policy-binding` in `gcloud help` '
                  '(593.0.0; the beta and alpha help are the same) reads "Service resource - The device registry for which to remove IAM policy binding from.", '
                  'naming a device registry although the resource is an Endpoints service (the SYNOPSIS argument is `SERVICE`, "ID of the service or fully '
                  'qualified identifier for the service", and the `add-iam-policy-binding` help reads "The service for which to add IAM policy binding to."). '
                  'This page writes "The service" (Adapted)')
HELP_TEXT_FIXES.setdefault('endpoints-services.md', []).append((
    'Service resource - The device registry for which to remove IAM policy\n     binding from.',
    'Service resource - The service for which to remove IAM policy\n     binding from.',
    'the positional argument description of `remove-iam-policy-binding` names the service (Notes)', _APIMIG_EPS_RM))
_APIMIG_RPA_DS = ('Corrected from the official docs: the positional argument description of `gcloud apihub runtime-project-attachments describe` in '
                  '`gcloud help` (593.0.0; the alpha help is the same) reads "RuntimeProjectAttachment resource - The name of the API resource to retrieve.", '
                  'naming an API resource although the format that follows is `projects/{project}/locations/{location}/runtimeProjectAttachments/'
                  '{runtime_project_attachment}` (the `delete` help reads "The name of the Runtime Project Attachment to delete."). This page writes "The name '
                  'of the Runtime Project Attachment to retrieve." (Adapted)')
HELP_TEXT_FIXES.setdefault('apihub-runtime-project-attachments.md', []).append((
    'RuntimeProjectAttachment resource - The name of the API resource to\n     retrieve.',
    'RuntimeProjectAttachment resource - The name of the Runtime Project\n     Attachment to retrieve.',
    'the positional argument description of `describe` names the Runtime Project Attachment (Notes)', _APIMIG_RPA_DS))
_APIMIG_EAR = ('Corrected from the official docs: the `--format` example of `gcloud vmware network-policies external-access-rules list` in `gcloud help` '
               '("To list custom set of fields of external access firewall rules in a project") passes no network policy, but the SYNOPSIS requires '
               '`(--network-policy=NETWORK_POLICY : --location=LOCATION)` and gcloud 593.0.0 rejects the example ("argument (--network-policy : --location): '
               'Must be specified."). This page adds `--network-policy=my-network-policy --location=us-west2`, the values of the first `list` example (Adapted)')
# 収録済み main の gcp-networking: dns response-policies rules update の最初の例は `# pylint: disable=line-too-long` を行末に持つ。後ろに `--project=PROJECT_ID` を
# 足すと、シェルではコメントに巻き込まれて --project が効かないため、help 本文と runnable form の両方からコメントを外す（#2551 のレビューで直した型）
HELP_TEXT_FIXES.setdefault('dns-response-policies.md', []).append((
    '--dns-name="www.newzone.com." # pylint: disable=line-too-long \\\n', '--dns-name="www.newzone.com." \\\n',
    'the `# pylint: disable=line-too-long` comment, which would make the next line (`--project=PROJECT_ID`) part of the comment, is removed',
    'Corrected from the official docs (the first `rules update` example): the example in `gcloud help` has a `# pylint: disable=line-too-long` comment line between the '
    'continued lines, which is not part of the command and, in a shell, would turn the following `--project=PROJECT_ID` line into part of the comment; the help '
    'text above omits the comment (Adapted)'))
HELP_TEXT_FIXES.setdefault('vmware-network-policies.md', []).append((
    'external-access-rules list \\\n            --format="table(',
    'external-access-rules list \\\n            --network-policy=my-network-policy --location=us-west2 \\\n            --format="table(',
    'the `--format` example of `external-access-rules list` passes the required network policy and location (Notes)', _APIMIG_EAR))
# external-access-rules create の 2 例は実在しうる公開 IP（34.148.30.114/32）から TCP 22 を ALLOW する。他の値だけ置き換えて実行すると管理下でない IP に SSH を許可するため、
# 送信元をプレースホルダーにする（#1445 の Codex P0。storage-buckets-create の 0.0.0.0/0 の扱いと同じ型）
HELP_TEXT_FIXES.setdefault('vmware-network-policies.md', []).append((
    '--source-ranges=34.148.30.114/32', '--source-ranges=SOURCE_CIDR',
    'the `external-access-rules create` examples use the placeholder `SOURCE_CIDR` for `--source-ranges`; replace it with the CIDR of the clients you manage (Notes)',
    'Adapted from the official docs: the two `create` examples of `gcloud vmware network-policies external-access-rules` in `gcloud help` pass '
    '`--source-ranges=34.148.30.114/32`, a fixed public IP address, with `--destination-ports=22` and `ALLOW` (the second example omits `--action`, which defaults '
    'to `ALLOW`). Running an example after replacing only the other values would allow SSH from an address you may not control, so this page uses the '
    'placeholder `SOURCE_CIDR`; replace it with the CIDR of the clients you manage'))
# brief の既知の誤り: dns-forwarding update の EXAMPLES は name-servers の `;` を引用符で囲まない（SYNOPSIS は `name-servers="NAME_SERVER1;NAME_SERVER2..."`）
_APIMIG_DNS = ('Corrected from the official docs: the `update` examples of `gcloud vmware private-clouds dns-forwarding update` in `gcloud help` write '
               '`name-servers=192.168.20.15;192.168.20.16` without quotes, while the SYNOPSIS writes `name-servers="NAME_SERVER1;NAME_SERVER2[;NAME_SERVER3]"`. '
               'A shell ends the command at the unquoted `;` and runs the rest (`192.168.20.16 ...`) as another command, so only the first name server would '
               'reach gcloud. This page quotes the name server lists as the SYNOPSIS does (Adapted)')
HELP_TEXT_FIXES.setdefault('vmware-private-clouds-dns-forwarding.md', []).extend([
    ('name-servers=192.168.20.15;192.168.20.16', 'name-servers="192.168.20.15;192.168.20.16"',
     'the `update` examples quote the `name-servers` lists, as the SYNOPSIS does (Notes)', _APIMIG_DNS),
    ('name-servers=192.168.30.15;192.168.30.16', 'name-servers="192.168.30.15;192.168.30.16"', ''),
])
# #1447 r1 の Codex 指摘と同じ型を help 原文（同梱 gcloud 593.0.0）全体で機械的に検出したもの（scratchpad の apimig/r1447/scan*.py）:
# 説明とゾーン / リージョンの食い違い 3 件、`~` 付きの sort と「oldest to newest」3 件、存在しないプロパティ `compute/regions` 3 件
_APIMIG_SUBNET = ('Corrected from the official docs: the `update` example of `gcloud vmware private-clouds subnets update` in `gcloud help` updates a subnet of '
                  'a private cloud "in project my-project and zone us-west1-a" but passes `--location=us-west1`, a region. The location of a subnet is the zone '
                  'of its private cloud (the help takes it from the `compute/zone` property, and the `describe` example passes `--location=us-west1-a`), so this '
                  'page passes `--location=us-west1-a` (Adapted)')
HELP_TEXT_FIXES.setdefault('vmware-private-clouds-subnets.md', []).append((
    '--location=us-west1 ', '--location=us-west1-a ',
    'the `update` example passes `--location=us-west1-a`, the zone that its description names (Notes)', _APIMIG_SUBNET))
_APIMIG_NODETYPE = ('Corrected from the official docs: the `describe` example of `gcloud vmware node-types describe` in `gcloud help` says "To describe node '
                    'type standard-72 in location us-west1-a" but passes `--location=us-central1`. This page passes `--location=us-west1-a`, the location that '
                    'the description names; the help takes the location from the `compute/zone` property (Adapted)')
HELP_TEXT_FIXES.setdefault('vmware-node-types.md', []).append((
    '--location=us-central1 --project=my-project', '--location=us-west1-a --project=my-project',
    'the `describe` example passes `--location=us-west1-a`, the location that its description names (Notes)', _APIMIG_NODETYPE))
_APIMIG_MDZB = ('Corrected from the official docs: the description of the `update` example of `gcloud vmware private-clouds management-dns-zone-bindings '
                'update` in `gcloud help` names "zone us-west2-a", but the example passes `--location=us-east2-b`, the location that the other examples of the '
                'group (`create`, `describe`, `delete`, `list` and `repair`) also pass. This page changes the description to `us-east2-b` and leaves the example '
                'as it is (Adapted)')
HELP_TEXT_FIXES.setdefault('vmware-private-clouds-management-dns-zone-bindings.md', []).append((
    'zone us-west2-a', 'zone us-east2-b',
    'the description of the `update` example names `us-east2-b`, the location that the example passes (Notes)', _APIMIG_MDZB))
_APIMIG_SORT = ('Corrected from the official docs: the descriptions of the `list` examples that pass `--sort-by=~create_time` say "sorted from oldest to '
                'newest", but the `--sort-by` description in the same help says that the default order is ascending and that a field prefixed with `~` is '
                'sorted in descending order, so these examples list the newest first. This page changes "oldest to newest" to "newest to oldest" in those '
                'descriptions and leaves the examples as they are (Adapted)')
_APIMIG_PROP = ('Corrected from the official docs: in EXAMPLES of `update`, `gcloud help` says that the location is taken from the property '
                '`compute/regions`, which gcloud does not have; the POSITIONAL ARGUMENTS of the same command name `compute/region`. This page writes '
                '`compute/region` (Adapted)')
for _pg in ('vmware-private-connections.md', 'vmware-network-policies.md'):
    HELP_TEXT_FIXES.setdefault(_pg, []).extend([
        ('oldest to newest', 'newest to oldest',
         'the description of the `list` example says "newest to oldest", the order that `--sort-by=~create_time` gives (Notes)', _APIMIG_SORT),
        ('compute/regions', 'compute/region',
         'the description of the `update` example names the `compute/region` property (Notes)', _APIMIG_PROP),
    ])
# #1447 r2: フラグの説明が触れる列挙値が、同じコマンドの choice に無い（help 全体を機械的に照合して当たったのはこの 1 件。scratchpad の apimig/r1447b/scan_enum.py）
_APIMIG_NETAPP = ('Corrected from the official docs: the `--service-network` description of `gcloud vmware private-connections create` in `gcloud help` says "For '
                  'type=NETAPP_CLOUD_VOLUME", but `--type` has no such choice; its choices are `DELL_POWERSCALE`, `NETAPP_CLOUD_VOLUMES`, `PRIVATE_SERVICE_ACCESS` '
                  'and `THIRD_PARTY_SERVICE`, and gcloud 593.0.0 rejects `--type=NETAPP_CLOUD_VOLUME` ("argument --type: Invalid choice: \'NETAPP_CLOUD_VOLUME\'.") '
                  'and accepts `--type=NETAPP_CLOUD_VOLUMES`. This page writes `type=NETAPP_CLOUD_VOLUMES` (Adapted)')
HELP_TEXT_FIXES.setdefault('vmware-private-connections.md', []).append((
    'type=NETAPP_CLOUD_VOLUME,', 'type=NETAPP_CLOUD_VOLUMES,',
    'the `--service-network` description names the `--type` choice `NETAPP_CLOUD_VOLUMES` (Notes)', _APIMIG_NETAPP))
_APIMIG_MII = ('Corrected from the official docs: the `create` example of `gcloud migration vms machine-image-imports create` in `gcloud help` passes '
               '`--image-name=my-ubuntu-machine-image`, but the SYNOPSIS has `--machine-image-name=MACHINE_IMAGE_NAME` and no `--image-name`, and gcloud '
               '593.0.0 rejects the example ("unrecognized arguments: --image-name"). This page writes `--machine-image-name` (Adapted)')
HELP_TEXT_FIXES.setdefault('migration-vms-machine-image-imports.md', []).append((
    '--image-name=my-ubuntu-machine-image', '--machine-image-name=my-ubuntu-machine-image',
    'the `create` example passes the machine image name with `--machine-image-name` (Notes)', _APIMIG_MII))
# 直す値が help から決まらない例は、例を verbatim のまま残して Notes に書く
_APIMIG_W = ('Incorrect example in the help (kept verbatim): the `{cmd}` example in `gcloud help` passes {bad}, and gcloud 593.0.0 rejects it ({err}); '
             '{need}. The values to pass depend on your setup and are not given in the help, so this page does not rewrite the example: follow the SYNOPSIS '
             'and the flag descriptions above')
def _apimig_warn(page, txt):
    WARN[page] = (WARN[page] + '. In addition, ' + txt) if page in WARN else txt
# DESCRIPTION が「positional は未対応、--<id> フラグを使え」と書くのに、そのフラグが無くパーサーが EXAMPLES を拒否するもの。positional に直す形はパースは通るが
# DESCRIPTION と食い違い、サービス側の挙動を確かめていないため直さない（手書きページ hand/gcp-api-management/references/apihub-plugins-mcp-insights/api-insights.md と同じ扱い）
_APIMIG_NS = ('Incorrect example in the help (kept verbatim): the DESCRIPTION of `gcloud apihub {cmd}` says "{desc}", but gcloud 593.0.0 has no `--{flag}` flag, '
              'its SYNOPSIS takes the ID only as the positional `{pos}`, and the parser rejects the EXAMPLES block ("unrecognized arguments: --{flag}={val}"){extra}. '
              'Passing the ID as the positional argument parses in gcloud 593.0.0 (the command definition `lib/surface/apihub/{path}/_partials/_create_ga.yaml` maps '
              'it to `{idf}`), but it contradicts the DESCRIPTION and the service behavior was not checked, so this page does not rewrite the example')
# device-run（gcp-devops、alpha / beta のみ）: --apps の非推奨は help の文が dep_note() の型（"Flag --x is deprecated" 等、GA のみ）に合わないため WARN で出す（Application Design Center の _DC_DEP と同じ型）
_apimig_warn('device-run-sessions.md', 'Deprecated flag: the help text of `gcloud alpha device-run sessions submit instrumentation` and `gcloud beta device-run sessions '
             'submit instrumentation` marks `--apps` as deprecated ("The --apps flag is deprecated and will be removed in an upcoming release. Use --target-app, '
             '--pre-target-apps and --post-target-apps instead."); the examples on this page do not use `--apps`')
# #1453 r1（Codex P1、api-hub-instances create）: パーサーが拒否する create の例は、help・Discovery・コマンド定義から決まる値だけで補い、決まらない
# 値（列挙値の属性の値・どの値か help が書かないフラグ）が要る例は外す（update の例・labels の例の規則と同じ）。以前は _APIMIG_W / _APIMIG_NS で
# verbatim のまま残して Notes に書いていた。DESCRIPTION が「positional は未対応」と書くもの（_APIMIG_NS）も、コマンド定義（`is_positional: true`、
# `request_id_field`）に従い、_apimig_pos と同じく ID を位置引数で渡す（DESCRIPTION との食い違いは Notes に書く）
_APIMIG_NSD = (' The DESCRIPTION of the command says "{desc}", but gcloud 593.0.0 has no `--{flag}` flag; the command definition '
               '(`lib/surface/apihub/{path}/_partials/_create_ga.yaml`: `is_positional: true`, `request_id_field: {idf}`) takes the ID only as the positional '
               'argument')
def _apimig_nspos(cmd, flag, val, pos, path, idf, desc, more=''):
    return (f'Corrected from the official docs: the example of `gcloud apihub {cmd}` in `gcloud help` passes the new ID as `--{flag}={val}`, but the SYNOPSIS '
            f'takes it as the positional `{pos}` and gcloud 593.0.0 rejects the example ("unrecognized arguments: --{flag}={val}")'
            + more + '.' + _APIMIG_NSD.format(desc=desc, flag=flag, path=path, idf=idf) + f'. This page passes `{val}` as the positional argument'
            ' (Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not)')
HELP_TEXT_FIXES.setdefault('apihub-runtime-project-attachments.md', []).append((
    '\n            --runtime-project-attachment=my-attachment \\\n            --runtime-project=my-runtime-project ',
    '\n            my-attachment \\\n            --runtime-project=projects/my-runtime-project ',
    'the `create` example passes the attachment ID as the positional argument and the runtime project in the format `projects/...` (Notes)',
    _apimig_nspos('runtime-project-attachments create', 'runtime-project-attachment', 'my-attachment', 'RUNTIME_PROJECT_ATTACHMENT',
                  'runtime_project_attachments', 'runtimeProjectAttachmentId',
                  'The positional argument for Runtime Project Attachment ID is currently not supported. Please use the --runtime-project-attachment flag to specify the Runtime Project Attachment ID.',
                  more='; it also passes `--runtime-project=my-runtime-project`, while the `--runtime-project` description gives the format "projects/abc" or '
                  '"projects/123", so this page writes `--runtime-project=projects/my-runtime-project`')))
HELP_TEXT_FIXES.setdefault('apihub-host-project-registrations.md', []).append((
    '\n            --host-project-registration=my-registration \\\n            --gcp-project=my-gcp-project ',
    '\n            my-registration \\\n            --gcp-project=projects/my-gcp-project ',
    'the `create` example passes the registration ID as the positional argument and the project in the format `projects/...` (Notes)',
    _apimig_nspos('host-project-registrations create', 'host-project-registration', 'my-registration', 'HOST_PROJECT_REGISTRATION',
                  'host_project_registrations', 'hostProjectRegistrationId',
                  'The positional argument for Host Project Registration ID is currently not supported. Please use the --host-project-registration flag to specify the Host Project Registration ID.',
                  more='; it also passes `--gcp-project=my-gcp-project`, while the `--gcp-project` description gives the format "projects/abc" or '
                  '"projects/123", so this page writes `--gcp-project=projects/my-gcp-project`')))
HELP_TEXT_FIXES.setdefault('apihub-dependencies.md', []).extend([
    ('dependencies create --dependency=my-dependency \\', 'dependencies create my-dependency \\',
     'the `create` example passes the dependency ID as the positional argument and the operation names with `--consumer-operation-resource-name` / '
     '`--supplier-operation-resource-name` (Notes)',
     _apimig_nspos('dependencies create', 'dependency', 'my-dependency', 'DEPENDENCY', 'dependencies', 'dependencyId',
                   'The positional argument for Dependency ID is currently not supported. Please use the --dependency flag to specify the Dependency ID.',
                   more='; it also passes `--consumer=...` and `--supplier=...`, which gcloud 593.0.0 does not have: the SYNOPSIS requires one of '
                   '`--consumer-external-api-resource-name` / `--consumer-operation-resource-name` and one of `--supplier-external-api-resource-name` / '
                   '`--supplier-operation-resource-name`. Both values in the example are operation names (`.../versions/v1/operations/...`), so this page '
                   'passes them with `--consumer-operation-resource-name` and `--supplier-operation-resource-name`')),
    ('\n            --consumer=projects/', '\n            --consumer-operation-resource-name=projects/', ''),
    ('\n            --supplier=projects/', '\n            --supplier-operation-resource-name=projects/', ''),
])
HELP_TEXT_FIXES.setdefault('apihub-curations.md', []).append((
    'curations create --curation=my-curation \\\n            --display-name="My Curation" --project=PROJECT_ID \\',
    'curations create my-curation \\\n            --display-name="My Curation" \\\n'
    '            --application-integration-endpoint-details-trigger-id=TRIGGER_ID \\\n'
    '            --application-integration-endpoint-details-uri=https://integrations.googleapis.com/v1/projects/PROJECT_ID/locations/us-central1/integrations/INTEGRATION_NAME:execute \\\n'
    '            --project=PROJECT_ID \\',
    'the `create` example passes the curation ID as the positional argument and adds the required Application Integration endpoint (Notes)',
    _apimig_nspos('curations create', 'curation', 'my-curation', 'CURATION', 'curations', 'curationId',
                  'The positional argument for Curation ID is currently not supported. Please use the --curation flag to specify the Curation ID.',
                  more='; with the ID as the positional argument, gcloud 593.0.0 still requires the `--application-integration-endpoint-details-trigger-id` '
                  'and `--application-integration-endpoint-details-uri` group, which the example omits. This page adds them with the placeholders `TRIGGER_ID` '
                  '(the flag description: "The API trigger ID of the Application Integration workflow") and an endpoint URI in the first format that the '
                  '`--application-integration-endpoint-details-uri` description gives (`https://integrations.googleapis.com/v1/{name=projects/*/locations/*/'
                  'integrations/*}:execute`), with `INTEGRATION_NAME` for the integration')))
HELP_TEXT_FIXES.setdefault('apihub-plugins-instances-1.md', []).append((
    '\n            --plugin-instance=my-instance --plugin=PLUGIN_ID \\\n            --display-name="My Instance" --project=PROJECT_ID \\',
    '\n            my-instance --plugin=PLUGIN_ID \\\n            --display-name="My Instance" --actions=actionId=ACTION_ID \\\n'
    '            --project=PROJECT_ID \\',
    'the `create` example passes the plugin instance ID as the positional argument and adds the required `--actions` (Notes)',
    _apimig_nspos('plugins instances create', 'plugin-instance', 'my-instance', 'INSTANCE', 'plugins/instances', 'pluginInstanceId',
                  'The positional argument for Plugin Instance ID is currently not supported. Please use the --plugin-instance flag to specify the Plugin Instance ID.',
                  more='; with the ID as the positional argument, gcloud 593.0.0 still requires `--actions` ("argument --actions: Must be specified."), '
                  'which the example omits. This page adds `--actions=actionId=ACTION_ID`, where `ACTION_ID` is one of the action IDs in the '
                  '`actions_config` of the plugin (the `actionId` description of `--actions`)')))
_APIMIG_AHC = ('Corrected from the official docs: the `create` example of `gcloud apihub api-hub-instances` in `gcloud help` passes only `--project` and '
               '`--location`, but the SYNOPSIS requires the positional `API_HUB_INSTANCE` and at least one of `--config-cmek-key-name`, '
               '`--config-disable-search`, `--config-encryption-type` and `--config-vertex-location`, and gcloud 593.0.0 rejects the example ("argument '
               '--location: API_HUB_INSTANCE must be specified."). This page adds the `API_HUB_INSTANCE_ID` placeholder for the new instance ID and '
               '`--config-encryption-type=gmek`, the value that the `--config-encryption-type` description gives as the default ("If no encryption '
               'type is provided, GMEK will be used."; "gmek: Default encryption using Google managed encryption key."). For a customer-managed key, '
               'pass `--config-encryption-type=cmek` with `--config-cmek-key-name` instead (Adapted; the parse was checked with gcloud 593.0.0, the '
               'service behavior was not)')
HELP_TEXT_FIXES.setdefault('apihub-api-hub-instances.md', []).append((
    'api-hub-instances create --project=PROJECT_ID \\', 'api-hub-instances create API_HUB_INSTANCE_ID \\\n            --config-encryption-type=gmek --project=PROJECT_ID \\',
    'the `create` example passes the required `API_HUB_INSTANCE` and `--config-encryption-type=gmek` (Notes)', _APIMIG_AHC))
# 値が help・Discovery から決まらない create の例は外す（EX_PRE_FIXES で _adapt_examples より前に段落ごと外し、--project 等の書き換えの記録を残さない）
_APIMIG_RM = ('Removed from the official examples: the `create` example of `gcloud apihub {cmd}` in `gcloud help` ({ex}) passes {bad}, and gcloud 593.0.0 '
              'rejects it ("unrecognized arguments"); {need}. The value to pass is not given in the help or the Discovery document{why}, so this page '
              'removes the example instead of guessing it: follow the SYNOPSIS and the flag descriptions above')
def _apimig_rm(page, cmd, ex, bad, need, why=''):
    EX_PRE_FIXES.setdefault(page, []).append((r'(?ms)^    To create [^\n]*(?:\n    [^\n]+)*\n\n        \$ gcloud apihub ' + re.escape(cmd)
                                               + r' (?:[^\n]*\\\n)*[^\n]*\n\n?', '\n'))
    EX_PRE_PART[page] = f'the `{cmd.split()[-1]}` example is removed (Notes)'
    EX_PRE_NOTE[page] = _APIMIG_RM.format(cmd=cmd, ex=ex, bad=bad, need=need, why=why)
_apimig_rm('apihub-apis-versions-specs-1.md', 'apis versions specs create', '"To create a spec with the ID my-spec for version my-version and API my-api"',
           'the ID as `--spec=my-spec` (the SYNOPSIS takes it as the positional `SPEC`) and `--spec-type=openapi`',
           'gcloud 593.0.0 has no `--spec-type` flag; the SYNOPSIS requires one of `--spec-type-enum-values`, `--spec-type-json-values`, '
           '`--spec-type-string-values` and `--spec-type-uri-values`',
           ' (the Discovery description of `Spec.specType`: "The value should be one of the allowed values defined for '
           '`projects/{project}/locations/{location}/attributes/system-spec-type` attribute. ... The same can be retrieved via GetAttribute API.")')
_apimig_rm('apihub-deployments-1.md', 'deployments create', '"To create a deployment with the ID my-deployment"',
           'the ID as `--deployment=my-deployment` (the SYNOPSIS takes it as the positional `DEPLOYMENT`) and `--deployment-type=apigee`',
           'gcloud 593.0.0 has no `--deployment-type` flag; the SYNOPSIS requires one of the `--deployment-type-*-values` flags and also `--endpoints` and '
           '`--resource-uri`, which the example omits',
           ' (the Discovery description of `Deployment.deploymentType`: "All values should be from the list of allowed values defined for the attribute", '
           'the `projects/{project}/locations/{location}/attributes/system-deployment-type` attribute, which "can be retrieved via GetAttribute API")')
_apimig_rm('apihub-plugins-create.md', 'plugins create', '"To create a plugin with the ID my-plugin"',
           'the ID as `--plugin=my-plugin` (the SYNOPSIS takes it as the positional `PLUGIN`; the DESCRIPTION says "The positional argument for '
           'Plugin ID is currently not supported. Please use the --plugin flag to specify the Plugin ID.", but gcloud 593.0.0 has no `--plugin` flag and '
           'its parser takes the ID only as the positional `PLUGIN`) and `--type=apigee`',
           'gcloud 593.0.0 has no `--type` flag (it suggests `--gateway-type`), and `--gateway-type` takes one of `apigee-edge-private-cloud`, '
           '`apigee-edge-public-cloud` and `apigee-x-and-hybrid` (and other values), not `apigee`',
           ' (the help does not say which of these the `apigee` value means)')
# #1458 r1（Codex P1）: operations create の例は SYNOPSIS の必須だけを補っているが、操作対象の location 属性は位置引数の完全な名前か --location でしか
# 決まらず（property の既定なし。help の「To set the location attribute」）、HTTP の method / path は help が「required for CreateApiOperation API」と書く。
# 5 スキルの全例を静的に検査して（scratchpad の apimig/r1458/scan_attr.py）location 属性を解決できない例はこの 1 件のみ（api-gateway は「Defaults to global」）
HELP_TEXT_FIXES.setdefault('apihub-apis-versions-operations.md', []).append((
    'operations create OPERATION --api=API --version=VERSION --project=PROJECT_ID',
    'operations create OPERATION --api=API --version=VERSION --location=LOCATION --http-operation-method=get '
    '--http-operation-path=HTTP_OPERATION_PATH --project=PROJECT_ID',
    'the `create` example also passes `--location`, `--http-operation-method` and `--http-operation-path` (Notes)',
    'Corrected from the official docs: the example of `gcloud apihub apis versions operations create` (built from the SYNOPSIS, see the Corrected '
    'line above) names no location, but the help says how the location attribute of `OPERATION` is set ("provide the argument operation on the '
    'command line with a fully specified name;" or "provide the argument --location on the command line."; no property gives it a default) and '
    '"This must be specified."; it also omits `--http-operation-method` and `--http-operation-path`, whose descriptions say "Note: Even though this '
    'field is optional, it is required for `[CreateApiOperation][google.cloud.apihub.v1.ApiHub.CreateApiOperation]` API and we will fail the '
    'request if not provided." (the reference link markup is in a code span here) The example here adds `--location=LOCATION`, `--http-operation-method=get` (one of the values that the flag description '
    'lists; choose the method of the operation) and `--http-operation-path=HTTP_OPERATION_PATH` (the "Complete path relative to server endpoint"). '
    '(Adapted; the parse was checked with gcloud 593.0.0, the service behavior was not)'))
# #1460 r1 の横断点検: gcloud の help は Discovery の `operation.deprecated` の開きのバッククォートを落とし、閉じの 1 個だけが残る（奇数個）。
# 表のセルでは esc() がリテラルにするだけで原文のコードスパンに戻らないため、help 本文で開きのバッククォートを戻す（Notes の引用は U+0060 と言葉で書く）
HELP_TEXT_FIXES.setdefault('apihub-apis-versions-operations.md', []).append((
    'operation.deprecated`is marked as',
    '`operation.deprecated`is marked as',
    'the `--details-deprecated` and `--[no-]details-deprecated` descriptions restore the opening backtick of `operation.deprecated` (Notes)',
    'Corrected from the official docs: the `--details-deprecated` description of `gcloud apihub apis versions operations create` and the '
    '`--[no-]details-deprecated` description of `gcloud apihub apis versions operations update` read "For OpenAPI spec, this will be set if '
    'operation.deprecated" followed by a backtick (U+0060) and "is marked as true in the spec.", with no backtick before `operation.deprecated`; the '
    'API Hub Discovery document (`apihub.v1`, the `deprecated` field of `GoogleCloudApihubV1OperationDetails`) writes `operation.deprecated` and `true` '
    'as code spans, so this page restores the opening backtick before `operation.deprecated` (the help text drops the backticks around `true`, which '
    'this page leaves as is)'))
# #1457 r1（Codex P0 ×2）: --internal-access の「Prevent external access」と quota フラグの説明は、アクセス制御・制限が product だけで効くと読める。
# help は verbatim のまま Notes に書く（根拠は Apigee の what-api-product / enforce-monetization-limits の twin。REST 側は gen_machine.py の REST_ERRATA）
_APIGEE_WAP = 'https://docs.cloud.google.com/apigee/docs/api-platform/publish/what-api-product'
_APIGEE_EML = 'https://docs.cloud.google.com/apigee/docs/api-platform/monetization/enforce-monetization-limits'
# help の例が山括弧のプレースホルダー（`<HEALTH_SOURCE_NAME>` 等）をそのまま使うページ（#1332 で main に手で入れた書き換え。runnable form は無く、
# help の例そのものを括弧なしの大文字にする）。シェルは `<` `>` をリダイレクトと読むため、貼り付けると失敗する。
# 2026-12 の全再生成の計測で、この 3 ページ（Compute Engine の health-sources / health-aggregation-policies / composite-health-checks）の山括弧が元に戻る後退が見つかった
_ANGLE_HELP = {
    'compute-health-sources.md': ('HEALTH_SOURCE_NAME', 'REGION'),
    'compute-health-aggregation-policies.md': ('HEALTH_AGGREGATION_POLICY_NAME', 'REGION'),
    'compute-composite-health-checks.md': ('COMPOSITE_HEALTH_CHECK_NAME', 'REGION'),
}
for _pg, _toks in _ANGLE_HELP.items():
    _lst = ', '.join(f'`<{t}>`' for t in _toks)
    _bare = ', '.join(f'`{t}`' for t in _toks)
    _part = (f'the angle-bracket placeholders in the example ({_lst}) are written without the brackets ({_bare}), '
             'because a shell reads `<` and `>` as redirections (Notes)')
    _note = (f'Corrected from the official docs (angle-bracket placeholders): the examples in `gcloud help` write placeholders in angle brackets ({_lst}). '
             'In a shell, `<` and `>` are redirections, so a pasted example fails with "No such file or directory" (tested with bash and zsh), '
             'and if a file of that name exists, the command runs without the value and writes its output to a file named by the word after `>` '
             '(such as the next flag, which the command then does not receive). The examples marked Adapted write them without the brackets '
             f'({_bare}). Replace them with your values')
    HELP_TEXT_FIXES.setdefault(_pg, []).extend(
        [(f'<{t}>', t, _part if n == 0 else '', _note) if n == 0 else (f'<{t}>', t, '') for n, t in enumerate(_toks)])

PAGE_NOTES['apigee-products.md'] = PAGE_NOTES.get('apigee-products.md', []) + [(
    'Corrected from the official docs (the help text above is verbatim): the `--internal-access` description of `gcloud apigee products create` '
    'and `gcloud apigee products update` says "Prevent external access to this API product.", and the `create` example "To restrict the new API '
    'product to internal users only" uses it, but the access level does not block API calls. The API product documentation (' + _APIGEE_WAP + ', '
    'retrieved 2026-11-30) says "There is no functional difference between `Private` and `Internal only` access levels." (the `--private-access` '
    'description above says such a product is "accessible by external developers") and "API key enforcement doesn\'t happen automatically." ... '
    '"If you do not include a credential enforcement policy in your API Proxy, any caller can invoke your APIs." Restrict callers with a '
    'VerifyAPIKey policy or the `VerifyAccessToken` operation of the OAuthV2 policy in the API proxies of the product; see '
    '[what-api-product.md](../../apigee-publish-products-portal/what-api-product.md)'
), (
    'Caution (the help text above is verbatim): the `--quota`, `--quota-interval` and `--quota-unit` flags of `gcloud apigee products create` and '
    '`gcloud apigee products update` and the quota examples ("To impose a quota of 50 calls per half-hour on a new all-inclusive API product", '
    '"To impose a quota of 45 calls per minute per application on the API product") only store the limit on the API product; it is not enforced '
    'by itself. The API product documentation (' + _APIGEE_WAP + ', retrieved 2026-11-30) says "Setting quota limits on an API product does not '
    'automatically enforce quotas. It\'s simply a default limit that can be referenced in quota policies.", and ' + _APIGEE_EML + ' (retrieved '
    '2026-11-30) says "You must also add Quota policies to the API proxies that are referenced by the API product to ensure the quota value '
    'defined at the API product-level is enforced." Add a Quota policy with the `<UseQuotaConfigInAPIProduct>` element to those API proxies; see '
    '[what-api-product.md](../../apigee-publish-products-portal/what-api-product.md) and '
    '[quota-policy.md](../../apigee-policies-quota-spike-arrest/quota-policy.md)'
)]
# #1453 r1（Codex P0）: --gateway-plugin-addon-config-configs の pluginInstance の書式の説明は `pluginInstances` だが、プラグインインスタンスの名前は `instances`。
# 例（help の原文どおり `instances`）は正しいので直さず、説明の誤りを Notes に書く（Discovery 側は gen_machine.py の REST_ERRATA）
PAGE_NOTES['apihub-addons.md'] = PAGE_NOTES.get('apihub-addons.md', []) + [(
    'Corrected from the official docs (the help text above is verbatim): the description of the `pluginInstance` key of '
    '`--gateway-plugin-addon-config-configs` gives the format `projects/{project}/locations/{location}/plugins/{plugin}/pluginInstances/{plugin_instance}` '
    '(the Discovery description of `GatewayPluginConfig.pluginInstance` has the same text), but plugin instances are named '
    '`projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`: the path pattern of the plugin instance methods in the Discovery '
    'document (`apihub.projects.locations.plugins.instances.get` and the others) is `^projects/[^/]+/locations/[^/]+/plugins/[^/]+/instances/[^/]+$`, the '
    'resource pattern of `PluginInstance` in google/cloud/apihub/v1/plugin_service.proto at googleapis commit `97f6460` is '
    '`projects/{project}/locations/{location}/plugins/{plugin}/instances/{instance}`, and the proto comment of `GatewayPluginConfig.plugin_instance` in '
    'google/cloud/apihub/v1/addon_service.proto at googleapis commit `0b7370eb7343b2d55212f420624b832955c09594` (retrieved 2026-11-30) gives the same '
    '`.../plugins/{plugin}/instances/{instance}` format. The `manage-config` example on this page uses `instances`, as in `gcloud help`')]

# `--project` が作用先を決めない（リソースが自分の ID で決まる）グループの文面。収録済み main の gcp-foundation（resource-manager の tags / folders /
# boundaries / capabilities / capability-configs）は、レビューで「--project は quota と billing のプロジェクトで、作用先を選ばない」と直している。
# 生成した Adapted 行と Notes の Corrected 行を、その文面に置き換える（block_modes.json の noproj とは別で、`--project=PROJECT_ID` は足したまま）
QUOTA_PAGE = re.compile(r'/gcloud/resource-manager/resource-manager-(?:tags|folders|boundaries|capabilities|capability-configs|semantic-tags|org-policies)[^/]*\.md$')
QUOTA_OWN_ID = ('These resources are identified by their own ID (a numeric folder or organization ID, `tagKeys/...`, `tagValues/...` or a full resource name), '
                'so `--project` does not select the target: it sets only the project that gcloud uses for the request (quota and billing).')
QUOTA_SUBS = [
    ('example names the target project with the `PROJECT_ID` placeholder',
     'example adds `--project=PROJECT_ID` as the project that gcloud uses for the request (quota and billing; it does not select the target)'),
    ('the IAM policy examples name the target project (`--project=PROJECT_ID`)',
     'the IAM policy examples name the project that gcloud uses for the request (`--project=PROJECT_ID`; quota and billing, not the target)'),
    ('examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and a same-named '
     'resource in another project could get the binding changed; the examples here add `--project=PROJECT_ID` (replace it with the target project, or use the '
     'fully qualified resource name).',
     'examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). '
     + QUOTA_OWN_ID + ' Check the target resource by its ID before changing the binding.'),
    ('examples in `gcloud help` pass a short resource ID without `--project`, so gcloud takes the project from the `core/project` property and could show the '
     'policy or permissions of a same-named resource in another project; the examples here add `--project=PROJECT_ID` (replace it with the target project, or '
     'use the fully qualified resource name).',
     'examples in `gcloud help` pass a short resource ID without `--project`, the examples here add `--project=PROJECT_ID` (replace it with your project). '
     + QUOTA_OWN_ID),
    ('or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use '
     '`--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the '
     'same group where it exists, with the same project, location and ID as the change.',
     'or leave it to the `core/project` property; the examples here use `--project=PROJECT_ID` (replace it with your project). ' + QUOTA_OWN_ID
     + ' Replace the resource IDs in the example with your values, and check the target first by its ID and parent with the `describe` command of the same '
     'group where it exists.'),
    ('(and placeholders for resource IDs), for checking a resource before a change. The examples in `gcloud help` may name a different resource in the check '
     'than in the change, so when you use one for that, give it the same project, location and ID as the change.',
     '(resource IDs are written as placeholders only where the Adapted line of the example says so; otherwise they are kept as the help gives them), for '
     'checking a resource before a change. The examples in `gcloud help` may name a different resource in the check than in the change, so when you use one '
     'for that, give it the same resource ID (and, where the command takes one, location) as the change.'),
]


# ---- gcp-networking の help 本文の訂正（収録済み main の同ページが直している型。runnable form ではなく help の例そのものを直す）----
HELP_TEXT_FIXES.setdefault('ids-operations.md', []).append((
    'projects/PROJECT_ID/locations/us-central1-a/endpoints/OPERATION_ID',
    'projects/PROJECT_ID/locations/us-central1-a/operations/OPERATION_ID',
    'the fully qualified example uses `operations/OPERATION_ID` in place of `endpoints/OPERATION_ID` (see Notes)',
    'Corrected from the official docs: the fully qualified `gcloud alpha ids operations cancel` example in `gcloud help` (alpha, retrieved 2026-12-01) names the '
    'resource `projects/PROJECT_ID/locations/us-central1-a/endpoints/OPERATION_ID`; an operation is `.../operations/OPERATION_ID`, as in the `describe` and '
    '`wait` examples on this page, so the example here uses `operations`'))
for _pg, _grp in (('edge-cloud-identity-providers.md', 'edge-cloud'), ('zone-management-identity-providers.md', 'zone-management')):
    HELP_TEXT_FIXES.setdefault(_pg, []).append((
        'identity-providers delete delete \\\n',
        'identity-providers delete \\\n',
        'the `delete` example drops the duplicated `delete` before the positional argument (see Notes)',
        f'Corrected from the official docs: the `gcloud alpha {_grp} identity-providers delete` example in `gcloud help` (alpha, retrieved 2026-12-01) repeats '
        '`delete` (`... identity-providers delete delete sample-identity-provider ...`), which passes `delete` as a second positional argument; the SYNOPSIS takes a '
        'single `IDENTITY_PROVIDER`, so the example here has one `delete`'))
HELP_TEXT_FIXES.setdefault('network-connectivity-spokes-create.md', []).append((
    '--region=us-central1 \\\n            --project=PROJECT_ID',
    '--region=us-central1 \\\n            --vpn-tunnel=VPN_TUNNEL \\\n            --project=PROJECT_ID',
    'the `create` example adds `--vpn-tunnel=VPN_TUNNEL`, one of the connection-type flags that the SYNOPSIS requires (Notes)',
    'Corrected from the official docs: the `create` example passes `--hub` and `--region` but none of `--interconnect-attachment`, `--router-appliance` and '
    '`--vpn-tunnel`, one of which the SYNOPSIS requires (REQUIRED FLAGS group), so the command fails as written; the example here adds '
    '`--vpn-tunnel=VPN_TUNNEL` as a placeholder, and you can use `--interconnect-attachment` or `--router-appliance` instead'))
HELP_TEXT_FIXES.setdefault('network-connectivity-regional-endpoints.md', []).append((
    '[--project=PROJECT_ID]',
    '--project=PROJECT_ID',
    'the `describe` example writes the target project without the square brackets that mark it as optional (Notes)',
    'Corrected from the official docs: the `describe` example in `gcloud help` writes `[--project=my-project]` in square brackets, which a shell passes as one '
    'literal argument (`unrecognized arguments`); the example here passes `--project=PROJECT_ID` without brackets, so the command names its target project'))


def quota_wording(path, check=False):
    if not QUOTA_PAGE.search(path):
        return False
    s = open(path).read()
    ns = s
    for old, new in QUOTA_SUBS:
        ns = ns.replace(old, new)
    if ns != s and not check:
        open(path, 'w').write(ns)
    return ns != s


def placeholder_refs(path, check=False):
    """Adapted 行が `X_ID` への置き換えを述べたブロックで、同じ EXAMPLES の別コマンド（作成後の確認の `describe` など）に
    同じフラグの元の値が残っていれば、同じプレースホルダーにする（冪等）。"""
    s = open(path).read()
    body, sep, notes = s.partition('\n## Notes\n')
    secs = re.split(r'(?m)^(?=### )', body)
    for i, sec in enumerate(secs):
        head = sec.split('```', 1)[0]
        # EXAMPLES 節だけ（次の節見出しか囲みの終わりまで）。FLAGS 節などの help 本文は書き換えない
        ex = re.search(r'(?ms)^EXAMPLES\n.*?(?=^[A-Z][A-Z /-]+$|^```)', sec)
        if not ex or 'with placeholders (' not in head:
            continue
        new = ex.group(0)
        for ph in re.findall(r'`([A-Z][A-Z0-9_]*)_ID`', head.split('with placeholders (', 1)[1].split(')', 1)[0]):
            flag = '--' + ph.lower().replace('_', '-')
            if re.search(re.escape(flag) + '=' + ph + r'_ID(?![A-Z_])', new):
                # 値が完全修飾名（`projects/.../networks/x`）なら ID の部分（末尾の要素）だけを置き換え、接頭辞と引用符は保つ。
                # 末尾がすでにプレースホルダーなら何も変えない
                def _sub(m, flag=flag, ph=ph):
                    q, v = m[1], m[2]
                    if '/' in v:
                        head_, _, last = v.rpartition('/')
                        v = head_ + '/' + (last if re.fullmatch(r'[A-Z][A-Z0-9_]*', last) else ph + '_ID')
                    else:
                        v = ph + '_ID'
                    return f'{flag}={q}{v}{q}'
                new = re.sub(re.escape(flag) + r'''=(?!["']?''' + ph + r'''(?:_ID)?(?![A-Z_]))(["']?)([^\s\\"']+)\1(?=\s|\\|$)''', _sub, new)
        secs[i] = sec[:ex.start()] + new + sec[ex.end():]
    ns = ''.join(secs) + sep + notes
    if ns != s and not check:
        open(path, 'w').write(ns)
    return ns != s


if __name__ == '__main__' and NARROW:
    # narrow モード: runnable form の新設・Deprecated の Notes・最小例・旧 Notes 行の掃除はせず、iam_note() の 4 種類の書き換えだけを当てる
    check = '--check' in sys.argv
    n = sum(iam_note(p, check) for p in sys.argv[1:] if p != '--check')
    print(f'changed: {n}', file=sys.stderr)
elif __name__ == '__main__':
    check = '--check' in sys.argv
    n = sum(drop_stale(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(process(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(dep_note(p, check) for p in sys.argv[1:] if p != '--check')
    collect_preflight_groups([p for p in sys.argv[1:] if p != '--check'])
    n += sum(iam_note(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(minex(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(placeholder_refs(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(runnable_refs(p, check) for p in sys.argv[1:] if p != '--check')
    n += sum(quota_wording(p, check) for p in sys.argv[1:] if p != '--check')
    print(f'changed: {n}', file=sys.stderr)
