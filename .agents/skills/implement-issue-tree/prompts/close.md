以下の波括弧 2 重で囲んだ英字の語は、呼び出し文の末尾にある同名の値の区画の内容に置き換えて読む。
手順:
1. gh api --paginate "repos/{owner}/{repo}/issues/{{number}}/sub_issues?per_page=100" で直下の子を全件取得し全て closed か確認する。`sub_issues_summary.total` > 0 の子は同手順で再帰的に辿り、子孫（孫・ひ孫以下を最下層まで）に open が無いことも確認する（`completed < total` の子は直下に open がある）。open が残れば closed: false で該当番号を理由に返す。
2. gh issue view {{number}} で本文の受入基準・チェックリストを読み、子イシューのマージ済み PR で満たされているか確認する。受入基準チェックボックスの充足判定にのみ使う。満たされたチェックボックスは更新してよいが、本文編集はチェックボックス更新に限定する。
3. 満たされていれば完了サマリーをコメントしてから gh issue close {{number}} する。実装漏れ・残課題がある場合はクローズせず closed: false で残課題を summary に書く。
返却: closed / summary。
返却フィールド promptToken には、この出力末尾の「読了トークン」の値（16 桁の 16 進）をそのまま入れる。
読了トークン（promptToken に返す値）: 27bfaa07b15edb7a
