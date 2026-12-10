# Getting Started

Ergogen is a tool for designing ergonomic keyboards via YAML configuration files. It generates PCB layouts, case outlines, and related artifacts from a single config.

## Recommended Workflow

1. Watch the introductory talk by Dénes Bán (May 2022, before v4, so some config syntax has changed; the principles still apply).
2. Read the docs, starting with the config overview.
3. Try a web-based deployment: the main release `https://ergogen.xyz`, or the experimental (dev) release `https://ergogen.ceoloide.com/` to preview in-development features.
4. Search the `#ergogen` topic on GitHub to look at (and reverse engineer) real-life configs.
5. Ask questions on Discord (`http://discord.ergogen.xyz`) if you get stuck.

```text
https://ergogen.xyz            # main release
https://ergogen.ceoloide.com/  # experimental (dev) release
```

## Notes

- The CLI is optional: use it only to A) use custom modifications or B) contribute code.
- Input files are written in YAML (JSON, JavaScript, KLE exports and bundles are also accepted; see `references/formats/file-formats.md`).
- Source: https://docs.ergogen.xyz/ (ergogen-docs commit `00c7367`, fetched 2026-12-10)
- Snippet taken from https://docs.ergogen.xyz/ (the two web deployment URLs listed in the page).

## Related

- [Usage](./usage.md)
- [Next Steps](./next-steps.md)
