---
source: https://docs.cloud.google.com/sap/docs/getting-support-gather-diagnostic-info
---

# Getting support for SAP on Google Cloud

What to gather and how to submit it to Cloud Customer Care, the diagnostic information for Terraform deployments of SAP systems, and best practices for SAP collaborative support. The sooner Customer Care receives the diagnostic information, the sooner it can start resolving the problem.

## Signature / Usage

### Submit the information to Customer Care

When you open a support case you can submit information as text (type or paste into the case entry form), as files up to 40 MB (attach to the case entry form), or, for files larger than 40 MB, by uploading them to a Cloud Storage bucket (Customer Care provides instructions when you open the case).

### Diagnostic information for Terraform configurations for SAP

For problems related to the Terraform configurations that Google Cloud provides for deploying SAP systems, gather:

- A complete and detailed description of the problem or error, including the current application or system state.
- The URL of the Google Cloud deployment guide that corresponds to the Terraform configuration you use (all guides: https://docs.cloud.google.com/sap/docs/tf-for-sap#supported_sap_solutions).
- The Terraform configuration you used for the deployment, after removing any plain text passwords.
- If `terraform apply` failed, the complete output. Alternatively, enable the Terraform debug mode, retry the deployment, and share the log file:
  1. In your terminal, go to the working directory of your Terraform configuration.
  2. Destroy your Terraform configuration. Caution: this removes the SAP resources deployed by that configuration; run it only to troubleshoot a failed deployment, never against a system in use.

     ```bash
     terraform destroy
     ```
  3. Set the environment variables:

     ```bash
     export TF_LOG=INFO
     export TF_LOG_PATH=tf_debug.log
     ```
  4. Run `terraform apply` to reproduce the issue.
  5. Share the `tf_debug.log` from the working directory. Check it for plain text passwords before you share it, as the source asks you to do for the Terraform configuration.
- If the deployed VM is available, the `/var/log/messages` file.

### Report an SAP incident (SAP product issues)

Best practices for SAP collaborative support when an issue appears specific to your SAP products:

- Report an incident from the Report an Incident section of SAP Product Support (https://support.sap.com/en/my-support/product-support.html#section_249481993). For the details to provide and the routing to the correct component, see [SAP Note 1296527 - How to create a support incident (contact SAP Product Support) - SAP ONE Support Launchpad](https://launchpad.support.sap.com/#/notes/1296527). SAP evaluates the ticket and, if it appears to be a Google Cloud infrastructure issue, transfers it to the Google Cloud component `BC-OP-LNX-GOOGLE` or `BC-OP-NT-GOOGLE`.
- For all incidents: provide a detailed description, include the results of your searches in the SAP knowledge base, attach relevant screen shots and logs, and confirm that your contact information (name, phone number, email address) is correct.
- Live channels: Expert Chat, Schedule an Expert, Schedule a Manager; AI-based Incident Solution Matching; the SAP Support Assistant ([SAP Note 2911451 - What is the Support Assistance feature and how do I use it to solve my issues faster?](https://launchpad.support.sap.com/#/notes/2911451)), which helps route the incident to the correct support team and check that all necessary logs are included.

### Request help from the SAP Customer Interaction Center (CIC)

You can contact the CIC 24 hours a day, 7 days a week, 365 days a year, by email (web form https://go.support.sap.com/contactus/#/email or `service@sap.com`; the source calls email the best way to start a support request), chat (https://go.support.sap.com/contactus/#/chat), or phone (https://support.sap.com/en/contact-us/phone.html). See [SAP Note 560499 - Customer Interaction Center: Hotline - Email - Chat](https://launchpad.support.sap.com/#/notes/560499). For status updates, priority increase or escalation see [SAP Note 67739 - Priority of Problem Incidents](https://launchpad.support.sap.com/#/notes/67739).

Have this information ready when you contact the CIC: business impact, financial impact, primary contact name, phone numbers, users impacted. For **High** and **Very High** priority incidents, add the Business Impact details directly to the incident ([SAP Note 1281633 - Speed Up Processing of a Customer Incident](https://launchpad.support.sap.com/#/notes/1281633)).

## Options / Props

### Diagnostic information pages by product

| Product / service | Page |
| --- | --- |
| SAP workload performance | [diag-info-performance.md](./diag-info-performance.md) |
| HA clusters on SLES and RHEL | [diag-info-ha-clusters.md](./diag-info-ha-clusters.md) |
| Google Cloud's Agent for SAP | https://docs.cloud.google.com/sap/docs/agent-for-sap/latest/getting-support-diag-info |
| Terraform configurations for SAP | this page |
| Deployment Manager templates for SAP | https://docs.cloud.google.com/sap/docs/getting-support-diag-info-dmt (not collected) |
| SAP on Bare Metal Solution | https://docs.cloud.google.com/sap/docs/getting-support-diag-info-sap-bms (not collected) |
| BigQuery Connector for SAP | https://docs.cloud.google.com/sap/docs/bq-connector/latest/getting-support-diag-info |
| ABAP SDK for Google Cloud | https://docs.cloud.google.com/sap/docs/abap-sdk/latest/getting-support-diag-info |

### SAP live support channels

| Channel | Details in the source |
| --- | --- |
| Expert Chat | Live chat with an SAP Product Support expert; best for medium or high priority issues; screen sharing; the chat is converted into a support incident. Open from the Expert Chat tile in the SAP ONE Support launchpad ([SAP Note 2213344 - Starting an Expert Chat with SAP Support](https://launchpad.support.sap.com/#/notes/2213344)). |
| Schedule an Expert | Screen-sharing session with the engineer working on your incident, for low, medium, and high priority incidents; book at least 24 hours in advance ([SAP Note 2476729 - How to book a Schedule an Expert session](https://launchpad.support.sap.com/#/notes/2476729)). |
| Schedule a Manager (SaM) | Speak with the component support manager on high priority incidents. The incident must be created at least 48 hours before the SaM request and must be an SAP L1 Support case (not SAP L2 Development); not possible when the status is "customer action" or "solution provided"; appointments need at least 2 hours lead time. See [SAP Note 2886006](https://launchpad.support.sap.com/#/notes/2886006), [SAP Note 2854599](https://launchpad.support.sap.com/#/notes/2854599), [SAP Note 2886040](https://launchpad.support.sap.com/#/notes/2886040). |

## Notes

- Source: https://docs.cloud.google.com/sap/docs/getting-support-gather-diagnostic-info (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/getting-support-diag-info-tf-config (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/sap/docs/getting-support-from-sap (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Merged page: three source pages (the diagnostic-information index, the Terraform configuration page, and the SAP collaborative support page) are combined here.
- SAP Notes need an SAP login; their contents are not described beyond the source's own sentence.
- The IMPORTANT box in the SAP support source says to contact the SAP CIC as many times as you need; the more you contact the CIC, the more priority is attached to the incident in the support representative's queue; follow up with the CIC if the representative does not respond in a reasonable time after you add a status update.
- Excluded pages (not collected): https://docs.cloud.google.com/sap/docs/getting-support-diag-info-dmt and https://docs.cloud.google.com/sap/docs/getting-support-diag-info-sap-bms . Deployment Manager is covered by the `gcp-iac` skill.
- `terraform destroy` removes the resources of the configuration, so run it only against the deployment you are troubleshooting and not against a production system in use.

## Related

- [diag-info-performance.md](./diag-info-performance.md)
- [diag-info-ha-clusters.md](./diag-info-ha-clusters.md)
- [known-issues.md](./known-issues.md)
