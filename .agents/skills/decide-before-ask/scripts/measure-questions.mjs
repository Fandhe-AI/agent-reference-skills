#!/usr/bin/env node
// Claude Code のセッションログから質問数を集計する読み取り専用の CLI。symlink 経由でも動くよう main 判定を置かない。
// - 使い方: measure-questions.mjs [--root <dir>]... [--since <日時>] [--until <日時>]
// - 標準出力: 集計と operation・elapsedMs だけの JSON 1 行。質問・回答・本文・パス・例外文は出さない
// - 終了コード: 0 成功 / 2 引数の誤り / 3 root の読み取り失敗・持つ件数の上限超え・想定外の失敗
// 数え方と出力の詳細: ../references/measure-questions.md
import { createHash } from 'node:crypto'
import { parseArgs } from 'node:util'
import { UsageError, isTime } from './lib/decision-records.mjs'
import { LIMITS, OversizeError } from './lib/limits.mjs'
import { defaultRoots, listLogFiles, mapLimit, preferOrigin, readEvents } from './lib/log-sources.mjs'
import { startOperation } from './lib/report.mjs'

const USAGE = '使い方: measure-questions.mjs [--root <dir>]... [--since <日時>] [--until <日時>]'
const CONCURRENCY = 4
// 対象は末尾 200 文字まで。量指定子にも上限を付ける。
const ENDS_WITH_QUESTION = /(?:[?？]|か。)[)\]）］」』】〉》*_`~"'”’ \t\u3000]{0,8}$/

function readTime(values) {
  if (values === undefined) return null
  if (values.length !== 1) throw new UsageError(USAGE)
  const value = /^\d{4}-\d{2}-\d{2}$/.test(values[0]) ? `${values[0]}T00:00:00Z` : values[0]
  if (!isTime(value)) throw new UsageError('日時は YYYY-MM-DD か YYYY-MM-DDTHH:MM:SSZ（UTC）で指定する')
  return value
}

function readArgs(argv) {
  let values
  try {
    const option = { type: 'string', multiple: true }
    ;({ values } = parseArgs({ args: argv, options: { root: option, since: option, until: option }, strict: true }))
  } catch {
    throw new UsageError(USAGE)
  }
  const since = readTime(values.since)
  const until = readTime(values.until)
  if (since && until && Date.parse(since) >= Date.parse(until)) throw new UsageError('--since は --until より前を指定する')
  return { roots: values.root ?? defaultRoots(), since, until }
}

const endsWithQuestion = (text) => {
  const trimmed = text.trimEnd()
  return ENDS_WITH_QUESTION.test(trimmed.slice(trimmed.lastIndexOf('\n') + 1).slice(-200))
}

// 質問文・回答のキー・id は長さが入力しだいなので、固定長にして持つ。
const digest = (text) => createHash('sha256').update(text).digest('base64')

// 持つ件数をファイルをまたいで数える。超えた分を切ると集計が変わるので、失敗にする。
function createHolder(max) {
  let held = 0
  return (count) => {
    held += count
    if (held > max) throw new OversizeError('集計で持つ件数が上限を超えた。--root で読むログを減らす')
  }
}

// 本文は持ち続けず、message ごとに末尾が疑問かどうかへ畳む。
function keepLatest(finals, messageId, value) {
  if (!finals.has(messageId) || value.at >= finals.get(messageId).at) finals.set(messageId, value)
}

// 集計に使う値だけを持つ。読み取りの途中で失敗したファイルは null（途中までの結果を使わない）。
async function summarize(file, hold) {
  // 他のファイルで上限を超えていれば、開かずに失敗する。
  hold(0)
  const summary = { questions: [], answers: [], finals: new Map(), unknown: {} }
  try {
    for await (const event of readEvents(file)) {
      if (event.type === 'question') {
        const { id, at, skill, questions } = event
        hold(questions.length)
        summary.questions.push({ id: digest(id), at, skill, questions: questions.map(digest) })
      } else if (event.type === 'answer') {
        // 拒否と空の回答は、どの質問も回答済みにしない。
        const { id, answers } = event
        if (answers === null || answers?.length === 0) continue
        hold(1 + (answers?.length ?? 0))
        summary.answers.push({ id: digest(id), answers: answers?.map(digest) })
      } else if (event.type === 'unknown') {
        summary.unknown[event.reason] = (summary.unknown[event.reason] ?? 0) + 1
      } else {
        const id = digest(event.messageId)
        if (!summary.finals.has(id)) hold(1)
        keepLatest(summary.finals, id, { at: event.at, asks: endsWithQuestion(event.text) })
      }
    }
  } catch (error) {
    if (error instanceof OversizeError) throw error
    return null
  }
  return summary
}

function merge(summaries) {
  const questions = new Map()
  const finals = new Map()
  const unknownLines = { json: 0, shape: 0, question: 0, answer: 0, timestamp: 0, oversize: 0 }
  for (const summary of summaries) {
    for (const question of summary.questions) {
      const first = questions.get(question.id)
      if (first) first.skill = preferOrigin(first.skill, question.skill)
      else questions.set(question.id, { ...question, answered: new Set() })
    }
    for (const [messageId, value] of summary.finals) keepLatest(finals, messageId, value)
    for (const [reason, count] of Object.entries(summary.unknown)) unknownLines[reason] += count
  }
  // 回答は質問と別のファイルにあり得るので、質問を出そろえてから対応づける。
  for (const summary of summaries) {
    for (const { id, answers } of summary.answers) {
      const question = questions.get(id)
      if (!question) continue
      if (answers === undefined) unknownLines.answer++
      else for (const key of answers) question.answered.add(key)
    }
  }
  return { questions: [...questions.values()], finals: [...finals.values()], unknownLines }
}

function countQuestions(questions) {
  const origin = { skill: 0, spontaneous: 0, unknown: 0 }
  const bySkill = new Map()
  let total = 0
  let answered = 0
  for (const question of questions) {
    const count = question.questions.length
    total += count
    answered += question.questions.filter((text) => question.answered.has(text)).length
    const { origin: kind, name } = question.skill
    origin[kind] += count
    if (name === null) continue
    const entry = bySkill.get(name) ?? { derived: 0, uncertain: 0 }
    entry[kind === 'skill' ? 'derived' : 'uncertain'] += count
    bySkill.set(name, entry)
  }
  const sorted = Object.fromEntries([...bySkill].sort(([a], [b]) => (a < b ? -1 : 1)))
  return { calls: questions.length, total, answered, unanswered: total - answered, origin, bySkill: sorted }
}

async function measure(argv) {
  const { roots, since, until } = readArgs(argv)
  const { files, unreadable } = await listLogFiles(roots)
  const hold = createHolder(LIMITS.measureEntries)
  const results = await mapLimit(files, CONCURRENCY, (file) => summarize(file, hold))
  const summaries = results.filter(Boolean)
  const { questions, finals, unknownLines } = merge(summaries)
  const from = since ? Date.parse(since) : -Infinity
  const to = until ? Date.parse(until) : Infinity
  const inPeriod = ({ at }) => at >= from && at < to
  return {
    period: { since, until },
    files: { read: summaries.length, unreadable: unreadable + results.length - summaries.length },
    questions: countQuestions(questions.filter(inPeriod)),
    textQuestions: { approximate: true, note: '正規表現による概数', count: finals.filter((f) => inPeriod(f) && f.asks).length },
    unknownLines,
  }
}

const operation = startOperation('measure')

try {
  operation.success(await measure(process.argv.slice(2)))
} catch (error) {
  // 例外文はパスやログの断片を含み得るため、固定の文だけを出す。
  const usage = error instanceof UsageError
  const known = usage || error instanceof OversizeError
  operation.failure(known ? error.message : 'ログを読めないか、想定外の失敗')
  process.exitCode = usage ? 2 : 3
}
