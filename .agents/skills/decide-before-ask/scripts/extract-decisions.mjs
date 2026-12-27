#!/usr/bin/env node
// Claude Code のログと memory、Codex のログ、OpenCode の DB から判断の候補を作る CLI。symlink 経由でも動くよう main 判定を置かない。
// - 使い方: extract-decisions.mjs [--root <dir>]... [--codex-root <dir>]... [--opencode-db <file>]...
//   [--limit-files <N>]
// - 書くのは置き場の candidates.jsonl と state.json だけ。有効な記録は作らない
// - 標準出力: 件数と operation・elapsedMs だけの JSON 1 行。文・パス・例外文は出さない
// - 終了コード: 0 成功 / 2 引数・環境変数の誤り / 3 それ以外の失敗
// 契約の詳細: ../references/extract-decisions.md
import { statSync } from 'node:fs'
import { parseArgs } from 'node:util'
import { StoreError } from './lib/candidate-store.mjs'
import { codexHome, exists, hasCodexLogDirectory, hasCodexLogs } from './lib/codex-logs.mjs'
import { RecordError, UsageError, resolveHome } from './lib/decision-records.mjs'
import { extract } from './lib/extract.mjs'
import { defaultRoots } from './lib/log-sources.mjs'
import { mask } from './lib/mask.mjs'
import { defaultOpencodeDb } from './lib/opencode-db.mjs'
import { startOperation } from './lib/report.mjs'
import { hasGit } from './lib/repo-scope.mjs'

const USAGE =
  '使い方: extract-decisions.mjs [--root <dir>]... [--codex-root <dir>]... [--opencode-db <file>]... [--limit-files <N>]'

class SourceError extends Error {}

function readArgs(argv) {
  let values
  try {
    const option = { type: 'string', multiple: true }
    const options = { root: option, 'codex-root': option, 'opencode-db': option, 'limit-files': option }
    ;({ values } = parseArgs({ args: argv, options, strict: true }))
  } catch {
    throw new UsageError(USAGE)
  }
  // 空文字はカレントディレクトリを指すことになる。
  for (const name of ['codex-root', 'opencode-db']) {
    if (values[name]?.includes('')) throw new UsageError(`--${name} に空文字は指定できない`)
  }
  const limits = values['limit-files']
  if (limits && (limits.length !== 1 || !/^[1-9]\d{0,8}$/.test(limits[0]))) {
    throw new UsageError('--limit-files は 1 以上の整数を 1 回だけ指定する')
  }
  return {
    roots: values.root,
    codexRoots: values['codex-root'],
    opencodeDbs: values['opencode-db'],
    limit: limits ? Number(limits[0]) : Infinity,
  }
}

// 例外文はパスを含むため、原因を固定文へ置き換える。
function checkCodexHome(check, root) {
  try {
    return check(root)
  } catch {
    throw new SourceError('Codex のホームを確認できない。CODEX_HOME・~/.codex・--codex-root の権限を確認する')
  }
}

// 例外文はパスを含むため、原因を固定文へ置き換える。
function checkOpencodeDb(check, path) {
  try {
    return check(path)
  } catch (error) {
    if (error.code === 'ENOTDIR') return false
    throw new SourceError('OpenCode の DB を確認できない。~/.local/share/opencode か --opencode-db の権限を確認する')
  }
}

const isFile = (path) => statSync(path, { throwIfNoEntry: false })?.isFile() === true

/** 読む場所を決める。明示した場所にログのディレクトリや DB が無ければ失敗にする。
 * - Codex のログか OpenCode の DB があれば、存在しない既定の Claude Code の置き場は飛ばす */
function sources({ roots, codexRoots, opencodeDbs }) {
  if (codexRoots && !codexRoots.every((root) => checkCodexHome(hasCodexLogDirectory, root))) {
    throw new SourceError('--codex-root の下に sessions と archived_sessions のディレクトリが無い')
  }
  if (opencodeDbs && !opencodeDbs.every((path) => checkOpencodeDb(isFile, path))) {
    throw new SourceError('--opencode-db のファイルが無いか、通常ファイルでない')
  }
  const codex = codexRoots ?? [codexHome(process.env)].filter((root) => checkCodexHome(hasCodexLogs, root))
  const opencode = opencodeDbs ?? [defaultOpencodeDb()].filter((path) => checkOpencodeDb(exists, path))
  const claude = roots ?? (codex.length + opencode.length > 0 ? defaultRoots().filter(exists) : defaultRoots())
  return { roots: claude, codexRoots: codex, opencodeDbs: opencode }
}

const operation = startOperation('extract')

try {
  const args = readArgs(process.argv.slice(2))
  if (!hasGit()) {
    operation.failure('git を実行できない。Git をインストールして PATH を通してから再実行する')
    process.exitCode = 3
  } else {
    const summary = await extract({ ...args, ...sources(args), home: resolveHome(process.env), mask })
    operation.success(summary)
  }
} catch (error) {
  // 想定外の例外文はパスやログの断片を含み得るため出さない。
  const known = [UsageError, RecordError, StoreError, SourceError].some((type) => error instanceof type)
  operation.failure(known ? error.message : '抽出に失敗した')
  process.exitCode = error instanceof UsageError ? 2 : 3
}
