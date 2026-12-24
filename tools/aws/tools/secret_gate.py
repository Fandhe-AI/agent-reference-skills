"""Secret-pattern gate (AWS edition of _/tools/gcp/durable/bin-2026-12-01/secret_gate.py, 2026-12-01).

Input: a unified diff on stdin (added lines only, as in the GCP gate), or `--files <path> ...` / `--root <dir>` to scan
every line of the given Markdown files (used for machine-generated pages before they are staged).
Output: counts per rule and `REVIEW <file>:<line> <rule>` for hits that are not allowed. Values are NEVER printed.
Exit 0 = no hits that need review, 1 = review needed, 2 = error (unreadable input, bad arguments) -- fail-closed.

Rules:
  key      a secret-ish key name (optionally closed by a quote, as in JSON) followed by `:` / `=` and a value of 8+ chars.
           Key names (case-insensitive): the GCP gate's list plus *secret_access_key / *access_key_id (and *token), which
           covers aws_access_key_id / aws_secret_access_key / aws_session_token and the JSON forms AccessKeyId /
           SecretAccessKey / SessionToken used in API examples. (A wider *secret* matched every `secretsmanager:` IAM
           action name -- 235 false hits on iam-actions/secretsmanager.md -- so it was narrowed back.) The GCP gate's placeholder
           exemption ($..., <...>, {{...}}, ALL_CAPS, YOUR, REPLACE) still applies, EXCEPT when the value itself matches
           the akid or secret40 shape (an all-caps AKIA... key must not pass as a placeholder). Key names in NOT_SECRET_TOKEN
           (ClientToken, NextToken, ChangeToken, ... -- idempotency / pagination handles) are exempt unless the value
           has the akid / secret40 shape. Values containing regex /
           template syntax ([, ${, backslash, (?, {n,, *, ^) are exempt (constraint patterns and ARN templates on generated pages).
  akid     AKIA / ASIA + 16 uppercase letters or digits, anywhere on the line.
  secret40 a 40-char run of [A-Za-z0-9/+] (not part of a longer run) containing an uppercase letter, a lowercase letter
           and a digit -- the shape of an AWS secret access key. Lowercase hex (git SHAs such as the api-models-aws pin)
           cannot match because it has no uppercase letter.
  Other key formats (2026-12-24), anywhere on the line, reported under the names in FORMATS: github, google-api,
           google-oauth, google-secret, slack, pem, jwt, sk (`sk-...` API keys) and url-cred (user:password@ in a URL).
           These have NO exemption: neither the ALLOWED list, `EXAMPLE` nor the placeholder rule applies to them.
Allowed values: ONLY the documented example values below, compared verbatim. Each was found in the AWS CLI User Guide
Markdown twin https://docs.aws.amazon.com/cli/latest/userguide/cli-configure-files.md (retrieved 2026-12-01, saved under
the scratchpad as twins/md/docs.aws.amazon.com__cli__latest__userguide__cli-configure-files.md). Since 2026-12-01
(coordinator decision, trial 1 follow-up) a matched value is also accepted when it contains the uppercase substring
`EXAMPLE` -- AWS's documented placeholder convention (AKIAIOSFODNN7EXAMPLE, ...EXAMPLEKEY, AQoEXAMPLEH4aoAH0gNCAPy...).
Any other value -- including the realistic-looking keys in some API Reference examples -- is reported.
Secrets Manager ARN exception (user decision 2026-12-14, PR #2930; nothing broader): a key-rule match whose key is the
literal `secret` resource-type segment of an ARN of the exact form arn:aws:secretsmanager:<region>:<account>:secret:<name>
(region a region code or `*`, account 12 digits or `*`, name of ARN secret-name characters and `*` / `?` wildcards) is
not a key / value pair: the name of a secret is not its value. keys() skips only that match; the akid / secret40 rules
and every other key match on the same line are still checked, in scan_line, matched_values and allowlisted_only."""
import os, re, sys, glob

ALLOWED = {
    # access key IDs (cli-configure-files.md: 7 / 1 / 2 / 1 occurrences)
    'AKIAIOSFODNN7EXAMPLE', 'AKIAI44QH8DHBEXAMPLE', 'ASIAIOSFODNN7EXAMPLE', 'ASIAI44QH8DHBEXAMPLE',
    # secret access keys (cli-configure-files.md: 4 / 2 occurrences)
    'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY', 'je7MtGbClwBF/2Zp9Utk/h3yCo8nvbEXAMPLEKEY',
}
# JSON keys ("SecretAccessKey": "...", "SessionToken": "...") have a closing quote before ':', so it is optional here.
KEY = re.compile(r'(password|passwd|secret|client_secret|[a-z_]*secret_?access_?key|api_?key|[a-z_]*token|[a-z_]*access_?key_?id'
                 r'|private_?key)["\']?\s*[:=]\s*(\S{8,})', re.I)
PH = re.compile(r'''^["'`]?(\$|<|\{\{|[A-Z][A-Z0-9_]{3,}(["'`\s,;)\]]|$)|YOUR|REPLACE)''')
# Token parameters of AWS APIs that are idempotency / pagination / concurrency handles, not credentials. Matched on
# the key name only (case-insensitive, `_` ignored); the value is still checked against akid / secret40.
NOT_SECRET_TOKEN = {'clienttoken', 'clientrequesttoken', 'nexttoken', 'changetoken', 'updatetoken', 'paginationtoken',
                    'continuationtoken', 'idempotencytoken', 'nextpagetoken', 'nextcontinuationtoken'}
PATTERN_LIKE = re.compile(r'\[|\$\{|\\|\(\?|\{\d+,|\*|\^')
# The `secret:` segment of a Secrets Manager ARN, ending exactly where KEY's `secret` match starts (see sm_arn_secret).
SM_ARN_PREFIX = re.compile(r'(?<![A-Za-z0-9:_-])arn:aws:secretsmanager:([a-z]{2}(-[a-z]+)+-\d|\*):(\d{12}|\*):$')
SM_SECRET_NAME = re.compile(r'[A-Za-z0-9/_+=.@*?-]+')
AKID = re.compile(r'(?<![A-Z0-9])(AKIA|ASIA)[A-Z0-9]{16}(?![A-Z0-9])')
# Known key formats of other providers. No exemption applies (see module docstring).
FORMATS = {k: re.compile(v) for k, v in {
    'github': r'\bgh[pousr]_[A-Za-z0-9]{36,}|\bgithub_pat_[A-Za-z0-9_]{60,}',
    'google-api': r'\bAIza[0-9A-Za-z_-]{35}',
    'google-oauth': r'\bya29\.[0-9A-Za-z_-]{20,}',
    'google-secret': r'\bGOCSPX-[0-9A-Za-z_-]{20,}',
    'slack': r'\bxox[abprs]-[0-9A-Za-z-]{20,}',
    'pem': r'-----BEGIN (?:[A-Z]+ )*PRIVATE KEY-----',
    'jwt': r'\beyJ[0-9A-Za-z_-]{10,}\.eyJ[0-9A-Za-z_-]{10,}\.[0-9A-Za-z_-]{10,}',
    'sk': r'\bsk-[A-Za-z0-9_-]{32,}',
    'url-cred': r'\b[a-z][a-z0-9+.-]*://[^\s/:@<>"\'`]*:[^\s/@<>"\'`]{6,}@[A-Za-z0-9]',
}.items()}
S40 = re.compile(r'(?<![A-Za-z0-9/+=])[A-Za-z0-9/+]{40}(?![A-Za-z0-9/+=])')


def format_hits(text):
    """Yield (rule, value) for every match of FORMATS on one line. Callers must never print or store the values."""
    for rule, rx in FORMATS.items():
        for m in rx.finditer(text):
            yield rule, m.group(0)


def ok_value(v):
    """A matched value that may be published: on ALLOWED, or containing the uppercase substring EXAMPLE (case-sensitive:
    a random key that happens to contain lowercase "example" is not accepted)."""
    return v in ALLOWED or 'EXAMPLE' in v


def sm_arn_secret(text, k, cut):
    """True when the KEY match k is the `secret` resource-type segment of an arn:aws:secretsmanager ARN: the key text is
    exactly `secret` (lowercase), `:` follows it directly, the text before it is the ARN prefix (SM_ARN_PREFIX, anchored
    at the match start), and the cut value is a secret name (SM_SECRET_NAME after stripping quotes / brackets)."""
    if k.group(1) != 'secret' or text[k.end(1):k.end(1) + 1] != ':':
        return False
    if not SM_ARN_PREFIX.search(text[:k.start(1)]):
        return False
    return bool(SM_SECRET_NAME.fullmatch(strip(cut)))


def keys(text):
    """Yield (key name, value) for every key-rule match, with the value cut at its own end: at the closing quote when it
    starts with a quote, otherwise at the first , ; ) } ]. KEY's value group is \\S{8,}, which on a minified JSON line runs
    through the following fields; without the cut, a later field containing EXAMPLE (or an allowlisted value) could make
    a real token before it pass, and later keys on the line would never be matched. The search resumes after the cut
    value, so every key on the line is checked. Values shorter than 8 characters after the cut are not reported."""
    pos = 0
    while True:
        k = KEY.search(text, pos)
        if not k:
            return
        v = k.group(2)
        if v[0] in '"\'`':
            end = v.find(v[0], 1)
            cut = v[:end + 1] if end > 0 else v
        else:
            cut = re.split(r'[,;)}\]]', v, maxsplit=1)[0]
        pos = k.start(2) + max(len(cut), 1)
        if sm_arn_secret(text, k, cut):
            continue                          # a Secrets Manager secret name, not a value (see module docstring)
        if len(cut.strip('"\'`')) >= 8:
            yield k.group(1), cut


def strip(v):
    return v.strip('"\'`{}[](),;')


def secret_like(tok):
    # Random base64 (an AWS secret key) mixes cases with few long lowercase runs. Generated pages are full of 40-char
    # CamelCase identifiers and paths ("ApplicationAutoScaling...", "aws/Lambda/..."), whose letters are mostly in
    # lowercase runs of 4+. Measured on the 452-service generation (2026-12-01): 292 such 40-char runs, 290 of them 0.40-0.90,
    # the documented example key 0.0 and one sha256 digest example 0.1. Threshold 0.35; anything below it is reported for review.
    if not (re.search(r'[A-Z]', tok) and re.search(r'[a-z]', tok) and re.search(r'[0-9/+]', tok)):
        return False
    wordy = sum(len(r) for r in re.findall(r'[a-z]{4,}', tok)) / len(tok)
    return wordy < 0.35


def scan_line(text):
    """Return a list of (rule, allowed) for every match on one line."""
    out = [(rule, False) for rule, _ in format_hits(text)]
    for m in AKID.finditer(text):
        out.append(('akid', ok_value(m.group(0))))
    for m in S40.finditer(text):
        if secret_like(m.group(0)):
            out.append(('secret40', ok_value(m.group(0))))
    for name, v in keys(text):
        core = strip(v)
        if name.replace('_', '').lower() in NOT_SECRET_TOKEN and not (AKID.search(v) or any(secret_like(t) for t in S40.findall(v))):
            out.append(('key', True))
        elif ok_value(core):
            out.append(('key', True))
        elif AKID.search(v) or any(secret_like(t) for t in S40.findall(v)):
            out.append(('key', False))       # the placeholder exemption must not hide a key-shaped value
        else:
            # Generated pages print constraint patterns and ARN templates after names such as `secret:` / `token:`
            # (`arn:...:secret:[a-zA-Z0-9/_+=.@-]+$`, `arn:${Partition}:...`). A regex / template is not a value.
            out.append(('key', bool(PH.match(v)) or bool(PATTERN_LIKE.search(v))))
    return out


def matched_values(lines):
    """Yield (rule, value) for every match of the rules (akid / secret40 / key / FORMATS) on the given lines, exactly the
    matches allowlisted_only looks at. For in-process counting only: callers must never print or store the values."""
    for text in lines:
        yield from format_hits(text)
        for m in AKID.finditer(text):
            yield 'akid', m.group(0)
        for m in S40.finditer(text):
            if secret_like(m.group(0)):
                yield 'secret40', m.group(0)
        for _, v in keys(text):
            yield 'key', strip(v)


def allowlisted_only(lines):
    """Stricter check for publishing official examples (main's decision 2026-12-01): an example is published only if
    every match of akid / secret40 / key on every line is a value on the ALLOWED list or contains EXAMPLE (ok_value)
    and no line matches FORMATS. The placeholder / pattern /
    NOT_SECRET_TOKEN exemptions of scan_line do not count here. Returns (ok, n_matches). Values are not returned."""
    n = 0
    for text in lines:
        for _ in format_hits(text):
            return False, n + 1
        for m in AKID.finditer(text):
            n += 1
            if not ok_value(m.group(0)):
                return False, n
        for m in S40.finditer(text):
            if secret_like(m.group(0)):
                n += 1
                if not ok_value(m.group(0)):
                    return False, n
        for _, v in keys(text):
            n += 1
            if not ok_value(strip(v)):
                return False, n
    return True, n


def main():
    hits, bad, allowed = {}, [], 0
    args = sys.argv[1:]
    if args and args[0] in ('--files', '--root'):
        if len(args) < 2:
            raise SystemExit(2)
        files = args[1:] if args[0] == '--files' else sorted(glob.glob(os.path.join(args[1], '**', '*.md'), recursive=True))
        if args[0] == '--root' and not os.path.isdir(args[1]):
            raise FileNotFoundError(args[1])
        n = 0
        for f in files:
            with open(f, encoding='utf-8') as fh:      # missing / non-UTF-8 file -> exception -> exit 2
                for ln, line in enumerate(fh, 1):
                    for rule, ok in scan_line(line):
                        hits[rule] = hits.get(rule, 0) + 1
                        if ok:
                            allowed += 1
                        else:
                            bad.append(f'{f}:{ln} {rule}')
            n += 1
        print(f'files scanned {n}')
    else:
        f, ln, old, new = None, 0, 0, 0                # old / new: lines left in the hunk (same reader as the GCP edition)
        sys.stdin.reconfigure(newline='\n')            # a lone CR inside a line is not a line end
        for l in sys.stdin:
            if l.startswith('@@@') and old <= 0 and new <= 0:
                print('secret_gate error: combined diff is not supported')
                raise SystemExit(2)
            if l.startswith('\\'):                     # "\ No newline at end of file"
                continue
            if old <= 0 and new <= 0:                  # headers only outside a hunk: an added line "++ ..." looks like one
                if l.startswith('+++ '):
                    f = l[6:].strip(); continue
                m = re.match(r'@@ -\d+(?:,(\d+))? \+(\d+)(?:,(\d+))? @@', l)
                if m:
                    old, ln, new = int(m.group(1) or 1), int(m.group(2)), int(m.group(3) or 1); continue
            old -= not l.startswith('+'); new -= not l.startswith('-')
            if l.startswith('+'):
                for rule, ok in scan_line(l[1:]):
                    hits[rule] = hits.get(rule, 0) + 1
                    if ok:
                        allowed += 1
                    else:
                        bad.append(f'{f}:{ln} {rule}')
                ln += 1
            elif not l.startswith('-'):
                ln += 1
    print(f'secret-pattern hits {sum(hits.values())} {dict(sorted(hits.items()))} exempt (documented example / placeholder / pattern) {allowed} review {len(bad)}')
    for b in sorted(set(bad)):
        print('  REVIEW', b)
    sys.exit(1 if bad else 0)


if __name__ == '__main__':
    try:
        main()
    except SystemExit:
        raise
    except Exception as e:
        print('secret_gate error', type(e).__name__)
        sys.exit(2)
