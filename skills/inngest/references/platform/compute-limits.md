# Limits and usage

What an early access account can run, and what happens when it uses up its monthly compute.

## Signature / Usage

> **Callout:** **Early access.** Inngest compute is only available to select new accounts. If you'd like to try it, ask through [Inngest support](https://app.inngest.com/support) or email [support@inngest.com](mailto:support@inngest.com).

### Free accounts

| Limit | Free account |
| --- | --- |
| Machine size | 1 vCPU and 1 GiB of memory for each app instance. You can't choose a larger size. |
| App instances | One at a time, shared by all your apps. A serve app's running copy and each connect worker are one instance each. |
| Monthly compute | 100 vCPU-hours and 100 GiB-hours, shared by hosted apps, [Sandboxes](https://www.inngest.com/docs-markdown/sandboxes), and deploy builds |
| Reset | 00:00 UTC on the 1st of each month |
| Disk | 10 GiB for each instance |
| Image platform | `linux/amd64`. `inngest deploy` builds for it on any machine. |

#### One instance at a time

A free account runs one app instance at a time. When it's busy, steps for your other apps wait until it's free, and the dashboard can show that the run is waiting because workers are at capacity.

A running connect worker keeps the account's one instance. While it runs, your serve apps can't start. To free the instance, [stop or delete the connect app](./compute-connect.md#stop-or-delete-a-connect-app). A connect app with `replicas` above 1 doesn't fit in a free account.

#### Monthly compute

Hosted apps, Sandboxes, and the builds Inngest runs for your deploys all count toward the same 100 vCPU-hours and 100 GiB-hours a month. At the free size, 1 vCPU and 1 GiB, an instance uses both at the same rate: one hour of running uses one vCPU-hour and one GiB-hour.

How long that lasts depends on how your apps run:

| What runs | How it uses compute | 100 hours lasts |
| --- | --- | --- |
| A serve app | Only while its instance runs, including a short idle time before Inngest stops it | Depends on how much work it gets |
| One connect worker | All the time | About 4 days |

> **Callout:** A connect worker uses the month's free compute in about four days. After that, your serve apps, Sandboxes, and deploys stop too, until the 1st of the next month. See [Connect apps](./compute-connect.md#before-you-choose-connect).

#### When you reach the limit

When an account uses 100 vCPU-hours or 100 GiB-hours in a month, everything on Inngest compute stops until the 1st of the next month at 00:00 UTC:

- Inngest stops running app instances and Sandboxes.
- Steps for hosted apps can't run. Steps for a serve app fail instead of waiting.
- New deploys and new Sandboxes are refused with this error:

```text
This account has used its free compute allowance for the month: 100 vCPU-hours and 100 GiB-hours, shared by apps, sandboxes and builds. It resets on January 1 at 00:00 UTC.
```

Inngest checks usage every few minutes, so an account can go a few minutes past the limit before it stops. On the 1st, serve apps start again on their next step, and Inngest starts connect workers again within a few minutes. You don't need to deploy again.

### Paid plans

Limits for paid plans aren't final during early access. See [pricing](https://www.inngest.com/pricing) for compute rates, and ask through [Inngest support](https://app.inngest.com/support) or [support@inngest.com](mailto:support@inngest.com) about Inngest compute on a paid plan during early access.

### Machine size

`spec` in `inngest.toml` sets the machine for each instance. When you leave it out, Inngest uses 1 vCPU and 2048 MiB, or your plan's largest size if that's smaller. On a free account, that's 1 vCPU and 1024 MiB.

A `spec` above your plan's limit fails the deploy, and the error states your limit. On a free account, `spec = { cpu = 2, memory = 4096 }` fails with:

```text
spec.cpu = 2 and spec.memory = 4096 are more than this account allows, which is 1 vCPU and 1024 MiB of memory per instance; lower spec in inngest.toml or upgrade your plan
```

Lower `spec` or remove it.

## Notes

- Early access: Inngest compute is only available to select new accounts.
- It runs Inngest functions only. The app gets no public URL, so it cannot serve a website, an API, or a webhook endpoint.
- `inngest deploy` needs Inngest CLI 1.57.0 or newer; `secrets` needs CLI 1.59.0 or newer.
- Source: https://www.inngest.com/docs-markdown/durable-execution/deploying-functions/inngest-compute/limits (retrieved 2026-12-24)

## Related

- [Inngest compute](./compute.md)
- [Connect apps on Inngest compute](./compute-connect.md)
- [inngest deploy and inngest.toml](./compute-reference.md)
- [Troubleshooting Inngest compute](./compute-troubleshooting.md)
