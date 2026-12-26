---
source: https://antigravity.google/docs/apps#example-prompts
---

# Antigravity Apps: example prompts

Pick a category and start from a standalone prompt in a new conversation. Click **Open in App** (then switch **This Computer** to **Remote** before sending), or open the dropdown arrow and choose **Web app** (on mobile, tap **Open in Web** directly) to launch straight into a [Remote Agents](../app-agent/remote-agents.md) session in your browser. Because `.cloud.run` subdomains are globally unique, Antigravity asks you to pick an available name before mapping one.

## Signature / Usage

### Business

**Small-business booking portal**: Public schedule, Google Sign-In, saved bookings, and an owner view (previewed in the **Booking portal** tab).

```prompt
Build a class booking web app for a neighborhood ceramics studio with a weekly schedule, category filters, and live open-spot counts, and seed sample classes. Let visitors browse without signing in, sign in with Google to reserve or cancel spots, and give my Google Account as the studio owner a schedule view to manage bookings and class capacity, saving data in Cloud Firestore. Deploy it live to Google Cloud Run and suggest a custom .cloud.run domain to map.
```

**Quote and invoice builder**: No sign-in or database required—the fastest way to publish a first app.

```prompt
Build an interactive quote and invoice builder for freelancers with editable line items, quantities, tax and discount controls, a live formatted preview, and a print-ready layout, with no sign-in or database required. Deploy it live to Google Cloud Run and share the HTTPS URL.
```

### Teams and groups

**Customer feedback and roadmap board**: Public browsing, once-per-user upvotes, and owner-managed status columns.

```prompt
Build a public customer feedback and roadmap board where visitors can browse and filter feature requests, sign in with Google to submit ideas and upvote items once per user, and let the board owner (my Google Account) move requests across Planned, In progress, and Shipped. Store data in Cloud Firestore, deploy it live to Google Cloud Run, and suggest a custom .cloud.run domain to map.
```

**Shared group trip planner**: Email-invited members, a shared itinerary, a packing list, and split expenses.

```prompt
Build a collaborative group trip planner where I can create a trip and invite friends by Google Account email. After signing in with Google, invited trip members can join, add stops to a day-by-day itinerary, check off a shared packing list, and log and split expenses with calculated running balances. Save data in Cloud Firestore scoped to signed-in trip members, deploy it live to Google Cloud Run, and suggest a custom .cloud.run domain to map.
```

### Just for fun

**Animated orbital slingshot game**: Play right away with a public leaderboard, or sign in with Google to save your best score per level (previewed in the **Browser game** tab).

```prompt
Build an animated orbital slingshot puzzle game on HTML5 Canvas where players drag to aim and launch a probe around glowing planets, gravity wells, and drifting asteroids into a target beacon across six handcrafted levels, with a curved trajectory preview, particle trails, and star ratings. Let visitors play right away and view the public leaderboard without signing in, and sign in with Google to save their own best score per level (display name and score only, no email addresses) in Cloud Firestore. Deploy it live to Google Cloud Run and suggest a custom .cloud.run domain to map.
```

## Notes

- Source: https://antigravity.google/docs/apps#example-prompts (retrieved 2026-12-26)

## Related

- [getting-started.md](./getting-started.md)
- [manage-and-domains.md](./manage-and-domains.md)
