---
source: https://developers.cloudflare.com/workers/examples/post-quantum-tls-notice/
---

# Warn visitors without post-quantum TLS

Read `request.cf.tlsClientKeyExchangeGroup` and use HTMLRewriter to add a dismissible notice to HTML pages served to browsers whose connection used a classical key exchange. The notice is skipped for `UNK` or a missing value, because neither proves the exchange was classical, and for non-browser clients. An **OK** button sets a cookie so the notice stays hidden for 30 days.

```ts
const LEARN_MORE_URL = "https://blog.cloudflare.com/project-quantum-leap/";
const DISMISS_COOKIE = "pq_notice_dismissed";
const DISMISS_MAX_AGE = 60 * 60 * 24 * 30;

const BROWSER =
	/(Chrome|CriOS|Firefox|FxiOS|Safari|Edg|OPR|SamsungBrowser)\//;
const NOT_BROWSER =
	/(bot|crawl|spider|curl|wget|python|go-http|okhttp|axios|headless)/i;

function isBrowser(userAgent: string): boolean {
	return (
		userAgent.startsWith("Mozilla/5.0") &&
		BROWSER.test(userAgent) &&
		!NOT_BROWSER.test(userAgent)
	);
}

function isClassical(group: string | undefined): group is string {
	return typeof group === "string" && group !== "UNK" && !group.includes("MLKEM");
}

function hasDismissed(request: Request): boolean {
	const cookies = request.headers.get("Cookie") ?? "";
	return cookies.split(";").some((c) => c.trim() === `${DISMISS_COOKIE}=1`);
}

function escapeHtml(value: string): string {
	return value.replace(/[&<>"']/g, (c) => `&#${c.charCodeAt(0)};`);
}

function noticeHtml(group: string, tlsVersion: string): string {
	const method =
		group === "NONE"
			? "an older key exchange method"
			: `the classical key exchange <code>${escapeHtml(group)}</code>`;

	return `
<div id="pq-notice" role="dialog" aria-modal="true" aria-labelledby="pq-notice-title"
  style="position:fixed;inset:0;z-index:2147483647;display:flex;align-items:center;justify-content:center;background:rgba(0,0,0,.5);padding:1rem">
  <div style="max-width:460px;background:#fff;color:#1d1f20;border-radius:12px;padding:1.5rem;font-family:system-ui,sans-serif">
    <h2 id="pq-notice-title" style="margin-top:0">This connection is not post-quantum secure</h2>
    <p>Your browser connected over <code>${escapeHtml(tlsVersion)}</code> using ${method},
      not hybrid post-quantum <code>X25519MLKEM768</code>.</p>
    <p>Update to a recent version of Chrome, Edge, Firefox, or Safari to get post-quantum protection automatically.</p>
    <p style="text-align:right;margin-bottom:0">
      <a href="${LEARN_MORE_URL}" target="_blank" rel="noopener">Learn more</a>
      <button id="pq-notice-ok" type="button" style="margin-left:1rem">OK</button>
    </p>
  </div>
</div>
<script>
  document.getElementById("pq-notice-ok").addEventListener("click", function () {
    document.cookie = "${DISMISS_COOKIE}=1; Max-Age=${DISMISS_MAX_AGE}; Path=/; SameSite=Lax; Secure";
    document.getElementById("pq-notice").remove();
  });
</script>`;
}

export default {
	async fetch(request): Promise<Response> {
		const response = await fetch(request);

		const group = request.cf?.tlsClientKeyExchangeGroup;
		const tlsVersion = request.cf?.tlsVersion ?? "TLS";
		const isHtml = response.headers
			.get("Content-Type")
			?.includes("text/html");

		if (
			!isHtml ||
			!isClassical(group) ||
			!isBrowser(request.headers.get("User-Agent") ?? "") ||
			hasDismissed(request)
		) {
			return response;
		}

		const notice = new Response(response.body, response);
		notice.headers.set("Cache-Control", "private, no-store");

		return new HTMLRewriter()
			.on("body", {
				element(body) {
					body.append(noticeHtml(group, tlsVersion), { html: true });
				},
			})
			.transform(notice);
	},
} satisfies ExportedHandler;
```

Test the classical path by offering only a classical group with a browser `User-Agent`:

```sh
curl --silent --curves X25519 \
  --user-agent "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36" \
  https://example.com/ | grep pq-notice
```

## Notes

- The Worker runs after the TLS handshake: it can warn the visitor but cannot upgrade the connection to post-quantum TLS. To require post-quantum TLS for every connection, enforce it in the zone's TLS settings.
- Most current browsers negotiate `X25519MLKEM768` by default, so the notice does not appear for them. If curl is built with OpenSSL 3.5 or later, removing `--curves` negotiates `X25519MLKEM768` and returns the page unchanged.
- Keep `escapeHtml`: the group and TLS version are inserted into HTML.
- Type check (not in the official docs): with `tsc --strict` and `@cloudflare/workers-types` 5.20261217.1, which does not declare `tlsClientKeyExchangeGroup`, `isClassical(group)` fails with `TS2345` (`unknown` is not assignable to `string | undefined`).
- See [request.md](../references/web-apis/request.md) for the property values.
- Source: https://developers.cloudflare.com/workers/examples/post-quantum-tls-notice/ (cloudflare-docs production 548ef49a0, fetched 2026-12-24)
