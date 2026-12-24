# Tools and Prompts

Complete reference for the tools and example prompts exposed by the Figma MCP Server: 20 read tools, 19 write tools, plus Weave tools (separate page) and one MCP prompt.

## Options / Props

### Read tools

Tools marked Remote only are unavailable on the desktop server.

| Tool | What it does | Group | Remote only |
| --- | --- | --- | --- |
| `download_assets` | Downloads exports and original source images | Design to code | Yes |
| `export_video` | Exports an animated frame as an MP4 video | Design to code | Yes |
| `get_code_connect_map` | Gets Code Connect mappings for selected instances | Design systems and Code Connect | No |
| `get_code_connect_suggestions` | Suggests Code Connect mappings (Figma-prompted) | Design systems and Code Connect | No |
| `get_comments` | Reads comment threads and feedback from a file | Design to code | Yes |
| `get_context_for_code_connect` | Gets component metadata for Code Connect templates (Figma-prompted) | Design systems and Code Connect | Yes |
| `get_design_context` | Gets design context and code for a layer or selection | Design to code | No |
| `get_figjam` | Converts FigJam diagrams to XML | Design to code | No |
| `get_generative_plugin` | Reads a generative plugin's source | Generative plugins and shaders | Yes |
| `get_libraries` | Lists subscribed and available libraries | Design systems and Code Connect | Yes |
| `get_metadata` | Gets a lightweight XML outline of a selection | Design to code | No |
| `get_motion_context` | Gets keyframe animation data and code snippets | Design to code | No |
| `get_screenshot` | Takes a screenshot of a selection | Design to code | No |
| `get_shader` | Reads a shader's source | Generative plugins and shaders | No |
| `get_variable_defs` | Lists variables and styles used in a selection | Design to code | No |
| `list_file_shaders` | Lists shaders used in a specific file | Generative plugins and shaders | Yes |
| `list_generative_plugins` | Lists generative plugins in your library | Generative plugins and shaders | Yes |
| `list_shaders` | Lists shader effects and fills in your library | Generative plugins and shaders | No |
| `search_design_system` | Searches libraries for components, variables, and styles | Design systems and Code Connect | Yes |
| `whoami` | Gets your identity, plans, and seats | Account | Yes |

### Write tools

| Tool | What it does | Group | Remote only |
| --- | --- | --- | --- |
| `add_code_connect_map` | Maps a Figma component to a code component | Design systems and Code Connect | No |
| `create_branch` | Creates a branch in a Figma Design file | Code to design | Yes |
| `create_generative_plugin` | Creates a generative plugin starter | Generative plugins and shaders | Yes |
| `create_new_file` | Creates a blank Figma Design, FigJam, or Figma Slides file | Code to design | Yes |
| `create_shader` | Creates a shader effect or fill starter | Generative plugins and shaders | Yes |
| `generate_diagram` | Generates a FigJam diagram from a description or Mermaid syntax | Code to design | Yes |
| `generate_figma_design` | Turns live web UI into design layers | Code to design | Yes |
| `generate_image` | Generates and places an image in a Figma file | Code to design | Yes |
| `generate_vector_illustration` | Generates and places editable vector graphics in a Figma file | Code to design | Yes |
| `html_to_figma` | Converts an HTML document into design layers | Code to design | Yes |
| `save_file_version` | Saves a named version in a Figma Design file's version history | Code to design | Yes |
| `send_code_to_figma` | Imports a local project into Figma as a Make file or code layer | Figma Make and code layers | Yes |
| `send_code_connect_mappings` | Confirms suggested Code Connect mappings (Figma-prompted) | Design systems and Code Connect | No |
| `send_feedback` | Sends feedback about the MCP server to Figma | Feedback | Yes |
| `set_comment_resolved_state` | Resolves or reopens a comment thread in a file | Code to design | Yes |
| `update_generative_plugin` | Updates a generative plugin's source | Generative plugins and shaders | Yes |
| `update_shader` | Updates a shader's source | Generative plugins and shaders | Yes |
| `upload_assets` | Uploads images and SVGs into a Figma file | Code to design | Yes |
| `use_figma` | Creates, edits, and inspects content in Figma files | Code to design | Yes |

Figma-prompted tools are used by Figma or by the `figma-code-connect` skill as part of a larger workflow; you don't need to call them directly. The server also provides one MCP prompt, `create_design_system_rules`.

### Supported file types and key behavior per tool

| Tool | Supported file types | Notes |
| --- | --- | --- |
| `get_design_context` | Figma Design, Figma Make | Default output is React + Tailwind; ask for another framework in the prompt. Shader fills/effects add a lightweight Figma shader runtime (needs HTML-in-Canvas) |
| `get_metadata` | Figma Design | Without a node ID, returns the list of top-level pages (an invalid node ID also returns the page list) |
| `get_screenshot` | Figma Design, FigJam, Figma Slides | PNG only; 1 node per call; URL or inline base64 with `enableBase64Response` |
| `download_assets` | Figma Design, FigJam, Figma Slides | Up to 20 nodes per call. Returns export renders (PNG / JPG / SVG / PDF; node export settings, else `defaultFormat` / `defaultScale` 0.01x to 4x; 1x capped at about 4,096 px on the longest edge) and raw source images (JPEG / PNG / GIF / WebP, up to 20 per call; `rawImagesTruncated: true` when more exist) |
| `get_variable_defs` | Figma Design | Variables and styles (colors, spacing, typography) used in the selection |
| `get_motion_context` | Figma Design | Animated nodes, keyframe tracks with easing, CSS `@keyframes` and Motion snippets. Use after `get_design_context` with the same node ID; `recursive: true` returns every animated layer in the selection |
| `get_figjam` | FigJam | XML outline plus node screenshots |
| `use_figma` | Figma Design, FigJam, Figma Slides, Figma Specs | Figma Specs (open beta, plans with Specs turned on) requires the `figma-spec` skill. Cannot add new images: use `upload_assets` (or `generate_image` first) |
| `generate_figma_design` | Figma Design | Select MCP clients only; does not count toward standard rate limits. Targets: new file, existing file, clipboard |
| `create_new_file` | None | Creates in your drafts; asks which team/organization if you belong to more than one |
| `upload_assets` | Figma Design, FigJam, Figma Slides | PNG, JPG, GIF, WebP, SVG; up to 10 MB each, up to 60 files per call. Image with layer link becomes that layer's fill, otherwise new frames. SVG is added as editable vector layers |
| `generate_diagram` | None | Flowcharts, Gantt, state, sequence, architecture, ERD; from description or Mermaid |
| `html_to_figma` | Figma Design | Self-contained HTML (CSS and images inline; external links not loaded), up to 50 MB; chosen elements become frames, up to 20 per call. Plain layers: does not use components, libraries, or variables (use `use_figma` for that). Does not run an app (use `generate_figma_design`) or capture external sites (use the Figma Chrome extension). Without a target, layers go to a new page |
| `generate_image` | Figma Design, FigJam, Figma Slides | Uses Figma AI credits from the destination file's plan (cost depends on the image model). Places the image in the file given by `fileKey`: without `nodeId` it creates a new image-filled frame, with `nodeId` it replaces the existing image fill without resizing the node. Returns the file key, placed node ID, model, width, and height; download with `download_assets`. Requested width/height set only the aspect ratio. Use `create_new_file` first if you need a new file |
| `get_comments` | Figma Design, FigJam, Figma Slides, Figma Make | Comments and replies with comment links, reactions, image attachment URLs (temporary), and read/unread status; reading does not mark them as read. Filter by page, author, mentioned user, unread, resolved status, or thread. In Figma Design, FigJam, and Figma Slides, a layer link returns unresolved threads overlapping it and cannot be combined with other filters. For preview comments in a Design code layer, use the parent Design file's link |
| `export_video` | Figma Design | MP4 of a frame's keyframe animation (no GIF or animated SVG). Requires access to Figma's keyframe animation features; the frame must have a non-empty timeline. Start with `fileKey` + `nodeId` (top-level frame); if it is still rendering, poll with `fileKey` + `jobId` after 10–15 seconds (passing both `nodeId` and `jobId` is an error). Returns `downloadUrl` and `availableUntil`. Export length limit 5 minutes; `fps` 5–60, `quality` (`low` / `medium` / `high`), `constraint` (`SCALE` / `WIDTH` / `HEIGHT`), `ttlSeconds` 30 seconds to 7 days (default 1 hour). Exports on Starter plans, in personal drafts, or with a View seat are limited to 30 fps and a 1,920 × 1,080 bounding box (in either orientation) |
| `create_branch` | Figma Design | Organization and Enterprise plans only. Creates a named branch from the latest checkpoint of a main file |
| `save_file_version` | Figma Design | Needs edit access. Title up to 255 characters, description up to 2,500 |
| `set_comment_resolved_state` | Figma Design, FigJam, Figma Slides, Figma Make, Figma Specs | Needs comment access plus edit access or participation in the thread. The agent changes a thread's state only when you ask; name the file and thread |
| `generate_vector_illustration` | Figma Design, Figma Slides | Editable vector layers (icons, logos, illustrations); uses Figma AI credits. `kind` `icon` or `illustration` (default); width/height integers 16 to 2048 (default 256 for icons, 1024 for illustrations); `currentPageId` / `parentNodeId` choose the placement. Export as SVG with `download_assets` |
| `send_feedback` | Any Figma file | Sends Figma a short report about the MCP server: what the agent tried, what went wrong, what it did instead, and the file it was working in. The agent may call it on its own, so reports can be sent without a request. The agent is asked not to include source code, file contents, secrets, credentials, or personal information |
| `get_libraries` | Figma Design | Libraries already added and libraries you can add (name, key, description, source) |
| `search_design_system` | Figma Design | Components, variables, styles; several searches in one call |
| `get_code_connect_map` | Figma Design | See below |
| `add_code_connect_map` | Figma Design | Maps a Figma component to a code component |
| `get_code_connect_suggestions` / `get_context_for_code_connect` / `send_code_connect_mappings` | Figma Design | Figma-prompted |
| `send_code_to_figma` | Figma Make, Figma Design | Needs edit access. Imports a project (.zip / .tar.gz / .tgz) as a Make file's code or a new code layer (no design layers). First import does not use Figma AI credits; prompting and later changes do |
| `whoami` | None | Email, all plans, seat type per plan; the source of `planKey` |

### get_code_connect_map response

For each selected instance (each listed separately; nested mapped components may also appear):

| Field | Meaning |
| --- | --- |
| `componentName` | Component name in the codebase |
| `source` | File path or URL of the component |
| `snippet`, `snippetImports`, `snippetNestedFunctions` | Code snippet data, when available |
| `version` | Where the mapping came from (Code Connect UI or CLI) |
| `label` | Framework label such as `React`, when available |

With the remote server, `clientFrameworks` and `clientLanguages` choose which mappings are returned; the desktop server uses the mapping selected in Dev Mode. On Professional plans only one framework is active, so only that framework's connections are returned; Organization and Enterprise can have several.

### Generative plugins and shaders

| Resource | List | Read | Create | Update |
| --- | --- | --- | --- | --- |
| Generative plugin | `list_generative_plugins` | `get_generative_plugin` | `create_generative_plugin` | `update_generative_plugin` |
| Shader (effect or fill) | `list_shaders`, `list_file_shaders` | `get_shader` | `create_shader` | `update_shader` |

- Creating/updating requires a skill: `figma-generative-plugins` for plugins, `figma-shaders` for shaders.
- Access: any shader's code can be read, but only your own plugins; responses include `owner` (your email, `figma`, or a publisher handle).
- Create returns a working starter (plugin starter draws a square); follow up with the update tool.
- Updates replace whole files (complete contents; omitted files stay; new files can't be added). Shaders have `main.ts`; plugins have `code.ts` (the only file that can call `figma.*`) and `ui.html` (panel with DOM access, PropsKit `fig-*` elements). `manifest.json` can't be replaced.
- `create_*` requires `planKey` in the format `(team|organization)::<numeric-id>`, copied exactly from `whoami`. `create_shader` also takes `kind` (`"effect"` or `"fill"`; `update_shader` requires the same kind).
- `update_*` requires `commitMessage`; `files` is a list of `{ path, content }`; `metadata` is `{ name, description }`. A response without an error means the update worked even if no version is returned; on build failure, make the smallest fix and retry once.
- `get_*` take `id`, optional 40-character commit SHA `version`, and `includeSource` (default `false`; limited to 100 files and 1,000,000 bytes total).
- `list_file_shaders` takes `fileKey` (view access is enough) and returns up to 100 shaders with `id`, `name`, `description`, `type`, `version`, `published`, `truncated`, `files`.

### Example Prompts

**Code generation from design:**

```
"Generate my Figma selection in Vue"
"Implement the selected frame using Chakra UI components"
"Generate iOS SwiftUI code from the selected Figma frame"
"Export these icons from my Figma file as SVGs"
```

**File operations:**

```
"Create a new Figma file called 'Homepage Redesign'"
"Add a new frame to my Figma file"
```

**Diagram creation (FigJam):**

```
"Create a flowchart for the user authentication flow using the Figma MCP generate_diagram tool"
"Generate a Gantt chart for the project timeline using the Figma MCP generate_diagram tool"
```

**Design system & tokens:**

```
"Search for a button component in my design system"
"Get the variable names and values used in this frame"
"Create a color variable collection from design tokens"
```

**Comments and versions:**

```text
"Summarize the unread comments in this Figma file: [file link]."
"Review the unresolved feedback on this layer and use it when implementing the design: [layer link]."
"Resolve the comment thread about button spacing in <Figma file URL>."
"Save a new version of this Figma file titled 'Updated checkout flow' with a summary of the changes."
```

**Video and vector graphics:**

```text
"Export this animated frame as an MP4."
"Export this frame's animation as a high-quality video at 30 fps."
"Generate a flat vector illustration of a fox jumping over a fence and add it to <Figma file URL>."
"Create a simple leaf icon that stays legible at small sizes and add it to <link to selection>."
```

**Branching and feedback:**

```text
"Create a branch named 'Homepage exploration' from this file: <main file URL>."
"Tell Figma that the design context for this layer was missing its background image."
```

### MCP prompt

| Prompt | Purpose |
| --- | --- |
| `create_design_system_rules` | Creates a rules file giving the agent context to generate code that fits your codebase, design system, and tech stack. Save the result to your project's `rules/` or `instructions/` folder. Not all clients support MCP prompts |

## Notes

- Tools marked **Remote only** are unavailable when using the desktop server (`http://127.0.0.1:3845/mcp`)
- `list_shaders` and `get_shader` are not Remote only
- `list_shader_effects`, `list_shader_fills`, `get_shader_effect`, and `get_shader_fill` are deprecated; replaced by `list_shaders` and `get_shader`
- The 9 Weave tools are documented on a separate page (see [Weave Tools](./weave-tools.md))
- `send_prompt` (mentioned in rate-limits-access) and `get_figma_skill` (mentioned in generative-plugins-and-shaders) were not in the official tool index as of 2026-12-24, so they are not listed in the tool tables
- `get_design_context` prompting with your current selection only works with the desktop server; with the remote server, include a link to a frame or layer
- `use_figma` is the general write tool. You don't need to name a tool in your prompt; if the output seems off or incomplete, try naming the tool or describing exactly what you want (see [Trigger Specific Tools](./trigger-specific-tools.md)). For more reliable results, use Figma's skills: `figma-use` (Design), `figma-use-figjam` (FigJam), `figma-use-slides` (Slides)
- `get_screenshot` vs `download_assets`: screenshot to see a design (1 node, PNG only, always re-renders); `download_assets` to save, deliver, or transfer assets (up to 20 nodes, URLs only, exact original files)
- The `create_branch` prompt is taken from the Trigger specific tools page
- Source: https://developers.figma.com/docs/figma-mcp-server/tools-and-prompts/ (fetched 2026-12-24)
- Source: https://developers.figma.com/docs/figma-mcp-server/trigger-specific-tools/ (fetched 2026-12-24)

## Related

- [Remote Server Installation](./remote-server-installation.md)
- [Trigger Specific Tools](./trigger-specific-tools.md)
- [Code Connect Integration](./code-connect-integration.md)
