---
source: https://antigravity.google/docs/learn/build-cozy-main-street
---

# Build and host your own shareable main street

Available on: Antigravity App, Antigravity Mobile, Antigravity CLI, Web

## Signature / Usage

Build and publish **Cozy Main Street**, a shared virtual neighborhood where you decorate your own hand-painted storefront and share a live link so friends can visit your shop and open one right next door. Using [Remote Agents](https://antigravity.google/docs/remote-agents) on the web, desktop [Antigravity App](https://antigravity.google/docs/getting-started), [Antigravity Mobile](https://antigravity.google/docs/mobile/overview), or [Antigravity CLI](https://antigravity.google/docs/cli/using), one starter prompt unpacks our downloadable [starter asset pack](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip) (or generates your own [Nano Banana](https://antigravity.google/blog/nano-banana-3) storybook art) and deploys the finished site to a custom `.cloud.run` web address with **[Antigravity Apps](https://antigravity.google/docs/apps)**, with no credit card required for eligible Starter Tier accounts.

Build a virtual street with your friends: connect Google Cloud: Antigravity Apps in Remote Agents, run one starter prompt using the downloadable asset pack (or custom Nano Banana art), deploy to Google Cloud Starter Tier on a live .cloud.run link, ring the shop bell, leave a doorstep treat, download a postcard, open a shop next door with Google Sign-In, and switch across Snowy Holiday, Rainy Dusk, Golden Autumn, and Blossom Spring. The video has sound.

Picture a cozy virtual town square that grows with your friends. You start by designing your own storybook shop: pick a shop type, give it a playful name, and choose an illustrated animal shopkeeper to greet visitors out front. Then share your live web link in a group chat to invite friends over:

- **Invite friends to visit your place:** Anyone who opens your link can stroll down the twilight sidewalk, step into your shop to ring the bell, leave a doorstep treat (such as Hot Cocoa or a Cinnamon Roll), and download a keepsake postcard of your storefront.
- **Let friends move in next door:** With one click on **Open Your Shop Next Door** and one-click Google Sign-In, friends design and publish their own shop right beside yours so the street fills up into your group’s shared neighborhood.
- **Change the whole street’s mood live:** Flip the entire neighborhood anytime between **Snowy Holiday**, **Rainy Dusk**, **Golden Autumn**, and **Blossom Spring** with matching painted skies and falling snow, rain, leaves, or petals.

Availability and prerequisites

- **Account and plan eligibility:** **Google Cloud: Antigravity Apps** requires a personal Google Account on **Google AI Pro** or **Google AI Ultra** (see [Remote Agents plugins](https://antigravity.google/docs/remote-agents#plugins)). Free plans, Google AI Plus, and work accounts are not eligible for Antigravity Apps yet.
- **Google Cloud Starter Tier:** Eligible personal Google Accounts get one Google-managed no-cost Starter Tier project (shared across supported Google tools such as Google AI Studio and Antigravity Remote Agents, sharing its no-cost quotas) with up to 10 no-cost live web apps on Google Cloud Run, custom `.cloud.run` web addresses at no additional cost, and no credit card required for eligible accounts. No-cost Starter Tier requires a personal Google Account with **no active or prior paid Cloud Billing account**, plus sufficient account activity in a supported territory (see [Google Cloud Starter Tier eligibility](https://docs.cloud.google.com/docs/starter-tier#eligibility)). If your account is not eligible for Starter Tier, you can still deploy to Cloud Run using a standard user-managed Google Cloud project with a linked Cloud Billing account.
- **Model and quota profile:** Runs cleanly in a single chat thread with **Gemini Neon** (default on paid Google AI Pro and Google AI Ultra plans, at default `High` thinking level) or **Gemini Helium** (default on standard Pro trials and a faster alternative).
- **Image generation allowance:** Image generation uses a separate rolling allowance without AI Credits overage. Using the downloadable starter asset pack in Step 2 is the fastest path on Google AI Pro (zero image-generation calls); if a “Generate your own art” run pauses partway through, ask Antigravity to finish the remaining images later in the same chat or switch to the starter asset pack.

## Options / Props

### Three “apps” explained

Each part of Google Antigravity plays a specific role in this workflow:

| Name | What it is | Where you use it |
| --- | --- | --- |
| **[Google Antigravity App](https://antigravity.google/download)** | The desktop app where you chat with agents and build projects (locally on **This Computer** or in the cloud using **Remote**). | macOS, Windows, and Linux |
| **[Antigravity Mobile](https://antigravity.google/docs/mobile/overview)** | The native companion phone and tablet app (from Google Play or the Apple App Store) for starting, checking, and steering **Remote Agents** on the go. It is where you talk to Antigravity from your phone. | Android, iOS, and iPadOS |
| **[Antigravity Apps](https://antigravity.google/docs/apps)** | The cloud hosting feature inside [Remote Agents](https://antigravity.google/docs/remote-agents) (connected using **Google Cloud: Antigravity Apps**) that publishes what you build as a live `https://` website on `.cloud.run`. Anyone can open your finished link in a desktop or phone browser; it does not create an App Store or Google Play app. | Any desktop or mobile web browser |

### Cloud hosting cheat sheet

- **[Remote Agents](https://antigravity.google/docs/remote-agents):** Runs your agent in a Google-managed cloud workspace so you do not need to install local developer tools or leave your computer awake, and lets you publish a live web app straight from chat on web, desktop, mobile, or CLI.
- **Why host on Google Cloud:** Local previews only work on your own computer. Hosting with **Antigravity Apps** puts your neighborhood at a real `https://` link you can text to friends so they can open it in any phone or laptop browser.
- **Google Cloud Starter Tier:** One Google-managed no-cost project from Google Cloud (shared across supported Google tools such as Google AI Studio and Antigravity Remote Agents, with no credit card required for eligible accounts) that lets you host up to 10 no-cost live web apps while you build and share. Accounts with an active or prior paid Cloud Billing account can deploy using a standard user-managed Google Cloud project with a linked Cloud Billing account instead.
- **Google Cloud Run:** Google Cloud’s hosting service, which keeps your website online at a live HTTPS address.
- **Cloud Firestore:** A cloud database that stores every neighbor’s shop, animal shopkeeper, bell rings, and doorstep treats so updates persist across refreshes and visits.
- **Firebase Auth (Google Sign-In):** Handles one-click **Sign in with Google** so each visitor can own, edit, or delete their own shop without custom passwords or login forms.

### Before you start

| Requirement | Details |
| --- | --- |
| **Format** | Single starter prompt + quick chat confirmations |
| **Antigravity surface** | [antigravity.google.com](https://antigravity.google.com) (web app), [Google Antigravity App](https://antigravity.google/download) (using **Remote** mode), [Antigravity Mobile](https://antigravity.google/docs/mobile/overview) (Android, iOS, and iPadOS), or [Antigravity CLI](https://antigravity.google/docs/cli/using) (`agy --remote-agent`) |
| **Account plan** | Personal Google Account on **Google AI Pro** or **Google AI Ultra** |
| **Local tools** | None required when building on web, desktop App, or mobile. No Dockerfile or local database required (and no credit card required for eligible Starter Tier accounts). |
| **Starter asset pack** | [cozy-main-street-assets.zip](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip) (2.20 MiB, 31 files: 30 hand-painted Nano Banana 3 WebP illustrations for backdrops, storefronts, waving shopkeepers, portraits, and seasonal decorations and accessories, plus `manifest.json`; recommended default, optional if you prefer to generate your own art) |
| **MCP or plugins** | **Google Cloud: Antigravity Apps** (connect once in Step 1 below). |

### What you’ll practice

- **[Prompting and instructions](https://antigravity.google/docs/learn/prompting):** Specifying a complete Nano Banana storybook art manifest, Firestore caching rules, owner-scoped sign-in, and live HTTPS verification inside one concise prompt.
- **[Working remotely](https://antigravity.google/docs/learn/working-remotely):** Building and deploying a hosted web app end to end in a cloud **Remote Agents** workspace from web, desktop, mobile, or CLI.
- **[Context windows and tokens](https://antigravity.google/docs/learn/context-and-tokens):** Keeping art generation, database schema, and deployment focused in a single chat thread.
- **[Verification and guardrails](https://antigravity.google/docs/learn/verification-and-guardrails):** Confirming live HTTPS responses, persistent Firestore writes, authorized `.cloud.run` sign-in domains, and owner-only shop edits before sharing your link.

### Build it step by step

To build, deploy, and customize Cozy Main Street from scratch, follow these steps:

1. **Start a Remote Agents chat and connect Google Cloud.** This signs your cloud workspace in; nothing is created until Step 3:

   **Antigravity Web:**

   Open [antigravity.google.com](https://antigravity.google.com) and sign in with your personal Google Account (every web chat runs in Remote Agents automatically). Antigravity prompts you to connect **Google Cloud: Antigravity Apps** inline in chat when it prepares to deploy, or you can connect it ahead of time under **Plugins > Marketplace**.

   **Antigravity App:**

   Start a new chat in the **Antigravity App** and switch the runtime selector under the message box from **This Computer** to **Remote**. Antigravity prompts you to connect **Google Cloud: Antigravity Apps** inline in chat when it prepares to deploy, or you can connect it ahead of time under **Plugins > Marketplace**.

   **Antigravity Mobile:**

   Open the Google Antigravity mobile app, sign in with your personal Google Account, and confirm **Remote** is selected. Antigravity prompts you to connect **Google Cloud: Antigravity Apps** inline in chat when it prepares to deploy, or you can connect it ahead of time under **Settings > Manage plugins** (Android) or **Settings > Plugins** (iOS and iPadOS).

   **Antigravity CLI:**

   Install the CLI from the [Download page](https://antigravity.google/download) if needed, launch a cloud Remote Agents chat, and connect **Google Cloud: Antigravity Apps** from the cloud plugins panel (this opens Google sign-in in your browser; the CLI does not render inline plugin connect cards in chat):

   ```bash
   agy --remote-agent
   ```

   Inside the session, run `/plugin` and connect **Google Cloud: Antigravity Apps**.

2. **Choose your art path and send the starter prompt.** Pick an art tab below, then launch the prompt for your surface:

   - **Antigravity App:** Click **Open in App**, then confirm **Remote** is selected below the message box before sending so **Antigravity Apps** can publish your site.
   - **Antigravity Web:** Open the menu next to **Open in App** and choose **Web app** (`antigravity.google.com`).
   - **Antigravity Mobile or CLI:** Click **Copy prompt** and paste it into your Remote Agents chat.

   **Use the starter asset pack (recommended):**

   Fastest build with zero image-generation calls, using the 30 hand-painted **Nano Banana 3** illustrations in [cozy-main-street-assets.zip](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip):

   ```prompt
   Build Cozy Main Street (Node.js, no Dockerfile) and deploy live to Google Cloud Starter Tier on .cloud.run:
   - Art: Download and unpack https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip into public/assets/ (or unpack the uploaded zip) and follow manifest.json (storefrontLayoutAnchors, perShopSignAnchors, shopkeeperAccessoryCoordinateSpace, and shopkeeperAccessoryAnchors with overflow visible on the sprite container) for all 30 WebPs instead of generating images.
   - Street: 6 festive twilight starter shops (keep the storefront art and sky unobstructed: never overlay window-item pills or badges over the windows, and shrink-to-fit long shop names inside the brass signboard), a 4-season switcher (snow/rain/leaves/petals), and an Open Your Shop button.
   - Builder: 8 shop types, fill-in-the-blank names, palettes, 3 window items, Today's Special, pose toggle (Outside Waving default, or Inside Window), Snowy Holiday decor (Christmas tree, Hanukkah menorah, twinkling lights, wreath), and accessories (Santa hat, Hanukkah scarf, reindeer antlers).
   - Shop clicks: Modal showing Today's Special and the 3 window items, bell ring, 6 preset treats, 1200x675 PNG postcard, and Copy Shop Link (/shop/:id).
   - Auth and data: Firebase Auth Google Sign-In to publish, edit, or delete your shop (1/user), Cloud Firestore with a 15s write-cleared cache, Sign-In enabled on .cloud.run, verify live HTTPS.
   ```

   **Generate your own art:**

   Generates custom **Nano Banana** art during the build (8 compact image calls sliced into 24 WebP files with preinstalled Python Pillow, plus storybook SVG holiday overlays):

   ```prompt
   Build Cozy Main Street (Node.js, no Dockerfile) and deploy live to Google Cloud Starter Tier on .cloud.run:
   - Art (Nano Banana, 8 calls, max 4 at a time, storybook style): 4 seasonal backdrops (Snowy Holiday, Rainy Dusk, Golden Autumn, Blossom Spring), 2 four-up storefront sheets (8 shops with glowing windows), and 2 three-up waving animal sheets (tabby cat, corgi, owl, red fox, red panda, bunny).
   - Slicing and SVG: Slice with preinstalled Python Pillow into 24 WebPs in public/assets/ (4 backdrops, 8 transparent storefronts, 6 waving shopkeepers, 6 window portraits) and render Snowy Holiday decor (tree, menorah, twinkling lights, wreath) plus snugly fitted accessories (Santa hat between ears, antlers on top crown, Hanukkah scarf) in storybook SVG.
   - Street: 6 festive starter shops (keep storefront art and sky unobstructed: never overlay item pills over windows, shrink-to-fit signboard text), 4-season switcher, Open Your Shop button.
   - Builder: 8 shop types, fill-in-the-blank names, palettes, 3 window items, Today's Special, pose toggle (Outside Waving/Inside Window), holiday decor, and accessories.
   - Shop clicks: Modal showing Today's Special and the 3 window items, bell ring, 6 treats, 1200x675 PNG postcard, Copy Shop Link (/shop/:id).
   - Auth and data: Firebase Auth Google Sign-In (1/user), Cloud Firestore with 15s write-cleared cache, Sign-In enabled on .cloud.run, verify live HTTPS.
   ```

   Using Request Review mode?

   Remote Agents defaults to **Turbo** mode, which is the simplest option and downloads packages and `cozy-main-street-assets.zip` automatically. Under **Request Review** mode, outbound network access is limited to connected plugin endpoints (such as `*.googleapis.com`) and your global **Read URLs** list. Both art paths need `registry.npmjs.org` to install Node.js packages, and the starter asset pack also needs `antigravity.google` (or an uploaded `.zip`). Enter bare hostnames without `https://`, and open your live `.cloud.run` link in your browser to verify it (or add your exact deployed hostname, such as `<name>.cloud.run` or `<service>.<region>.run.app`):

   - **Web and desktop App:** In **Settings > Permissions**, add `registry.npmjs.org` (and `antigravity.google` if downloading the pack) to global **Read URLs**. On the desktop App, select the **Remote** tab first. You can also attach [cozy-main-street-assets.zip](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip) inline in chat or under your remote project’s **Uploaded files** (up to 8 MiB).
   - **Antigravity Mobile:** **Read URLs** isn’t editable on Mobile. Switch the run to **Turbo** mode, or add the required hosts to **Read URLs** on web or desktop App first (you can still attach [cozy-main-street-assets.zip](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip) inline in chat, up to 8 MiB).
   - **Antigravity CLI:** Add `read_url(registry.npmjs.org)` (and `read_url(antigravity.google)` if downloading the pack) to your allowlist under `/permissions`, or run `/projects` and choose **Upload Files** for the `.zip` (inline `.zip` attachments aren’t supported in the CLI).

   _(Quick translation: `(Node.js, no Dockerfile)` tells Antigravity to write a lightweight JavaScript web server that Cloud Run packages automatically with no container config. `WebP` is a small, fast-loading web image format.)_

   | App layer | What Antigravity builds |
   | --- | --- |
   | **Storybook art pack (`public/assets/`)** | Unpacks the 30-file Nano Banana 3 starter asset pack (with `manifest.json` layout, sign, and accessory anchors: 4 seasonal backdrops, 8 transparent storefront cutouts, 6 full-body waving animal shopkeepers, 6 circular window portraits, and 6 Snowy Holiday props and shopkeeper accessories) or generates and slices your own 24 Nano Banana WebP illustrations with storybook SVG holiday overlays. |
   | **Interactive street and builder** | 6 built-in generated sample shops with live 4-season weather particles, bell rings, 6 doorstep treats, `1200x675` postcard PNG export, shareable `/shop/:id` links, and a shop builder with **Outside Waving** and **Inside Window** poses, Snowy Holiday decor toggles (**Christmas Tree**, **Hanukkah Menorah**, **Twinkling Lights**, **Evergreen Wreath**), and shopkeeper accessories (**Santa Hat**, **Hanukkah Scarf**, **Reindeer Antlers**). |
   | **Cloud hosting, data, and sign-in** | Node.js server deployed to Google Cloud Run on Starter Tier, Cloud Firestore persistence with a 15-second write-invalidated cache, and Firebase Auth Google Sign-In (1 shop per signed-in user). |

3. **Approve your Google Cloud project.** As Antigravity prepares hosting, it prompts you in chat to pick a project and review the Google Cloud Terms of Service:

   - **Starter Tier (eligible personal accounts):** Reply `yes` to use your Google-managed no-cost Starter Tier project (shared across supported Google tools such as Google AI Studio and Antigravity Remote Agents, sharing its no-cost quotas).
   - **Billed Google Cloud project:** Pick a standard user-managed Google Cloud project with a linked Cloud Billing account if your account is not eligible for Starter Tier.
   - **Wait for your live link:** Antigravity handles the images, configures Cloud Firestore and Google Sign-In, builds the site, and publishes it to Cloud Run. This takes a few minutes; move to Step 4 once Antigravity posts your live `https://` link in chat. _(On Antigravity Mobile and Antigravity CLI, generated images appear on your live site once deployed rather than inline during generation.)_
4. **Claim your custom `.cloud.run` web address.** Ask Antigravity in the same chat to assign a unique `.cloud.run` address to your live site and authorize Google Sign-In for it:

   ```text
   Map yourname-main-street.cloud.run to my live site and authorize it for Firebase Auth Google Sign-In.
   ```

   Antigravity checks availability, maps the domain, updates Google Sign-In, and posts your new live link in chat.

5. **Test your live street and share it.** Open your `.cloud.run` link in any desktop or phone browser and try four quick checks:

   - Use the top-bar season switcher to flip between **Snowy Holiday**, **Rainy Dusk**, **Golden Autumn**, and **Blossom Spring** and watch the painted backdrop and falling snow, rain, leaves, or petals shift live.
   - Click any of the 6 built-in generated sample shops (such as **No. 01 Midnight Book Emporium**), ring the bell, leave a doorstep treat, refresh the page to confirm the counts stay saved, and click **Download Postcard**.
   - Click **Open Your Shop**, pick a shop type, name, color palette, 3 window items, and Today’s Special, choose an illustrated animal shopkeeper, toggle between **Outside Waving** (default) and **Inside Window**, customize accessories, and publish with one-click Google Sign-In. You can edit or delete your shop anytime while signed in.
   - Click **Copy Shop Link** and open it in a second tab (or send it to a friend) to confirm your shop loads live and invite friends to open a storefront next door.

### Under the hood

- **From chat straight to a live web link:** Connect **Google Cloud: Antigravity Apps** (see [Antigravity Apps](https://antigravity.google/docs/apps)) once and confirm in chat, and Antigravity sets up the hosting stack for you. It connects your Google-managed no-cost Starter Tier project (or a standard billed Google Cloud project), configures Cloud Firestore and Google Sign-In, and launches your site on Cloud Run so you can host and share your neighborhood right away.
- **Growing past Starter Tier without rebuilding:** Manage your deployed apps, check how many of your 10 no-cost Starter Tier slots remain, or map custom `.cloud.run` addresses at no additional cost directly in chat (or view your services anytime in [Google Cloud Console](https://console.cloud.google.com/run)). If your street draws heavy traffic and outgrows Starter Tier limits (1 max instance per app, or the 10-app cap), ask Antigravity in chat to upgrade your project so you can attach a Google Cloud Billing account in place with no rebuild or migration needed.

### Why this prompt works

Three guardrails in the starter prompt keep the app fast, cozy, and reliable on Starter Tier:

- **Hand-painted art, lightweight database writes:** Antigravity either unpacks the pre-painted 30-file **Nano Banana 3** WebP starter pack (with exact `manifest.json` layout, sign, and shopkeeper accessory anchors) or generates and slices 24 compact WebP backdrops, storefronts, waving animal shopkeepers, and window portraits with crisp storybook SVG holiday overlays once during the build inside your app folder. After launch, each neighbor’s storefront, festive decorations, animal shopkeeper pose and accessories, bell count, and doorstep treats are saved in Cloud Firestore as small text records with no separate media storage bucket needed.
- **Built-in traffic cushion for busy launches:** Asking the server to keep a temporary 15-second copy of the street list (and clear that cache whenever someone opens a shop, rings a bell, or leaves a treat) keeps page loads snappy when many friends visit at once without burning through no-cost daily database reads.
- **Open browsing with owner-controlled sign-in:** Visitors can stroll the street, ring bells, leave treats, and download postcards without creating an account. Clicking **Open Your Shop** triggers one-click Google Sign-In, lets each account own, edit, or delete 1 shop, and registers your `.cloud.run` address as an approved sign-in domain automatically.

### Make it yours

Copy and paste any of these follow-up prompts into the same Remote Agents chat once your street is live:

#### Holiday launch edition (quick tweak)

```text
Make Snowy Holiday the default launch experience with a festive banner ("Holiday Main Street"), add twinkling candy-cane stripes on the streetlamps, and let visitors toggle a soft holiday music-box melody alongside the shop bell.
```

#### Team directory street (quick tweak)

```text
Turn Cozy Main Street into an interactive team neighborhood: replace the shop types with team hubs (Design Studio, Coffee Roaster, Music Room, Library, Workshop, Greenhouse), let each teammate pick three desk items and their current mood badge, and add a search filter by team hub.
```

#### Night market lantern walk (intermediate)

```text
Add a fifth atmosphere mode called "Lantern Night Market" with a new hand-painted Nano Banana night-market backdrop, glowing red and gold paper lanterns strung across the street, fireflies drifting over the rooftops, and a "Surprise Neighbor" button that glides to a random shop and rings its bell.
```

### Troubleshooting

- **Account is not eligible for Starter Tier:** No-cost Starter Tier requires a personal Google Account with no active or prior paid Cloud Billing account and sufficient account activity in a supported territory (see [Google Cloud Starter Tier eligibility](https://docs.cloud.google.com/docs/starter-tier#eligibility)). Select or create a standard user-managed Google Cloud project with a linked Cloud Billing account in chat instead to deploy Cozy Main Street on Cloud Run.
- **Google Sign-In shows an “unauthorized domain” error:** Reply in chat: `"Add my current .cloud.run address to Firebase Auth authorized domains."`
- **You hit the 10-app Starter Tier cap:** Ask Antigravity in chat to list your deployed apps and remove an unused test app (or delete one in [Google Cloud Console](https://console.cloud.google.com/run)), or ask Antigravity in chat to upgrade your Starter Tier project to attach a Google Cloud Billing account in place.
- **Image generation pauses partway through building your art:** Image generation uses a separate rolling allowance without AI Credits overage. If a **Generate your own art** run pauses after retries or on a tighter account allowance, ask Antigravity to finish the remaining images later in the same chat, or download [cozy-main-street-assets.zip](https://antigravity.google/assets/docs/learn/cozy-main-street-assets.zip) and ask Antigravity to unpack the starter asset pack into `public/assets/` instead.
- **A storybook image looks off or missing:** Reply in chat asking Antigravity to regenerate that specific backdrop, storefront, or animal shopkeeper with Nano Banana and redeploy.
- **Desktop App runs locally instead of deploying to Google Cloud:** Check the runtime selector below the message box in the **Antigravity App** and switch from **This Computer** to **Remote** so **Google Cloud: Antigravity Apps** is available.

## Notes

- Images, videos and navigation link lists of the source page are not included.
- Source: https://antigravity.google/docs/learn/build-cozy-main-street (`.md` twin, retrieved 2026-12-26)

## Related

- [README](./README.md)
