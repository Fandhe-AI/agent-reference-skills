# cli-high-level-commands

| Name | Description | Path |
| --- | --- | --- |
| agent-toolkit | The Agent Toolkit for AWS gives AI coding agents the tools, knowledge, and guardrails they need to build, deploy, and manage applications on AWS. | [agent-toolkit.md](./agent-toolkit.md) |
| agent-toolkit add-skill | Download and install an AWS skill to detected AI coding agents. | [agent-toolkit-add-skill.md](./agent-toolkit-add-skill.md) |
| agent-toolkit check-skill-updates | Check installed AWS skills for available updates. | [agent-toolkit-check-skill-updates.md](./agent-toolkit-check-skill-updates.md) |
| agent-toolkit get-skill-file | Retrieve the contents of a single file from a skill. | [agent-toolkit-get-skill-file.md](./agent-toolkit-get-skill-file.md) |
| agent-toolkit get-skill-metadata | Retrieves metadata for a skill, including its version, description, categories, and file list. | [agent-toolkit-get-skill-metadata.md](./agent-toolkit-get-skill-metadata.md) |
| agent-toolkit list-available-skills | Lists skills available in the remote catalog. | [agent-toolkit-list-available-skills.md](./agent-toolkit-list-available-skills.md) |
| agent-toolkit list-installed-skills | List AWS skills that were previously installed by the `aws agent-toolkit` commands. | [agent-toolkit-list-installed-skills.md](./agent-toolkit-list-installed-skills.md) |
| agent-toolkit remove-skill | Remove a previously installed AWS skill from detected agents. | [agent-toolkit-remove-skill.md](./agent-toolkit-remove-skill.md) |
| agent-toolkit search-skills | Searches the remote catalog for skills matching a query. | [agent-toolkit-search-skills.md](./agent-toolkit-search-skills.md) |
| agent-toolkit update-skill | Update installed AWS skills to the latest version. | [agent-toolkit-update-skill.md](./agent-toolkit-update-skill.md) |
| cli-dev | Internal commands for AWS CLI development. | [cli-dev.md](./cli-dev.md) |
| configure | Configure AWS CLI options. | [configure.md](./configure.md) |
| configure add-model | Adds a service JSON model to the appropriate location in ~/.aws/models. | [configure-add-model.md](./configure-add-model.md) |
| configure agent-toolkit | Set up AI coding agents with AWS skills and the AWS MCP Server. | [configure-agent-toolkit.md](./configure-agent-toolkit.md) |
| configure export-credentials | Export credentials in various formats. | [configure-export-credentials.md](./configure-export-credentials.md) |
| configure get | Get a configuration value from the config file. | [configure-get.md](./configure-get.md) |
| configure import | Import CSV credentials generated from the AWS web console. | [configure-import.md](./configure-import.md) |
| configure list | Lists the profile, access key, secret key, and region configuration information used for the specified profile. | [configure-list.md](./configure-list.md) |
| configure list-profiles | List the profiles available to the AWS CLI. | [configure-list-profiles.md](./configure-list-profiles.md) |
| configure mfa-login | This command gets temporary AWS security credentials for use with the AWS CLI and SDK, and places them in an AWS profile. | [configure-mfa-login.md](./configure-mfa-login.md) |
| configure set | Set a configuration value from the config file. | [configure-set.md](./configure-set.md) |
| configure sso | The `aws configure sso` command interactively prompts for the configuration values required to create a profile that sources temporary AWS credentials from AWS IAM Identity Center. | [configure-sso.md](./configure-sso.md) |
| configure sso-session | The `aws configure sso-session` command interactively prompts for the configuration values required to create a SSO session. | [configure-sso-session.md](./configure-sso-session.md) |
| ddb | High level DynamoDB commands. | [ddb.md](./ddb.md) |
| ddb put | `put` puts one or more items into a table. | [ddb-put.md](./ddb-put.md) |
| ddb select | `select` searches a table or index. | [ddb-select.md](./ddb-select.md) |
| history | Commands to interact with the history of AWS CLI commands ran over time. | [history.md](./history.md) |
| history list | Shows a list of previously run commands and their command_ids. | [history-list.md](./history-list.md) |
| history show | Shows the various events related to running a specific CLI command. | [history-show.md](./history-show.md) |
| importexport | AWS Import/Export accelerates transferring large amounts of data between the AWS cloud and portable storage devices that you mail to us. | [importexport.md](./importexport.md) |
| importexport cancel-job | This operation cancels a specified job. | [importexport-cancel-job.md](./importexport-cancel-job.md) |
| importexport create-job | This operation initiates the process of scheduling an upload or download of your data. | [importexport-create-job.md](./importexport-create-job.md) |
| importexport get-shipping-label | This operation generates a pre-paid UPS shipping label that you will use to ship your device to AWS for processing. | [importexport-get-shipping-label.md](./importexport-get-shipping-label.md) |
| importexport get-status | This operation returns information about a job, including where the job is in the processing pipeline, the status of the results, and the signature value associated with the job. | [importexport-get-status.md](./importexport-get-status.md) |
| importexport list-jobs | This operation returns the jobs associated with the requester. | [importexport-list-jobs.md](./importexport-list-jobs.md) |
| importexport update-job | You use this operation to change the parameters specified in the original manifest file by supplying a new manifest file. | [importexport-update-job.md](./importexport-update-job.md) |
| login | Login for local development using AWS Management Console credentials. | [login.md](./login.md) |
| logout | Clears cached login credentials for the specified profile. | [logout.md](./logout.md) |
| s3 | This section explains prominent concepts and notations in the set of high-level S3 commands provided. | [s3.md](./s3.md) |
| s3 cp | Copies a local file or S3 object to another location locally or in S3. | [s3-cp.md](./s3-cp.md) |
| s3 ls | List S3 objects and common prefixes under a prefix or all S3 buckets. | [s3-ls.md](./s3-ls.md) |
| s3 mb | Creates an S3 bucket. | [s3-mb.md](./s3-mb.md) |
| s3 mv | Moves a local file or S3 object to another location locally or in S3. | [s3-mv.md](./s3-mv.md) |
| s3 presign | Generate a pre-signed URL for an Amazon S3 object. | [s3-presign.md](./s3-presign.md) |
| s3 rb | Deletes an empty S3 bucket. | [s3-rb.md](./s3-rb.md) |
| s3 rm | Deletes an S3 object. | [s3-rm.md](./s3-rm.md) |
| s3 sync | Syncs directories and S3 prefixes. | [s3-sync.md](./s3-sync.md) |
| s3 website | Set the website configuration for a bucket. | [s3-website.md](./s3-website.md) |
| sdb | Amazon SimpleDB is a web service providing the core database functions of data indexing and querying in the cloud. | [sdb.md](./sdb.md) |
| sdb batch-delete-attributes | Performs multiple DeleteAttributes operations in a single call, which reduces round trips and latencies. | [sdb-batch-delete-attributes.md](./sdb-batch-delete-attributes.md) |
| sdb batch-put-attributes | The `BatchPutAttributes` operation creates or replaces attributes within one or more items. | [sdb-batch-put-attributes.md](./sdb-batch-put-attributes.md) |
| sdb create-domain | The `CreateDomain` operation creates a new domain. | [sdb-create-domain.md](./sdb-create-domain.md) |
| sdb delete-attributes | Deletes one or more attributes associated with an item. | [sdb-delete-attributes.md](./sdb-delete-attributes.md) |
| sdb delete-domain | The `DeleteDomain` operation deletes a domain. | [sdb-delete-domain.md](./sdb-delete-domain.md) |
| sdb domain-metadata | Returns information about the domain, including when the domain was created, the number of items and attributes in the domain, and the size of the attribute names and values. | [sdb-domain-metadata.md](./sdb-domain-metadata.md) |
| sdb get-attributes | Returns all of the attributes associated with the specified item. | [sdb-get-attributes.md](./sdb-get-attributes.md) |
| sdb list-domains | The `ListDomains` operation lists all domains associated with the Access Key ID. | [sdb-list-domains.md](./sdb-list-domains.md) |
| sdb put-attributes | The PutAttributes operation creates or replaces attributes in an item. | [sdb-put-attributes.md](./sdb-put-attributes.md) |
| sdb select | The `Select` operation returns a set of attributes for `ItemNames` that match the select expression. | [sdb-select.md](./sdb-select.md) |
| signup | Create an AWS account and sign in to it. | [signup.md](./signup.md) |
| update | Update the AWS CLI to the latest version. | [update.md](./update.md) |
