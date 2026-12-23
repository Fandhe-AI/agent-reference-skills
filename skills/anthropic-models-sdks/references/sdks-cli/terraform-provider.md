<!-- source: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform / last verified: 2026-12-23 -->

# Terraform provider

Install the Anthropic Terraform provider (`anthropics/anthropic`), sign in, and apply a first configuration. It manages Claude Platform resources (workspaces, agents, environments, and similar) as code, through the usual review, plan, and apply workflow. The provider is in beta: resource types and their arguments can change.

## Signature / Usage

Requirements: Terraform 1.11 or later, the `ant` CLI, and for Managed Agents resources an organization with access to Claude Managed Agents. `terraform init` installs the provider from the Terraform Registry. `anthropics/anthropic` is the only official source address.

```hcl
terraform {
  required_providers {
    anthropic = {
      source = "anthropics/anthropic"
    }
  }
}

variable "organization_id" {
  type = string
}

# Pins this configuration to one organization. Every plan verifies
# that the credentials belong to it, and refuses to proceed otherwise.
provider "anthropic" {
  organization_id = var.organization_id
}
```

The quickstart environment and agent (based on the `managed-agents/quickstart` example in the provider's repository):

```hcl
# Where the agent's tools run: an isolated cloud container. Limited
# networking with package managers allowed lets it reach package
# registries and code hosts only.
resource "anthropic_beta_environment" "sandbox" {
  name        = "quickstart"
  description = "Cloud sandbox for the quickstart agent."

  config = {
    cloud = {
      networking = {
        limited = {
          allow_package_managers = true
        }
      }
    }
  }
}

# An agent bundles a model, a system prompt, and tools. Every change
# publishes a new server-side version, and `version` is exported for
# pinning.
resource "anthropic_beta_agent" "assistant" {
  name        = "quickstart-assistant"
  description = "General-purpose assistant with the built-in toolset."

  model = {
    id = "claude-opus-5-6"
  }

  system = "You are a concise, careful assistant."

  # The environment's limited networking applies to web search and web
  # fetch too. With no `allowed_hosts`, they would return no pages or
  # search results, so they're turned off.
  tools = [
    {
      agent_toolset_20260401 = {
        configs = [
          { web_search = { enabled = false } },
          { web_fetch = { enabled = false } },
        ]
      }
    },
  ]
}

output "agent_id" {
  value = anthropic_beta_agent.assistant.id
}

output "environment_id" {
  value = anthropic_beta_environment.sandbox.id
}
```

Sign in and apply (find the organization ID in the Claude Console Organization settings, or in the output of `ant auth status`):

```bash
ant auth login
export TF_VAR_organization_id="00000000-0000-0000-0000-000000000000"

terraform init
terraform plan
terraform apply
```

## Notes

- Source: https://platform.claude.com/docs/en/cli-sdks-libraries/sdks/terraform (retrieved 2026-12-23). The Terraform Registry lists provider version 0.5.1 at https://registry.terraform.io/providers/anthropics/anthropic/latest/docs; repository: https://github.com/anthropics/terraform-provider-anthropic.
- This is the Terraform provider for the Claude API platform; it is distinct from `ant apply` (see `cli-apply.md`), which syncs file-based resource definitions through the `ant` CLI. The Managed Agents resource types themselves are covered by `anthropic-managed-agents`.
- Upgrading from 0.1.0 (breaking in 0.2.0): settings that were strings are now objects, for example `effort = { high = {} }` and `permission_policy = { always_ask = {} }`. A comparison such as `model.effort == "high"` gives no error and is always `false` (it becomes `model.effort.high != null`), so read the first plan before applying. State upgrades by itself; don't use `-refresh=false` on the first `apply`, and there is no way back to 0.1.0 after that apply (keep a copy of state). Also in 0.2.0, an omitted toolset `permission_policy` now means the default (`always_allow` for `agent_toolset_20260401`, which can loosen a policy).
- 0.3.0 moves beta telemetry destination errors under `delivery_health.traces` and adds the non-beta `anthropic_telemetry_destination`; switching from the beta type needs a `moved` block (Terraform 1.8 or later), without which the plan destroys and recreates the destination.
- 0.4.0 to 0.5.1: skills, RBAC groups and group members leave beta (switch type, remove `betas` from a skill, add `moved`), workspaces and telemetry destinations work with `platform = "google_cloud"`, and list data sources now return every item instead of stopping at 1,000 (review the next plan if a `for_each` or `count` uses one).
- Changelog: https://github.com/anthropics/terraform-provider-anthropic/blob/main/CHANGELOG.md (retrieved 2026-12-23).
- `ant auth login` saves a profile that the provider uses. Remove `ANTHROPIC_API_KEY` / `ANTHROPIC_AUTH_TOKEN` from the shell with `unset` first, because either variable overrides a login.
- After the first apply, `terraform plan` should report `No changes`; otherwise report it as a bug in the provider repository. Commit the lock file to choose when to adopt beta changes.
- Deletion protection is on by default, so `terraform destroy` stops with an error until `deletion_protection = false` is applied on both resource blocks; destroy then deletes the environment and archives the agent.
- The official site has three more provider pages that are not transcribed here: authentication (pipelines, terminals, several identities), behavior (credential lookup order, what destroy does, state contents), and operations (imports, safe state, logs, pinning the provider release).

## Related

- [CLI authentication options](./cli-authentication.md)
- [Manage resources as code with ant apply](./cli-apply.md)
- [SDKs, CLI, and libraries](./overview.md)
