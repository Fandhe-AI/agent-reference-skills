# AWS Systems Manager Incident Manager API (ssm-incidents)

| Name | Description | Path |
|---|---|---|
| `BatchGetIncidentFindings` | Retrieves details about all specified findings for an incident, including descriptive details about each finding. | [operations-1.md](operations-1.md#batchgetincidentfindings) |
| `CreateReplicationSet` | A replication set replicates and encrypts your data to the provided Regions with the provided KMS key. | [operations-1.md](operations-1.md#createreplicationset) |
| `CreateResponsePlan` | Creates a response plan that automates the initial response to incidents. | [operations-1.md](operations-1.md#createresponseplan) |
| `CreateTimelineEvent` | Creates a custom timeline event on the incident details page of an incident record. | [operations-1.md](operations-1.md#createtimelineevent) |
| `DeleteIncidentRecord` | Delete an incident record from Incident Manager. | [operations-1.md](operations-1.md#deleteincidentrecord) |
| `DeleteReplicationSet` | Deletes all Regions in your replication set. | [operations-1.md](operations-1.md#deletereplicationset) |
| `DeleteResourcePolicy` | Deletes the resource policy that Resource Access Manager uses to share your Incident Manager resource. | [operations-1.md](operations-1.md#deleteresourcepolicy) |
| `DeleteResponsePlan` | Deletes the specified response plan. | [operations-1.md](operations-1.md#deleteresponseplan) |
| `DeleteTimelineEvent` | Deletes a timeline event from an incident. | [operations-1.md](operations-1.md#deletetimelineevent) |
| `GetIncidentRecord` | Returns the details for the specified incident record. | [operations-1.md](operations-1.md#getincidentrecord) |
| `GetReplicationSet` | Retrieve your Incident Manager replication set. | [operations-1.md](operations-1.md#getreplicationset) |
| `GetResourcePolicies` | Retrieves the resource policies attached to the specified response plan. | [operations-1.md](operations-1.md#getresourcepolicies) |
| `GetResponsePlan` | Retrieves the details of the specified response plan. | [operations-1.md](operations-1.md#getresponseplan) |
| `GetTimelineEvent` | Retrieves a timeline event based on its ID and incident record. | [operations-1.md](operations-1.md#gettimelineevent) |
| `ListIncidentFindings` | Retrieves a list of the IDs of findings, plus their last modified times, that have been identified for a specified ... | [operations-1.md](operations-1.md#listincidentfindings) |
| `ListIncidentRecords` | Lists all incident records in your account. | [operations-1.md](operations-1.md#listincidentrecords) |
| `ListRelatedItems` | List all related items for an incident record. | [operations-1.md](operations-1.md#listrelateditems) |
| `ListReplicationSets` | Lists details about the replication set configured in your account. | [operations-1.md](operations-1.md#listreplicationsets) |
| `ListResponsePlans` | Lists all response plans in your account. | [operations-1.md](operations-1.md#listresponseplans) |
| `ListTagsForResource` | Lists the tags that are attached to the specified response plan or incident. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTimelineEvents` | Lists timeline events for the specified incident record. | [operations-1.md](operations-1.md#listtimelineevents) |
| `PutResourcePolicy` | Adds a resource policy to the specified response plan. | [operations-1.md](operations-1.md#putresourcepolicy) |
| `StartIncident` | Used to start an incident from CloudWatch alarms, EventBridge events, or manually. | [operations-1.md](operations-1.md#startincident) |
| `TagResource` | Adds a tag to a response plan. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateDeletionProtection` | Update deletion protection to either allow or deny deletion of the final Region in a replication set. | [operations-1.md](operations-1.md#updatedeletionprotection) |
| `UpdateIncidentRecord` | Update the details of an incident record. | [operations-1.md](operations-1.md#updateincidentrecord) |
| `UpdateRelatedItems` | Add or remove related items from the related items tab of an incident record. | [operations-1.md](operations-1.md#updaterelateditems) |
| `UpdateReplicationSet` | Add or delete Regions from your replication set. | [operations-1.md](operations-1.md#updatereplicationset) |
| `UpdateResponsePlan` | Updates the specified response plan. | [operations-1.md](operations-1.md#updateresponseplan) |
| `UpdateTimelineEvent` | Updates a timeline event. | [operations-1.md](operations-1.md#updatetimelineevent) |
| Data types | Structures, unions, enums and errors referenced by the operations of `ssm-incidents`. | [shapes-1.md](shapes-1.md) |
