// 作業ディレクトリから、由来の GitHub リポジトリを引く。import に副作用は無い。
// - remote の URL は認証情報を含み得るため、owner/repo 以外は返さず、出力もしない
import { execFileSync } from 'node:child_process'
import { statSync } from 'node:fs'
import { isAbsolute } from 'node:path'
import { isRepo } from './decision-records.mjs'

export const UNKNOWN_SCOPE = 'unknown'

/** `git` を実行できるか。実行できないと全件が `unknown` になるため、呼び出し元が先に確かめる。 */
export function hasGit() {
  try {
    execFileSync('git', ['--version'], { stdio: 'ignore', timeout: 5000 })
    return true
  } catch {
    return false
  }
}

const GITHUB_URLS = [
  /^git@github\.com:([^/]+)\/([^/]+?)(?:\.git)?\/?$/,
  /^ssh:\/\/(?:[^/@]*@)?github\.com(?::\d{1,5})?\/([^/]+)\/([^/]+?)(?:\.git)?\/?$/,
  /^https:\/\/(?:[^/@]*@)?github\.com(?::\d{1,5})?\/([^/]+)\/([^/]+?)(?:\.git)?\/?$/,
]

/** `github.com` の SSH / HTTPS の URL から `repo:<owner/repo>` を返す。それ以外は `unknown`。 */
export function scopeFromUrl(url) {
  for (const pattern of GITHUB_URLS) {
    const match = pattern.exec(url)
    if (!match) continue
    const repo = `${match[1]}/${match[2]}`
    return isRepo(repo) ? `repo:${repo}` : UNKNOWN_SCOPE
  }
  return UNKNOWN_SCOPE
}

function lookup(cwd) {
  try {
    if (!isAbsolute(cwd) || !statSync(cwd).isDirectory()) return UNKNOWN_SCOPE
    // 呼び出し元の GIT_DIR などが別のリポジトリを指さないようにする。
    const env = Object.fromEntries(Object.entries(process.env).filter(([name]) => !name.startsWith('GIT_')))
    const url = execFileSync('git', ['-C', cwd, 'config', '--local', '--get', 'remote.origin.url'], {
      env, encoding: 'utf8', stdio: ['ignore', 'pipe', 'ignore'], timeout: 5000,
    })
    return scopeFromUrl(url.replace(/\r?\n$/, ''))
  } catch {
    return UNKNOWN_SCOPE
  }
}

/** `cwd` ごとに結果を覚える解決関数を返す。失敗はすべて `unknown`。 */
export function createScopeResolver() {
  const cache = new Map()
  return (cwd) => {
    if (typeof cwd !== 'string') return UNKNOWN_SCOPE
    if (!cache.has(cwd)) cache.set(cwd, lookup(cwd))
    return cache.get(cwd)
  }
}
