# block-kit

| Name | Description | Path |
| --- | --- | --- |
| Actions block | Row of interactive elements (buttons, select menus, date pickers and so on) for messages, modals and Home tabs | [actions-block.md](./actions-block.md) |
| Alert block | Short highlighted message, such as a warning or confirmation, for modals and Home tabs | [alert-block.md](./alert-block.md) |
| Auth provider block | Shows whether a user's account in your service is connected, with a Connect or Disconnect button; part of standardized app authentication | [auth-provider-block.md](./auth-provider-block.md) |
| Blocks | Blocks are the components you combine to build rich, interactive layouts | [blocks.md](./blocks.md) |
| Building with Block Kit | Slack UI is built from blocks (layout), block elements (mostly interactive) and composition objects (text, options and similar), all as JSON | [building-with-block-kit.md](./building-with-block-kit.md) |
| Button element | Clickable button that triggers an action, opens a link or sends a prompt to Slackbot | [button-element.md](./button-element.md) |
| Card block | Self-contained card for one item (product, event, record), with optional images, text and up to 3 buttons | [card-block.md](./card-block.md) |
| Carousel block | Horizontally scrolling row of 1 to 10 card blocks, for sets of related choices | [carousel-block.md](./carousel-block.md) |
| Checkboxes element | Lets users tick any number of up to 10 options | [checkboxes-element.md](./checkboxes-element.md) |
| Citation element | `citation` attributes part of an AI-generated answer to its source, displayed as a numbered marker linking out | [citation-element.md](./citation-element.md) |
| Confirmation dialog object | Dialog shown by an element's `confirm` field; the action reaches the app only after the user confirms | [confirmation-dialog-object.md](./confirmation-dialog-object.md) |
| Container block | Wrapper that groups up to 10 child blocks under one title, with adjustable width and optional collapsing | [container-block.md](./container-block.md) |
| Context actions block | Row of small actions under a message, such as rating or deleting an AI app response | [context-actions-block.md](./context-actions-block.md) |
| Context block | Small muted row of secondary information (author, time, location) made of text and images | [context-block.md](./context-block.md) |
| Conversation filter object | Limits the conversations listed by a conversations select or multi-select menu | [conversation-filter-object.md](./conversation-filter-object.md) |
| Data table block | Rich table with pagination, sorting, filtering and interactive cells; use it instead of the table block when users page through, sort or act on rows | [data-table-block.md](./data-table-block.md) |
| Data visualization block | Pie, bar, area or line chart rendered from data in the payload | [data-visualization-block.md](./data-visualization-block.md) |
| Date picker element | Calendar-style control for choosing or typing a date | [date-picker-element.md](./date-picker-element.md) |
| Datetime picker element | Picks a date and a time of day together, returned as a UNIX timestamp in seconds | [datetime-picker-element.md](./datetime-picker-element.md) |
| Dispatch action configuration object | Chooses when a plain-text or rich text input sends a `block_actions` payload | [dispatch-action-configuration-object.md](./dispatch-action-configuration-object.md) |
| Divider block | Horizontal rule between blocks in a message, modal or Home tab | [divider-block.md](./divider-block.md) |
| Email input element | Single-line field for an email address | [email-input-element.md](./email-input-element.md) |
| Feedback buttons element | Thumbs-up / thumbs-down pair for rating a reply | [feedback-buttons-element.md](./feedback-buttons-element.md) |
| File block | Displays a remote file inside a message | [file-block.md](./file-block.md) |
| File input element | Lets users upload files from a modal | [file-input-element.md](./file-input-element.md) |
| Header block | Large bold plain text that opens a new group of content in a message, modal, or Home tab | [header-block.md](./header-block.md) |
| Icon button element | Compact button showing an icon instead of a text label | [icon-button-element.md](./icon-button-element.md) |
| Image block | Standalone image with an optional title, taken from a public URL or a Slack-hosted file | [image-block.md](./image-block.md) |
| Image element | Small image placed next to other content, such as a thumbnail or icon | [image-element.md](./image-element.md) |
| Input block | Gathers user input through a single element, with a label above and an optional hint below | [input-block.md](./input-block.md) |
| Layout block | Arranges child blocks in a grid: up to 5 rows of 1 to 3 items each | [layout-block.md](./layout-block.md) |
| Markdown block | Renders standard Markdown (not Slack `mrkdwn`), aimed at LLM output from apps using AI features | [markdown-block.md](./markdown-block.md) |
| Multi-select menu element | Drop-down for choosing several options, each shown as a removable item | [multi-select-menu-element.md](./multi-select-menu-element.md) |
| Number input element | Single-line field for whole or decimal numbers, negatives included | [number-input-element.md](./number-input-element.md) |
| Option group object | Labeled group of options in a select or multi-select menu | [option-group-object.md](./option-group-object.md) |
| Option object | One selectable item in a select, multi-select, checkbox, radio button or overflow element | [option-object.md](./option-object.md) |
| Overflow menu element | Ellipsis button that reveals up to five secondary actions | [overflow-menu-element.md](./overflow-menu-element.md) |
| Plain-text input element | Freeform text field, single-line or multi-line | [plain-text-input-element.md](./plain-text-input-element.md) |
| Plan block | Groups up to 50 related tasks under one title to show a multi-step process | [plan-block.md](./plan-block.md) |
| Radio button group element | Single choice from a list of at most 10 options | [radio-button-group-element.md](./radio-button-group-element.md) |
| Rich text block | Formatted text built from structured elements (lists, quotes, code, mentions, emoji, dates); preferred over `mrkdwn` | [rich-text-block.md](./rich-text-block.md) |
| Rich text inline elements | Content elements used inside rich text containers: text, links, emoji, colors, dates, and references to files, canvases, messages, list records and Salesforce fields | [rich-text-inline-elements.md](./rich-text-inline-elements.md) |
| Rich text input element | WYSIWYG composer like Slack's message box, returning a rich text object | [rich-text-input-element.md](./rich-text-input-element.md) |
| Rich text list element | `rich_text_list` renders a bulleted or numbered list in a rich text block, with one `rich_text_section` per item | [rich-text-list-element.md](./rich-text-list-element.md) |
| Rich text mention elements | Inline elements that mention or point to users, groups, channels, teams, messages, attachments, Work Objects and workflows | [rich-text-mention-elements.md](./rich-text-mention-elements.md) |
| Rich text preformatted element | `rich_text_preformatted` is the code block of rich text: monospace, with whitespace and newlines preserved | [rich-text-preformatted-element.md](./rich-text-preformatted-element.md) |
| Rich text quote element | `rich_text_quote` is a block quote with a side bar, accepting the same inline elements as `rich_text_section` | [rich-text-quote-element.md](./rich-text-quote-element.md) |
| Rich text section element | `rich_text_section` is the basic container in a rich text block: a sequence of inline elements (text, links, mentions, emoji and so on) | [rich-text-section-element.md](./rich-text-section-element.md) |
| Section block | Text, two-column fields, or both, with an optional element beside it | [section-block.md](./section-block.md) |
| Select menu element | Drop-down for choosing one option, from a static list, an external source, or users, conversations and channels | [select-menu-element.md](./select-menu-element.md) |
| Slack file object | Points an image block or image element at an image already uploaded to Slack | [slack-file-object.md](./slack-file-object.md) |
| Slack icon object | Built-in Slack icon for a card block's `slack_icon` or a task card block's `icon` | [slack-icon-object.md](./slack-icon-object.md) |
| Table block | Rows and columns in a message, modal, or Home tab; the first row is the header | [table-block.md](./table-block.md) |
| Tag element | `tag` renders a short label as a colored pill, for things like status or category | [tag-element.md](./tag-element.md) |
| Task card block | Shows one action of an app or agent (search, tool call) with a status icon, details, output and sources | [task-card-block.md](./task-card-block.md) |
| Text object | Text used by blocks and elements, either literal (`plain_text`) or formatted (`mrkdwn`) | [text-object.md](./text-object.md) |
| Time picker element | Chooses a time of day, delivered in 24-hour `HH:mm` form | [time-picker-element.md](./time-picker-element.md) |
| Trigger object | Link trigger URL (and optional input values) telling a workflow button which workflow to start | [trigger-object.md](./trigger-object.md) |
| URL input element | Single-line field for a web address | [url-input-element.md](./url-input-element.md) |
| URL source element | Link citing a web page an app used to produce a response | [url-source-element.md](./url-source-element.md) |
| Video block | Embedded video player for messages, link unfurls, modals and the Home tab; apps need the `links.embed:write` scope | [video-block.md](./video-block.md) |
| Workflow button element | Button that runs a workflow's link trigger from a message | [workflow-button-element.md](./workflow-button-element.md) |
| Workflow object | Value of a workflow button's `workflow` field, holding the trigger of the workflow to start | [workflow-object.md](./workflow-object.md) |
