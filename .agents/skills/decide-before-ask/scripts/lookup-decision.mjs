#!/usr/bin/env node
// 判断記録を 1 件引く読み取り専用の CLI。symlink 経由でも動くよう main 判定を置かない。
// - 使い方: lookup-decision.mjs --category <類型> --repo <owner/repo>
// - 標準出力: JSON 1 行（result は found / none / conflict / always-ask。operation と elapsedMs を含む）
// - 終了コード: 0 成功 / 2 引数・環境変数の誤り / 3 記録の破損・読み取り失敗・秘密情報の検出・想定外の失敗
// 契約の詳細: ../references/record-format.md
import { parseArgs } from 'node:util'
import {
  ALWAYS_ASK_CATEGORIES, CATEGORIES, RecordError, UsageError,
  isRepo, loadRecords, resolveHome, selectDecision,
} from './lib/decision-records.mjs'
import { mask } from './lib/mask.mjs'
import { startOperation } from './lib/report.mjs'

const USAGE = '使い方: lookup-decision.mjs --category <類型> --repo <owner/repo>'

function readArgs(argv) {
  let values
  try {
    const option = { type: 'string', multiple: true }
    ;({ values } = parseArgs({ args: argv, options: { category: option, repo: option }, strict: true }))
  } catch {
    throw new UsageError(USAGE)
  }
  if (values.category?.length !== 1 || values.repo?.length !== 1) throw new UsageError(USAGE)
  const [category] = values.category
  const [repo] = values.repo
  if (!CATEGORIES.includes(category)) throw new UsageError(`未知の類型。指定できる値: ${CATEGORIES.join(', ')}`)
  if (!isRepo(repo)) throw new UsageError('--repo は owner/repo の形式で指定する')
  return { category, repo }
}

function lookup(argv, env) {
  const { category, repo } = readArgs(argv)
  // 記録を読む前に返すので、記録の有無や破損に左右されない。
  if (ALWAYS_ASK_CATEGORIES.includes(category)) return { result: 'always-ask', category }
  const found = selectDecision(loadRecords(resolveHome(env)), { category, repo, now: new Date() })
  if (found.result !== 'found') return found
  // 秘密情報とみなす記録は出さずに失敗にする（呼び出し側は利用者に聞く）。
  const masked = mask(found.decision)
  if (masked.secret) throw new RecordError('records.jsonl の該当する記録に秘密情報とみなす値がある')
  return { ...found, decision: masked.text }
}

const operation = startOperation('lookup')

try {
  operation.success(lookup(process.argv.slice(2), process.env))
} catch (error) {
  // 想定外の例外文はパスや入力の一部を含み得るため出さない。
  const known = error instanceof UsageError || error instanceof RecordError
  operation.failure(known ? error.message : '想定外の失敗')
  process.exitCode = error instanceof UsageError ? 2 : 3
}
