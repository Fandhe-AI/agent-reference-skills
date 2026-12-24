#!/usr/bin/env python3
"""check.py のテスト。小さな help とページを一時リポジトリに作り、終了コードを確かめる(ネットワークは使わない)。
実行: python3 -I .github/scripts/gcloud-help-check/test_check.py"""
import os, subprocess, sys, tempfile, unittest

CHECK = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'check.py')
PATH = 'skills/gcp-demo/references/gcloud/demo/demo-things.md'
ADAPTED = ('Adapted (not in the official docs): in this help text, the `delete` example names the target project with the `PROJECT_ID` '
            'placeholder and the existing resources with placeholders (`THING_ID`); the rest of the help text is verbatim (see Notes).')
HELP = '''NAME
    gcloud demo things delete - delete a thing

SYNOPSIS
    gcloud demo things delete THING [--force] [--zone=ZONE]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Delete a thing. The caller must own the thing.

EXAMPLES
    To delete my-thing, run:

        $ gcloud demo things delete my-thing \\
            --zone=us-central1-a

FLAGS
    --force
        Delete without checks. Contact test-user@gmail.com for details.
'''
BETA = '''NAME
    gcloud beta demo things list - list things

SYNOPSIS
    gcloud beta demo things list [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    List things.
'''
POLICY = '''NAME
    gcloud demo things set-iam-policy - set the policy

SYNOPSIS
    gcloud demo things set-iam-policy THING POLICY_FILE

DESCRIPTION
    Set the policy.

EXAMPLES
    To set the policy, run:

        $ gcloud demo things set-iam-policy my-thing policy.json

    See the documentation for the format.
'''
OK = HELP.replace('To delete my-thing', 'To delete THING_ID').replace('delete my-thing \\', 'delete THING_ID \\').replace('us-central1-a', 'us-central1-a \\\n            --project=PROJECT_ID')


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f: f.write(text)


def section(cmd, body, note=''):
    return f'### gcloud {cmd}\n\n' + (note + '\n\n' if note else '') + '```text\n' + body + '```\n\n'


def page(body=HELP, note='', version='596.0.1', extra=''):
    return ('---\nsource: x\n---\n\n# Demo\n\n## Signature / Usage\n\n' + section('demo things delete', body, note) + extra + '## Notes\n\n'
            f'- Text taken verbatim from `gcloud meta generate-help-docs` of Google Cloud CLI {version} (retrieved 2026-12-23).\n')


class Check(unittest.TestCase):
    exc = None

    def setUp(self):
        t = tempfile.TemporaryDirectory(); self.addCleanup(t.cleanup); self.d = t.name; self.repo = os.path.join(self.d, 'repo'); self.help = os.path.join(self.d, 'help')
        for p, b in (('demo/things/delete', HELP), ('beta/demo/things/list', BETA), ('demo/things/set-iam-policy', POLICY)):
            write(os.path.join(self.help, p), b)
        os.mkdir(self.repo); self.git('init', '-q'); self.commit('README.md', 'x')

    def git(self, *a):
        subprocess.run(['git', '-c', 'user.name=t', '-c', 'user.email=t@invalid', '-c', 'commit.gpgsign=false', *a], cwd=self.repo, check=True, capture_output=True)

    def commit(self, path, text):
        write(os.path.join(self.repo, path), text); self.git('add', '-A'); self.git('commit', '-qm', 'x')

    def check(self, base='HEAD^1', versions=('593.0.0', '596.0.1')):
        if self.exc is not None: write(os.path.join(self.d, 'exc.tsv'), self.exc)
        q = subprocess.run([sys.executable, '-I', CHECK, '--base', base, *(f'--help-dir={v}={self.help}' for v in versions),
                            *([] if self.exc is None else ['--exceptions', os.path.join(self.d, 'exc.tsv')])], cwd=self.repo, capture_output=True, text=True)
        self.out = q.stdout + q.stderr; return q.returncode

    def expect(self, code, text, path=PATH):
        self.commit(path, text); self.assertEqual(self.check(), code, self.out)

    # 通るもの
    def test_no_target(self): self.expect(0, 'x', 'skills/gcp-demo/references/rest/demo/demo.md')
    def test_verbatim(self): self.expect(0, page())
    def test_adapted(self): self.expect(0, page(OK, ADAPTED)); self.assertIn('認めた差の件数 3', self.out); self.assertIn("'my-thing' → 'THING_ID'", self.out)
    def test_caution_between(self): self.expect(0, page(OK, ADAPTED + '\n\nCaution (not in the official docs): do not paste.'))
    def test_reserved_domain(self): self.expect(0, page(HELP.replace('@gmail.com', '@example.com'), ADAPTED))
    def test_beta_part(self): self.expect(0, page(extra=section('beta demo things list', BETA.split('\nDESCRIPTION')[0])))
    def test_group(self):
        b = BETA.replace('things list - list things', 'things - manage things').replace('things list [G', 'things COMMAND [G'); write(os.path.join(self.help, 'beta/demo/things/GROUP'), b)
        self.expect(0, page(extra=section('beta demo things', b.split('\nDESCRIPTION')[0])))
    def test_policy_example_removed(self):
        b = POLICY.replace('    To set the policy, run:\n\n        $ gcloud demo things set-iam-policy my-thing policy.json\n\n', '')
        self.expect(0, page(extra=section('demo things set-iam-policy', b, 'Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole policy.')))
    def test_old_block_is_reported_only(self):
        self.commit(PATH, page(HELP + '    An old difference.\n')); self.commit(PATH, page(HELP + '    An old difference.\n') + '\nnew note\n')
        self.assertEqual(self.check(), 0, self.out); self.assertIn('そのうち既存の差 1', self.out)

    # 落ちるもの: 原文との差
    def test_added_sentence(self): self.expect(1, page(HELP.replace('own the thing.', 'own the thing. It cannot be undone.')))
    def test_added_sentence_adapted(self): self.expect(1, page(OK.replace('own the thing.', 'own the thing. It cannot be undone.'), ADAPTED))
    def test_changed_word(self): self.expect(1, page(HELP.replace('must own', 'may own')))
    def test_changed_word_adapted(self): self.expect(1, page(OK.replace('must own', 'may own'), ADAPTED))
    def test_removed_sentence(self): self.expect(1, page(OK.replace(' The caller must own the thing.', ''), ADAPTED))
    def test_unknown_flag(self): self.expect(1, page(OK.replace('[--force]', '[--force] [--purge]'), ADAPTED))
    def test_unknown_flag_in_example(self): self.expect(1, page(OK.replace('--project=PROJECT_ID', '--project=PROJECT_ID --purge=PROJECT_ID'), ADAPTED))
    def test_unknown_command(self): self.expect(1, page(extra=section('demo things purge', HELP.replace('things delete', 'things purge'))))
    def test_ga_part_only(self): self.expect(1, page(HELP.split('\nDESCRIPTION')[0]))
    def test_block_missing(self): self.expect(2, page().replace('```text\nNAME', '```\nNAME'))

    # 落ちるもの: 例外の注記の悪用
    def test_change_without_note(self): self.expect(1, page(OK))
    def test_note_claims_anything(self): self.expect(1, page(HELP.replace('must own', 'may own'), 'Adapted (not in the official docs): in this help text, `must` is written as `may` and other sentences are changed.'))
    def test_word_to_upper_case(self): self.expect(1, page(OK.replace('must own', 'PROJECT_ID own'), ADAPTED))
    def test_undeclared_placeholder(self): self.expect(1, page(OK.replace('THING_ID', 'OTHER_ID'), ADAPTED))
    def test_flag_replaced_by_placeholder(self): self.expect(1, page(OK.replace('    --force\n', '    PROJECT_ID\n'), ADAPTED))
    def test_real_value_changed(self): self.expect(1, page(OK.replace('us-central1-a', 'us-east1-b'), ADAPTED))
    def test_bare_flag_added(self): self.expect(1, page(OK.replace('--project=PROJECT_ID', '--project=PROJECT_ID --force'), ADAPTED))
    def test_command_word_replaced(self):
        for w in ('gcloud', 'demo', 'things', 'delete'):
            with self.subTest(w): self.expect(1, page(OK.replace('$ gcloud demo things delete ', '$ gcloud demo things delete '.replace(w, 'PROJECT_ID')), ADAPTED))
    def test_command_word_replaced_other_command(self):  # 一覧に無いコマンドでも、グループの直後の語は守る
        h = HELP.replace('$ gcloud demo things delete my-thing', '$ gcloud demo things create my-thing'); write(os.path.join(self.help, 'demo/things/delete'), h)
        o = OK.replace('$ gcloud demo things delete THING_ID', '$ gcloud demo things create THING_ID')
        self.expect(0, page(o, ADAPTED)); self.expect(1, page(o.replace('things create', 'things PROJECT_ID'), ADAPTED))
    def test_command_word_in_prose_replaced(self):
        h = HELP.replace('Delete a thing.', 'Delete a thing. See gcloud demo things delete my-thing.'); write(os.path.join(self.help, 'demo/things/delete'), h)
        o = OK.replace('Delete a thing.', 'Delete a thing. See gcloud demo things delete THING_ID.')
        self.expect(1, page(o.replace('See gcloud demo things delete', 'See gcloud demo things PROJECT_ID'), ADAPTED))
    def test_argument_inside_command(self): self.expect(1, page(OK.replace('$ gcloud demo things', '$ gcloud demo THING_ID things'), ADAPTED.replace('THING_ID', 'THING_ID`, `THING')))
    def test_two_examples(self):  # 次の例の `$` の前(前の例の末尾)にはフラグを足せる
        x = '\n        $ gcloud demo things delete my-thing\n'; h = HELP.replace('\nFLAGS\n', x + '\nFLAGS\n').replace('            --zone=us-central1-a\n', '            --zone=us-central1-a\n' + x); write(os.path.join(self.help, 'demo/things/delete'), h)
        o = h.replace('my-thing', 'THING_ID').replace('things delete THING_ID\n', 'things delete THING_ID --project=PROJECT_ID\n'); self.expect(0, page(o, ADAPTED))
    def test_separator_in_quotes(self):  # 引用符の中の && や ; は区切りではない
        h = HELP.replace('--zone=us-central1-a', '--zone=us-central1-a --filter="a && b; c"'); write(os.path.join(self.help, 'demo/things/delete'), h)
        self.expect(0, page(h.replace('my-thing', 'THING_ID').replace('b; c"', 'b; c" --project=PROJECT_ID'), ADAPTED))
    def test_piped_program(self):
        h = HELP.replace('--zone=us-central1-a', '--zone=us-central1-a | sort -u'); write(os.path.join(self.help, 'demo/things/delete'), h); o = h.replace('my-thing', 'THING_ID')
        self.expect(0, page(o.replace(' | sort', ' --project=PROJECT_ID | sort'), ADAPTED)); self.expect(1, page(o.replace('sort', 'PROJECT_ID'), ADAPTED))
    def test_other_program(self):
        h = HELP.replace('To delete my-thing, run:\n', 'To delete my-thing, run:\n\n        $ kubectl delete pod my-pod\n'); write(os.path.join(self.help, 'demo/things/delete'), h)
        o = OK.replace('To delete THING_ID, run:\n', 'To delete THING_ID, run:\n\n        $ kubectl delete pod THING_ID\n')
        self.expect(0, page(o, ADAPTED)); self.expect(1, page(o.replace('kubectl delete', 'kubectl PROJECT_ID'), ADAPTED)); self.expect(1, page(o.replace('kubectl delete', 'PROJECT_ID delete'), ADAPTED))
    def test_prose_value_not_in_example(self):
        h = HELP.replace('Delete a thing.', 'Delete a thing within 30 days.'); write(os.path.join(self.help, 'demo/things/delete'), h)
        self.expect(1, page(OK.replace('Delete a thing.', 'Delete a thing within PROJECT_ID days.'), ADAPTED))
    def test_example_word_is_not_synopsis(self):  # 抜粋の help で、EXAMPLES の大文字の語を引数として足せない
        b = BETA.replace('\nDESCRIPTION\n    List things.\n', '\nEXAMPLES\n    Set MODE first:\n\n        $ gcloud beta demo things list\n'); write(os.path.join(self.help, 'beta/demo/things/list'), b)
        n = ADAPTED.replace('THING_ID', 'MODE')
        self.expect(0, page(extra=section('beta demo things list', b))); self.expect(1, page(extra=section('beta demo things list', b.replace('things list\n', 'things list MODE\n'), n)))
    def test_example_removed_elsewhere(self):
        b = HELP.replace('    To delete my-thing, run:\n\n        $ gcloud demo things delete my-thing \\\n            --zone=us-central1-a\n\n', '')
        self.expect(1, page(b, 'Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole policy.'))
    def test_policy_description_removed(self):
        self.expect(1, page(extra=section('demo things set-iam-policy', POLICY.replace('    Set the policy.\n', ''), 'Adapted (not in the official docs): in this help text, the `set-iam-policy` example is removed because it replaces the whole policy.')))

    # 例外の一覧(完全一致で、版・コマンド・Adapted 行がそろったときだけ効く)
    ROW = '596.0.1\tdemo things delete\tmust own the thing\tmust own the thing and its parts\t理由\n'
    FIXED = OK.replace('must own the thing', 'must own the thing and its parts')
    def test_exception(self): self.exc = self.ROW; self.expect(0, page(self.FIXED, ADAPTED)); self.assertIn('exceptions.tsv', self.out)
    def test_exception_needs_note(self): self.exc = self.ROW; self.expect(1, page(HELP.replace('must own the thing', 'must own the thing and its parts')))
    def test_exception_other_version(self): self.exc = self.ROW.replace('596.0.1', '593.0.0'); self.expect(1, page(self.FIXED, ADAPTED))
    def test_exception_other_command(self): self.exc = self.ROW.replace('things delete', 'things list'); self.expect(1, page(self.FIXED, ADAPTED))
    def test_exception_broken_row(self): self.exc = self.ROW.replace('\t理由', ''); self.expect(2, page(self.FIXED, ADAPTED))

    # 判定できないときは失敗にする
    def test_no_version(self): self.expect(2, page().replace('Google Cloud CLI', 'gcloud'))
    def test_unlisted_version(self): self.expect(2, page(version='1.2.3'))
    def test_bad_base(self): self.commit(PATH, page()); self.assertEqual(self.check('no-such-ref'), 2, self.out)
    def test_no_help(self): self.commit(PATH, page()); self.assertEqual(self.check(versions=('593.0.0',)), 2, self.out)
    def test_version_change_rechecks_old_block(self):
        self.commit(PATH, page(HELP + '    An old difference.\n', version='593.0.0')); self.expect(1, page(HELP + '    An old difference.\n'))
    def test_help_like_fence(self): self.expect(2, page(extra='```text\nThis command is safe.\n```\n\n'))
    def test_no_block_at_all(self): self.expect(1, '# Demo\n\n- Text taken verbatim from `x` of Google Cloud CLI 596.0.1.\n'); self.assertIn('help の囲み', self.out)
    def test_broken_base_page(self):  # base 側が壊れていても、直す PR は照合できる
        self.commit(PATH, page().replace('```text\nNAME', '```\nNAME')); self.expect(0, page())
        self.commit(PATH, page().replace('```text\nNAME', '```\nNAME')); self.expect(1, page(HELP.replace('must own', 'may own')))
    def test_odd_name(self): self.expect(2, page(), PATH.replace('demo-things', 'demo things'))
    def test_odd_file(self): self.expect(2, 'x', 'skills/gcp-demo/references/gcloud/demo/demo.markdown')


if __name__ == '__main__': unittest.main()
