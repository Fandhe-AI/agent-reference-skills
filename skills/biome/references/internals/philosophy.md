# 開発哲学

## プロジェクト管理

- 明確な期待値の設定と透明な意思決定
- GitHub Discussions・Discord での公開チャネル活用
- 重要な決定を事前に周知（サプライズを避ける）

## 技術的原則

- **エラーメッセージの充実**: 可能な限り修正のヒントを提示。具体的で一意なメッセージ
- **API の最適化**: オプション・フラグの必要性を常に問い直し、シンプルさを追求
- **可読性と包括性**: 専門用語を避け、初心者から専門家まで理解できる表現
- **包容的な表現**: ジェンダーニュートラルな代名詞、差別的でない用語を使用
- **汎用的な設計**: ターミナルだけでなく IDE・ブラウザ等、様々な環境での表示を想定
- **Do not make terminal output ambiguous**: do not rely on color alone; combine formatting, symbols, and whitespace so the output is understandable even with all ANSI codes removed
- **Name commands and flags without abbreviating**: avoid unnecessary and confusing abbreviations
- **Reduce jargon**: for example, use "character" rather than "token" in parser errors

## Notes

- The 2.6 official page positions this page as "the principles the team and contributors follow in running the project and designing features", and separates the user-facing design principles into Design principles in `introduction/why-biome.md`. The list is not exhaustive
- Source: https://biomejs.dev/internals/philosophy/ (website commit 7e55b3de, 2.6.10, retrieved 2026-12-10)
