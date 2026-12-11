"""add_runnable.py に workflows run の --data（有効な JSON）と deploy の環境変数フラグ例（変数のクォート）の補正を足す（1 回だけ実行）。"""
import sys

p = sys.argv[1]
t = open(p).read()

# 1) run: backtick 除去の Notes から my-data の一文を外し、--data を JSON にする run 専用の補正を後ろに足す
old_note = (" The runnable form passes the flag without backticks. `my-data` stands for the workflow argument, which the `--data` description says is a "
            "\"JSON string with data that will be passed to the workflow as an argument\"'),\n")
old_note = old_note.replace(' The runnable', '; the runnable')
assert t.count(old_note) == 1, t.count(old_note)
new_note = ("; the runnable form passes the flag without backticks'),\n"
            "    (re.compile(r'^workflows-run\\.md$'), re.compile(r'--data=my-data\\b'), \"--data='{\\\"message\\\":\\\"my-data\\\"}'\",\n"
            "     'the examples pass `--data=my-data`, but the `--data` description says the value is a \"JSON string with data that will be passed to the workflow as an argument\", '\n"
            "     'and `my-data` is not valid JSON; the runnable form passes a JSON object in single shell quotes (`--data=\\'{\"message\":\"my-data\"}\\'`)'),\n")
t = t.replace(old_note, new_note, 1)

# 2) deploy: フラグ説明の Example は ${workflow_name} を未クォートで展開する
anchor = "for _p in ('pubsub-lite-operations.md', 'pubsub-lite-reservations.md', 'pubsub-lite-subscriptions.md', 'pubsub-lite-topics.md'):"
assert t.count(anchor) == 1
assert "EXTRA['workflows-deploy.md']" not in t
add = '''EXTRA['workflows-deploy.md'] = ([
    'workflow_name=my-workflow',
    'gcloud workflows deploy "${workflow_name}" --clear-env-vars',
    "cat > env_vars.yaml <<'EOF'\\npolicy: global\\nretry_count: 5\\nEOF\\ngcloud workflows deploy \\"${workflow_name}\\" --env-vars-file=env_vars.yaml",
    'gcloud workflows deploy "${workflow_name}" --remove-env-vars=policy,retry_count',
    'gcloud workflows deploy "${workflow_name}" --set-env-vars=policy=global,retry_count=5',
    'gcloud workflows deploy "${workflow_name}" --update-env-vars=policy=regional,retry_count=2'],
    'the `Example:` lines of the environment-variable flags expand `${workflow_name}` unquoted, which splits a value that contains spaces and expands glob characters; '
    'the runnable form sets `workflow_name` and quotes it (`"${workflow_name}"`). The `--remove-env-vars` example ends its list with `...` (`policy,retry_count...`), '
    'which would be taken as part of the key `retry_count...`; the runnable form drops it. The `--env-vars-file` example writes the `env_vars.yaml` content shown under '
    '"Inside env_vars.yaml" to a file first',
    'gcloud workflows deploy')
'''
t = t.replace(anchor, add + anchor, 1)
open(p, 'w').write(t)
print('ok')
