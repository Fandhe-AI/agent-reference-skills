---
source: https://www.electronjs.org/docs/latest/
---

# Introduction (What is Electron)

Electron is a framework for building desktop applications using JavaScript, HTML, and CSS. By embedding Chromium and Node.js into its binary, Electron allows you to maintain one JavaScript codebase and create cross-platform apps that work on Windows, macOS, and Linux, with no native development experience required.

## Signature / Usage

```sh
# Run an Electron app from the current directory (see installation.md)
npx electron .
```

## Notes

- Start with the official tutorial (end-to-end guide to creating and publishing a first Electron app); examples and API documentation are good places to browse afterwards.
- Electron Fiddle is a sandbox app written with Electron and supported by Electron's maintainers, recommended as a learning tool to experiment with Electron's APIs or prototype features. Tutorial code blocks frequently show an "Open in Fiddle" button that opens a `fiddle.electronjs.org` link.
- Documentation categories: Tutorial, Processes in Electron, Best Practices, Examples, Development, Distribution, Testing And Debugging, References, Contributing.
- Suspected bugs in the `electron` package should be checked against the GitHub issue tracker (`https://github.com/electron/electron/issues`) before filing a new issue.
- This skill documents Electron v45.7.0 (docs pages unchanged since v45.3.2 keep their v45.3.2 text).

## Related

- [Why Electron](./why-electron.md)
- [Process Model](./process-model.md)
- [Installation](./installation.md)
