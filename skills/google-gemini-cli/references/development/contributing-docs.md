---
source: https://geminicli.com/docs/contributing
---

# Documentation contribution

Process, structure, style and linting rules for contributing to the Gemini CLI documentation in `/docs`.

## Signature / Usage

```bash
npm run preflight
```

Lint and format commands:

```text
npm run lint
```

```text
npm run format
```

```text
npm run lint:fix
```

## Options / Props

| Command | Description |
| --- | --- |
| `npm run lint` | Check for linting issues. |
| `npm run format` | Auto-format markdown files. |
| `npm run lint:fix` | Auto-fix linting issues where possible. |

## Notes

- Values: Clarity (simple and direct language, avoid jargon), Accuracy, Completeness, Examples (practical examples of how to use Gemini CLI).
- Process: fork the repository and create a branch; make changes in `/docs`; preview locally in Markdown rendering; lint and format (the preflight check includes docs linting and formatting); open a pull request.
- Structure: `sidebar.json` (https://github.com/google-gemini/gemini-cli/blob/main/docs/sidebar.json) is the table of contents. Create the markdown file in the appropriate directory under `/docs`, add an entry to `sidebar.json` in the relevant section, and use relative paths for internal links that point to existing files.
- Style guide: Google Developer Documentation Style Guide (https://developers.google.com/style). Key points: sentence case for headings; second person ("you"); present tense; short focused paragraphs; code blocks with language tags; practical examples whenever possible.
- Linting uses `prettier`; the `npm run preflight` command checks for linting issues.
- Before you submit: run `npm run preflight`, review for clarity and accuracy, check that links work, ensure code examples are tested and functional, and sign the CLA if you have not already.
- Need help: check the FAQ (https://geminicli.com/docs/resources/faq), review existing docs, open an issue, or reach out to the maintainers.
- Source: https://geminicli.com/docs/contributing (v0.72.1, retrieved 2026-12-07)

## Related

- [Contribution guide: process and pull requests](./contributing-guide.md)
- [Development setup and workflow](./contributing-dev-setup.md)
