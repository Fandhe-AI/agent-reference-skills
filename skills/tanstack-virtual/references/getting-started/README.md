# Getting Started

`react-flow` のノード仮想化・Android Compose `LazyColumn`・WinUI `ListView` の仮想化とは別物（DOM リスト向けヘッドレス仮想化）。

| Name | Description | Path |
|------|-------------|------|
| Introduction | Headless list virtualization concept, `Virtualizer`, basic React example | [introduction.md](./introduction.md) |
| Installation | Per-framework npm install commands | [installation.md](./installation.md) |
| React Virtual | `useVirtualizer` / `useWindowVirtualizer` hooks and their options | [react-virtual.md](./react-virtual.md) |
| Text Measurement with Pretext | Text-height estimation via `@chenglou/pretext` for text-heavy rows | [pretext.md](./pretext.md) |
| Chat Virtualization Guide | End-anchored chat/log list pattern (`anchorTo`, `followOnAppend`, `scrollToEnd`) | [chat.md](./chat.md) |
| Testing | Viewport size in jsdom / happy-dom (`observeElementRect`, element size mocks) | [testing.md](./testing.md) |
