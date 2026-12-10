---
source: https://developers.cloudflare.com/workflows/examples/send-invoices/
---

# Workflow: Pay Cart and Send Invoice

A Workflow that polls D1 until a cart is checked out, charges a payment processor, then emails an invoice, retrying each step independently.

## Signature / Usage

Adapted (not in the official docs): the cart check, the payment request (idempotency key), the example address in a comment, the cart query (explicit columns instead of a nested `account.email`), the admin route authentication, and a stale `package.json` pin were changed. See Notes.

```ts
import {
	WorkflowEntrypoint,
	WorkflowStep,
	WorkflowEvent,
} from "cloudflare:workers";
import { EmailMessage } from "cloudflare:email";
import { createMimeMessage } from "mimetext";

// We are using Email Routing to send emails out and D1 for our cart database
type Env = {
	CART_WORKFLOW: Workflow;
	SEND_EMAIL: any;
	DB: any;
};

// Workflow parameters: we expect a cartId
type Params = {
	cartId: string;
};

// Adjust this to your Cloudflare zone using Email Routing
const merchantEmail = "merchant@example.com";

// Uses mimetext npm to generate Email
const genEmail = (email: string, amount: number) => {
	const msg = createMimeMessage();
	msg.setSender({ name: "Pet shop", addr: merchantEmail });
	msg.setRecipient(email);
	msg.setSubject("You invoice");
	msg.addMessage({
		contentType: "text/plain",
		data: `Your invoice for ${amount} has been paid. Your products will be shipped shortly.`,
	});

	return new EmailMessage(merchantEmail, email, msg.asRaw());
};

// Workflow logic
export class cartInvoicesWorkflow extends WorkflowEntrypoint<Env, Params> {
	async run(event: WorkflowEvent<Params>, step: WorkflowStep) {
		await step.sleep("sleep for a while", "10 seconds");

		// Retrieve the cart from the D1 database
		// if the cart hasn't been checked out yet retry every 2 minutes, 10 times, otherwise give up
		const cart = await step.do(
			"retrieve cart",
			{
				retries: {
					limit: 10,
					delay: 2000 * 60,
					backoff: "constant",
				},
				timeout: "30 seconds",
			},
			async () => {
				// Assumed schema: cart(id TEXT PRIMARY KEY, checkedOut INTEGER, amount REAL, email TEXT).
				// D1 rows are flat, so the customer address is its own column, not a nested object.
				const { results } = await this.env.DB.prepare(
					`SELECT checkedOut, amount, email FROM cart WHERE id = ?`,
				)
					.bind(event.payload.cartId)
					.run();
				// should return { checkedOut: 1, amount: 250, email: "customer@example.com" }
				// D1 returns booleans as 0/1, so test for falsiness rather than `=== false`.
				const row = results[0];
				if (!row || !row.checkedOut) {
					throw new Error("cart hasn't been checked out yet");
				}
				if (typeof row.amount !== "number" || typeof row.email !== "string" || !row.email) {
					throw new Error("cart row is missing amount or email");
				}
				return { amount: row.amount, email: row.email };
			},
		);

		// Proceed to payment, retry 10 times every minute or give up
		const payment = await step.do(
			"payment",
			{
				retries: {
					limit: 10,
					delay: 1000 * 60,
					backoff: "constant",
				},
				timeout: "30 seconds",
			},
			async () => {
				let resp = await fetch("https://payment-processor.example.com/", {
					method: "POST",
					headers: {
						"Content-Type": "application/json; charset=utf-8",
						// Retries must not charge twice; processors that support idempotency keys dedupe on this.
						// Keyed on the cart (what is being paid for), so a second instance for the same cart reuses it.
						"Idempotency-Key": `cart-${event.payload.cartId}-payment`,
					},
					body: JSON.stringify({ amount: cart.amount }),
				});

				if (!resp.ok) {
					throw new Error("payment has failed");
				}

				return { success: true, amount: cart.amount };
			},
		);

		// Send invoice to the customer, retry 10 times every 5 minutes or give up
		// Requires that cart.email has previously been validated in Email Routing,
		// See https://developers.cloudflare.com/email-service/api/route-emails/email-handler/
		await step.do(
			"send invoice",
			{
				retries: {
					limit: 10,
					delay: 5000 * 60,
					backoff: "constant",
				},
				timeout: "30 seconds",
			},
			async () => {
				const message = genEmail(cart.email, payment.amount);
				try {
					await this.env.SEND_EMAIL.send(message);
				} catch (e) {
					throw new Error("failed to send invoice");
				}
			},
		);
	}
}

// Default page for admin
// Remove in production

export default {
	async fetch(req: Request, env: Env & { ADMIN_TOKEN?: string }): Promise<Response> {
		// Fail closed: reject when the secret is not configured or does not match.
		const enc = new TextEncoder();
		const expected = env.ADMIN_TOKEN;
		const provided = enc.encode(req.headers.get("Authorization") ?? "");
		const wanted = enc.encode(`Bearer ${expected ?? ""}`);
		if (
			!expected ||
			provided.byteLength !== wanted.byteLength ||
			!crypto.subtle.timingSafeEqual(provided, wanted)
		) {
			return new Response("Unauthorized", { status: 401 });
		}

		let url = new URL(req.url);

		let id = new URL(req.url).searchParams.get("instanceId");

		// Get the status of an existing instance, if provided
		if (id) {
			let instance = await env.CART_WORKFLOW.get(id);
			return Response.json({
				status: await instance.status(),
			});
		}

		if (url.pathname.startsWith("/new")) {
			let instance = await env.CART_WORKFLOW.create({
				params: {
					cartId: "123",
				},
			});
			return Response.json({
				id: instance.id,
				details: await instance.status(),
			});
		}

		return new Response(
			`<html><body><a href="/new">new instance</a> or add ?instanceId=...</body></html>`,
			{
				headers: {
					"content-type": "text/html;charset=UTF-8",
				},
			},
		);
	},
};
```

Wrangler configuration:

Adapted (not in the official docs): a `d1_databases` binding for `DB` was added. See Notes.

```jsonc
{
	"$schema": "./node_modules/wrangler/config-schema.json",
	"name": "cart-invoices",
	"main": "src/index.ts",
	"upload_source_maps": true,
	// Set this to today's date
	"compatibility_date": "2026-11-03",
	"compatibility_flags": [
		"nodejs_compat"
	],
	"workflows": [
		{
			"name": "cart-invoices-workflow",
			"binding": "CART_WORKFLOW",
			"class_name": "cartInvoicesWorkflow"
		}
	],
	"send_email": [
		{
			"name": "SEND_EMAIL"
		}
	],
	"d1_databases": [
		{
			"binding": "DB",
			"database_name": "<DATABASE_NAME>",
			"database_id": "<DATABASE_ID>"
		}
	]
}
```

## Notes

- Corrected from the official docs: the cart check was `results[0].checkedOut === false`; D1 returns `0`/`1`, so it never matched and an unchecked cart would proceed. A missing row also threw a `TypeError`. The check is now `!row || !row.checkedOut`, where `row = results[0]`.
- Adapted from the official docs: an `Idempotency-Key` header derived from the cart ID (`cart-<cartId>-payment`) was added to the payment call, because the step is retried up to 10 times and a timed-out attempt may have charged the card before its response was lost. Keying on the cart rather than the instance ID also deduplicates a second instance started for the same cart. Whether it is honored, and for how long, depends on your processor; `payment-processor.example.com` is a placeholder. On an ambiguous failure, reconcile with the processor using the same key rather than charging again.
- Corrected from the official docs: the official step runs `SELECT * FROM cart` and the invoice step reads `cart.account.email`, but a D1 row is a flat object of column values and cannot contain a nested `account` object (a JSON `TEXT` column would come back as a string, so `.email` would be `undefined` and the invoice send would fail). The query now selects explicit columns `checkedOut`, `amount`, and `email`, checks that `amount` is a number and `email` a non-empty string (a failing check throws, so the step is retried like an unchecked-out cart), and returns `{ amount, email }`; the invoice step uses `cart.email`. The schema `cart(id TEXT PRIMARY KEY, checkedOut INTEGER, amount REAL, email TEXT)` is an assumption (the official page leaves it implicit), so adapt the column names to your table.
- Adapted from the official docs: the official Wrangler configuration has no `d1_databases` entry although the Workflow calls `this.env.DB.prepare()`; a `DB` binding with placeholder `<DATABASE_NAME>` / `<DATABASE_ID>` was added. Create the database with `npx wrangler d1 create <DATABASE_NAME>` and copy its ID.
- Adapted from the official docs: the admin `fetch` handler (marked "Remove in production" in the source) created instances and exposed instance status to any caller; it now requires a bearer token (`ADMIN_TOKEN`, rejected when unset). Set it with `npx wrangler secret put ADMIN_TOKEN`.
- Adapted from the official docs: the payment step is retried up to 10 times, so a processor that does not honor `Idempotency-Key` can charge more than once; check the processor's idempotency support before relying on retries. Workflows does not make a step's side effects exactly-once.
- The invoice step has no idempotency key: if `SEND_EMAIL.send()` succeeds but the step attempt still fails (for example, it times out), the retry sends a duplicate invoice. Record sent invoices (for example, in D1 keyed by cart ID) if duplicates matter.
- Adapted from the official docs: the comment showing the expected row used a personal-looking email address; it is replaced with `customer@example.com`.
- The `cartId` is hard-coded in the sample; take it from authenticated input in a real application. The official `package.json` (pinning Wrangler 3.x) was omitted; install `mimetext` and a current Wrangler.
- Cloudflare CLI (`cf`): the official page's `cf` tab declares the Workflow with `exports.workflow({ name: "cart-invoices-workflow" })` and `SEND_EMAIL: bindings.sendEmail()` in `cloudflare.config.ts`, calls it through `ctx.exports.cartInvoicesWorkflow.get(id)` / `.create({ params: { cartId: "123" } })` in the `fetch` handler (no `env` binding), and runs `cf workers types` to generate `.cloudflare/types/index.d.ts`. The same bearer-token guard as above applies.
- The invoice email requires the recipient to be verified in Email Routing.
- Source: https://developers.cloudflare.com/workflows/examples/send-invoices/index.md (cloudflare-docs production 9849621, fetched 2026-12-10)

## Related

- [WorkflowEntrypoint](../references/workflows/workflow-entrypoint.md)
- [WorkflowStep](../references/workflows/workflow-step.md)
- [Sleeping and retrying](../references/workflows/sleeping-and-retrying.md)
- [Workflow binding](../references/workflows/workflow-binding.md)
