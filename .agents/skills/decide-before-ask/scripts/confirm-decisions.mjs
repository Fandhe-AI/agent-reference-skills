#!/usr/bin/env node
// 判断の候補を一覧・有効化・見送りし、有効な記録を撤回する CLI。symlink 経由でも動くよう main 判定を置かない。
// - 使い方: confirm-decisions.mjs list | apply --ids <id,...> [--scope <範囲>] [--expires <日時>] [--decision <判断文>] | reject --ids <id,...> | revoke --ids <id,...>
// - apply と revoke は records.jsonl だけ、reject は candidates.jsonl だけを書く
// - 人が返答したかは確かめられない。呼び出しの規則は参照先
// - 標準出力: JSON 1 行（operation と elapsedMs を含む）。標準エラーに値・パス・例外文を出さない
// - 終了コード: 0 成功 / 2 引数・環境変数の誤り / 3 それ以外の失敗
// 契約の詳細: ../references/record-format.md
import { parseArgs } from 'node:util'
import { StoreError, loadCandidates, saveCandidates, saveRecords, withLock } from './lib/candidate-store.mjs'
import { MAX_TEXT, cleanText } from './lib/candidates.mjs'
import { RejectedError, applyCandidates, listCandidates, rejectCandidates, revokeRecords } from './lib/confirm.mjs'
import { RecordError, UsageError, isScope, isTime, loadRecords, resolveHome } from './lib/decision-records.mjs'
import { mask } from './lib/mask.mjs'
import { startOperation } from './lib/report.mjs'

const USAGE = '使い方: confirm-decisions.mjs list | apply --ids <id,...> [--scope <範囲>] [--expires <UTC の日時>] [--decision <判断文>] | reject --ids <id,...> | revoke --ids <id,...>'
const OPTIONS = { list: [], apply: ['ids', 'scope', 'expires', 'decision'], reject: ['ids'], revoke: ['ids'] }

// 利用者が指定した判断文。記録へ書く前に、抽出と同じ整形とマスクを通す。
function readDecision(value) {
  const result = mask(cleanText(value))
  if (result.secret) throw new UsageError('--decision に秘密情報とみなす値がある')
  const length = Array.from(result.text).length
  if (length === 0 || length > MAX_TEXT) throw new UsageError(`--decision は 1〜${MAX_TEXT} 文字で指定する`)
  return result.text
}

function readArgs([command, ...rest]) {
  if (!Object.hasOwn(OPTIONS, command ?? '')) throw new UsageError(USAGE)
  let values
  try {
    const options = Object.fromEntries(OPTIONS[command].map((name) => [name, { type: 'string', multiple: true }]))
    ;({ values } = parseArgs({ args: rest, options, strict: true }))
  } catch {
    throw new UsageError(USAGE)
  }
  if (Object.values(values).some((list) => list.length !== 1)) throw new UsageError('同じ引数は 1 回だけ指定する')
  if (command === 'list') return { command }

  const ids = values.ids?.[0].split(',')
  if (!ids || ids.includes('') || new Set(ids).size !== ids.length) {
    throw new UsageError('--ids は id を重複なくカンマ区切りで指定する')
  }
  const scope = values.scope?.[0]
  if (scope !== undefined && !isScope(scope)) {
    throw new UsageError('--scope は global / org:<owner> / repo:<owner/repo> で指定する')
  }
  const expires = values.expires?.[0]
  if (expires !== undefined && !isTime(expires)) throw new UsageError('--expires は YYYY-MM-DDTHH:MM:SSZ の UTC で指定する')
  const decision = values.decision === undefined ? undefined : readDecision(values.decision[0])
  if (decision !== undefined && ids.length !== 1) throw new UsageError('--decision は候補を 1 件だけ指定して使う')
  return { command, ids, scope, expires, decision }
}

function confirm(argv, env) {
  const { command, ids, scope, expires, decision } = readArgs(argv)
  const home = resolveHome(env)
  if (command === 'list') return listCandidates(loadCandidates(home).rows, loadRecords(home), new Date())

  return withLock(home, () => {
    if (command === 'revoke') {
      saveRecords(home, revokeRecords(loadRecords(home), ids))
      return { result: 'revoked', ids }
    }
    const { lines, rows } = loadCandidates(home)
    const records = loadRecords(home)
    if (command === 'apply') {
      const applied = applyCandidates(rows, records, ids, { scope, expires, decision, now: new Date() })
      saveRecords(home, applied.records)
      return { result: 'applied', ids, superseded: applied.superseded }
    }
    // rows の位置は lines の位置と一致する。
    for (const at of rejectCandidates(rows, records, ids)) {
      lines[at] = JSON.stringify({ ...rows[at], status: 'rejected' })
    }
    saveCandidates(home, lines)
    return { result: 'rejected', ids }
  })
}

// 未知の副命令は、入力の値を操作名へ写さない。
const command = process.argv[2] ?? ''
const operation = startOperation(Object.hasOwn(OPTIONS, command) ? `confirm.${command}` : 'confirm')

try {
  operation.success(confirm(process.argv.slice(2), process.env))
} catch (error) {
  // 想定外の例外文はパスや入力の一部を含み得るため出さない。
  const known = [UsageError, RecordError, StoreError, RejectedError].some((type) => error instanceof type)
  operation.failure(known ? error.message : '想定外の失敗')
  process.exitCode = error instanceof UsageError ? 2 : 3
}
