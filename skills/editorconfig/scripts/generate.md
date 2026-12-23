# Generate

設定ファイルの生成。

## Signature / Usage

### editorconfig-checker 初期設定ファイルの生成

```sh
editorconfig-checker -init
```

プロジェクトルートに `.editorconfig-checker.json` を生成する。

## Notes

- Based on the editorconfig-checker v4.1.0 README, fetched 2026-12-23. `-init` creates a configuration; if a `-config` path is given it is created there.
- Source: https://github.com/editorconfig-checker/editorconfig-checker/blob/v4.1.0/README.md (fetched 2026-12-23)

## Related

- [validate](./validate.md) — Validating with editorconfig-checker
