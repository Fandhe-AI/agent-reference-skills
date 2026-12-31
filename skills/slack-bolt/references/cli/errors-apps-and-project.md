---
source: https://docs.slack.dev/tools/slack-cli/reference/errors
---

# CLI errors: apps, manifest, project, CLI and server

Error codes about app records, project files, hooks, updates and general requests.

## Signature / Usage

Commands the remediations point to:

```shell
slack init
slack doctor
slack upgrade
slack app link
```

## Options / Props

| Code | Meaning | Fix |
| --- | --- | --- |
| `add_app_to_project_error` | App info not saved to the project | — |
| `app_add_error` | New app not created | — |
| `app_add_exists` | Team already has an app | — |
| `app_auth_team_mismatch` | `--app` and `--team` disagree | Try another combination |
| `app_create_error` / `failed_creating_app` | App creation failed | — |
| `app_delete_error` | Delete failed | — |
| `cannot_delete_app` | App cannot be deleted | If installed, `slack uninstall` first |
| `uninstall_required` | Uninstall before deleting | `slack uninstall`, then delete |
| `uninstall_halted` | Uninstall interrupted | — |
| `app_deploy_error` | Deploy failed | — |
| `app_deploy_function_runtime_not_slack` | No Slack deploy when `runOnSlack` is false | Bolt: add a `deploy` hook; otherwise `slack run` |
| `app_not_hosted` | App not configured for Slack hosting | Deploy a workflow app (ROSI) |
| `app_hosted` | App is Run on Slack | — |
| `app_directory_access_error` | App directory unreachable | — |
| `app_flag_required` | `--app` needed | `--app <app_id>` |
| `invalid_app_flag` | Bad `--app` value | `local`, `deployed` or an app ID |
| `invalid_app_id` | App ID wrong for this user and workspace | Check workspace and permissions |
| `invalid_app` | App missing, or the manifest would be invalid | — |
| `app_found` | An app was found | — |
| `app_not_found` | App not found | — |
| `app_not_eligible` | App not eligible for this API | — |
| `app_not_installed` | App must be installed on the team | — |
| `app_install_error` | Install failed | — |
| `app_not_org_ready` | Org install needs `org_deploy_enabled` true | Set it under `settings`, or create on a workspace and `slack app link` |
| `app_remove_error` | Removal failed | — |
| `app_rename_app` | Rename failed | — |
| `apps_list_error` | App list unavailable | — |
| `default_app_access_error` | Default app unreachable | — |
| `default_app_setting_error` | Could not set default app | — |
| `no_app_selected` | No app selected | — |
| `local_app_not_found` | Local app not found | — |
| `local_app_not_supported` | Command cannot use a local app | — |
| `deployed_app_not_supported` | Command cannot use a deployed app | — |
| `local_app_removal_error` | Local app not removed | — |
| `local_app_run_error` | Local run failed | — |
| `local_app_run_clean_exit` | Local run exited cleanly | — |
| `published_app_only` | Only for published app IDs | — |
| `hosted_apps_disallow_user_scopes` | Hosted apps lack user scopes | — |
| `app_manifest_access_error` | Manifest unreadable | — |
| `app_manifest_compare_error` | Manifest comparison failed | — |
| `app_manifest_create_error` | Manifest creation failed | — |
| `app_manifest_generate_error` | Project did not produce a manifest | Check the directory and compile errors |
| `app_manifest_update_error` | Manifest not updated | — |
| `app_manifest_validate_error` | Manifest invalid | — |
| `invalid_manifest` | Manifest fails the schema | See the additional errors field |
| `failed_export` | Manifest export failed | — |
| `yaml_error` | Manifest YAML parse error | — |
| `invalid_manifest_source` | No manifest at the source | `manifest.source` = `remote` or `local` in `.slack/config.json` |
| `project_config_manifest_source_error` | Invalid manifest source | Same fix |
| `project_config_id_not_found` | `project_id` missing in project config | — |
| `project_file_update_error` | Project files not updated | — |
| `project_compilation_error` | Code did not compile | — |
| `invalid_app_directory` | Not a valid project (needs `.slack/hooks.json`) | `slack init` |
| `invalid_slack_project_directory` | Current directory is not a project | `cd` into one |
| `hooks_json_location_error` | Hooks file missing | Add `.slack/hooks.json` |
| `sdk_config_load_error` | Reading hooks or `get-hooks` failed | `slack doctor` |
| `sdk_hook_invocation_failed` | A hook returned an error | `slack doctor` |
| `sdk_hook_not_found` | Hook script not found | Create `hooks.json` (`slack init`); install hook dependencies if manual |
| `slack_json_location_error` | `slack.json` deprecated | Move to `.slack/hooks.json` |
| `slack_slack_json_location_error` | `.slack/slack.json` deprecated | Move to `.slack/hooks.json` |
| `cli_config_location_error` | `.slack/cli.json` unsupported | Move to `.slack/hooks.json` |
| `cli_config_invalid` | Invalid configuration | Check `config.json` |
| `cli_read_error` | Configuration unreadable | Check `config.json` |
| `system_config_id_not_found` | `system_id` missing in system config | — |
| `home_directory_access_failed` | Cannot use `.slack/` in home | Check permissions |
| `cli_autoupdate_error` | Auto-update failed | Install the latest manually |
| `cli_update_check_error` | Update check failed | Check network |
| `cli_update_required` | API needs a newer CLI | `slack upgrade` |
| `dotenv_file_already_exists` | `.env` exists | — |
| `dotenv_file_parse_error` | `.env` parse failed | — |
| `dotenv_file_read_error` | `.env` read failed | — |
| `dotenv_file_write_error` | `.env` write failed | — |
| `dotenv_placeholder_not_found` | No `.env` template | — |
| `dotenv_var_marshal_error` | Variable marshalling failed | — |
| `deno_not_found` | Deno missing | Install Deno |
| `runtime_not_found` | Hook runtime missing | Install the runtime |
| `runtime_not_supported` | SDK runtime unsupported | — |
| `os_not_supported` | OS unsupported | — |
| `system_requirements_failed` | Requirements not verified | — |
| `git_not_found` | Git missing | Install Git |
| `git_clone_error` | Clone failed | — |
| `git_zip_download_error` | Zip download failed | — |
| `subdir_not_found` | Subdirectory not in template | — |
| `template_path_not_found` | No template at path | — |
| `sample_create_error` | Sample app not created | — |
| `untrusted_source` | Unknown or untrusted author | Stop and review the author, the repository and its code, including `.slack/hooks.json`; continue with `--force` only if you trust them |
| `experiment_required` | Needs an experiment enabled | — |
| `missing_experiment` | Experiment not toggled on | — |
| `mismatched_flags` | Flags conflict | — |
| `invalid_flag` | Bad flag value | — |
| `missing_flag` | Flag needs an argument | — |
| `missing_input` | Required value missing | — |
| `missing_options` | Nothing to select | — |
| `prompt_error` | Prompt failed | — |
| `process_interrupted` | Interrupt signal | — |
| `missing_app_team_id` | `team_id` required | — |
| `invalid_args` | Missing or invalid arguments | — |
| `invalid_arguments` | Invalid API parameters | — |
| `invalid_parameters` | Bad `slack_cli_version` | — |
| `invalid_semver` | Not semantic versioning | — |
| `unable_to_parse_json` | Value is not a JSON object | — |
| `invalid_blocks` | Not valid Block Kit | JSON array, or object with `blocks` |
| `documentation_generation_failed` | Docs generation failed | — |
| `http_request_failed` | HTTP request failed | — |
| `http_response_invalid` | Bad server response | — |
| `insecure_request` | Method not called with `POST` | — |
| `method_not_supported` | API method unsupported | — |
| `unknown_method` | Method missing or not permitted | — |
| `ratelimited` | Too many calls | — |
| `internal_error` | Platform internal error | Contact support |
| `invalid_s3_key` | Internal error | Contact support |
| `feedback_name_invalid` | Bad feedback name | `slack feedback --help` |
| `feedback_name_required` | Feedback name needed | Source says pass `--name` or drop `--no-prompt`; neither is a documented `feedback` flag |
| `feedback_not_sent` | Feedback not delivered | Try `slack feedback` again or contact support |
| `invalid_field_name` | Field names: `a-z0-9_`, 1-64 chars | — |
| `too_many_fields` | Too many feedback fields | Send fewer |
| `survey_config_not_found` | Survey config missing | — |

## Notes

- `untrusted_source` guards against running someone else's template code and hooks. The official remediation also offers `trust_unknown_sources: true` in `config.json`; that turns the warning off for every later source, so leave it unset.

## Related

- [Auth errors](./errors-auth-and-access.md)
- [Trigger and platform errors](./errors-triggers-and-platform.md)
- [hooks](./hooks.md)
