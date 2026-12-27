// CLI の出力へ操作名と所要時間を足す。import に副作用は無い。
// - operation は呼び出し側が固定の名前から渡す。引数の値を写さない

/** 呼んだ時点から所要時間を計る。
 * - success: result の欄に operation と elapsedMs を足して、標準出力へ 1 行で書く
 * - failure: message の固定の文の行と、失敗を表す JSON の行を、標準エラーへ書く */
export function startOperation(operation) {
  const started = performance.now()
  const elapsedMs = () => Math.max(0, Math.round(performance.now() - started))
  return {
    success(result) {
      process.stdout.write(`${JSON.stringify({ ...result, operation, elapsedMs: elapsedMs() })}\n`)
    },
    failure(message) {
      const report = JSON.stringify({ operation, ok: false, elapsedMs: elapsedMs() })
      process.stderr.write(`エラー: ${message}\n${report}\n`)
    },
  }
}
