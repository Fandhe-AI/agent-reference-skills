// 読み込む入力の大きさの上限（バイト数と件数）。import に副作用は無い。
// - 超える入力は読む前（stat・SQL の長さ）か読みながら止め、呼び出し側が失敗か件数にする。黙って飛ばさない
// - 値は、数十 MB になる実在のログを読めるまま、メモリを使い切る入力だけを止める大きさにする
// 超えたときの扱い: ../../references/extract-decisions.md と ../../references/measure-questions.md
const MiB = 1024 * 1024

export const LIMITS = Object.freeze({
  // ログの 1 行。1 回の読み取りで丸ごと持つ。貼り付けた画像などで 1 行が数 MB になる。
  lineBytes: 64 * MiB,
  // 圧縮ログ（.zst）の展開後の総量。小さいファイルが際限なく展開されるのを止める。
  zstdBytes: 1024 * MiB,
  // Codex のログ 1 ファイルで回答を待つ質問の呼び出しの件数と、持つ内容（呼び出し id・引数・作業場所）の合計。
  // 質問は 1 セッション数百件・1 件数 KB で、待つのは未回答の分だけ。
  // 解析後のメモリは入力の 30 倍近くになり得る（深い入れ子の配列）ので、合計は 100 MB 台前半で収まる大きさにする。
  pendingCalls: 10_000,
  pendingBytes: 4 * MiB,
  // records.jsonl・candidates.jsonl・state.json の各ファイル。候補は 1 件が数 KB で、数万件入る。
  storeBytes: 64 * MiB,
  // memory 1 件。本来は数 KB の覚え書き。
  memoryBytes: MiB,
  // DB の 1 つの値、質問を含む行の数、その合計。並べ替えのために合計をメモリへ持つ。
  dbValueBytes: 64 * MiB,
  dbRows: 200_000,
  dbBytes: 512 * MiB,
  // 計測が全ログにわたって持つ件数（質問文・回答と回答のキー・本文末尾の message）。1 ファイル数百件の実測で、数千ファイル分。
  measureEntries: 5_000_000,
})

/** 入力が上限を超えた。文にパスと値を入れない。 */
export class OversizeError extends Error {}
