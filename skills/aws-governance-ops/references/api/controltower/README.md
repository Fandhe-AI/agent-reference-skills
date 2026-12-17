# AWS Control Tower API (controltower)

| Name | Description | Path |
|---|---|---|
| `CreateLandingZone` | Creates a new landing zone. | [operations-1.md](operations-1.md#createlandingzone) |
| `DeleteLandingZone` | Decommissions a landing zone. | [operations-1.md](operations-1.md#deletelandingzone) |
| `DisableBaseline` | Disable an `EnabledBaseline` resource on the specified Target. | [operations-1.md](operations-1.md#disablebaseline) |
| `DisableControl` | This API call turns off a control. | [operations-1.md](operations-1.md#disablecontrol) |
| `EnableBaseline` | Enable (apply) a `Baseline` to a Target. | [operations-1.md](operations-1.md#enablebaseline) |
| `EnableControl` | This API call activates a control. | [operations-1.md](operations-1.md#enablecontrol) |
| `GetBaseline` | Retrieve details about an existing `Baseline` resource by specifying its identifier. | [operations-1.md](operations-1.md#getbaseline) |
| `GetBaselineOperation` | Returns the details of an asynchronous baseline operation, as initiated by any of these APIs: `EnableBaseline`, ... | [operations-1.md](operations-1.md#getbaselineoperation) |
| `GetControlOperation` | Returns the status of a particular `EnableControl` or `DisableControl` operation. | [operations-1.md](operations-1.md#getcontroloperation) |
| `GetEnabledBaseline` | Retrieve details of an `EnabledBaseline` resource by specifying its identifier. | [operations-1.md](operations-1.md#getenabledbaseline) |
| `GetEnabledControl` | Retrieves details about an enabled control. | [operations-1.md](operations-1.md#getenabledcontrol) |
| `GetLandingZone` | Returns details about the landing zone. | [operations-1.md](operations-1.md#getlandingzone) |
| `GetLandingZoneOperation` | Returns the status of the specified landing zone operation. | [operations-1.md](operations-1.md#getlandingzoneoperation) |
| `ListBaselines` | Returns a summary list of all available baselines. | [operations-1.md](operations-1.md#listbaselines) |
| `ListControlOperations` | Provides a list of operations in progress or queued. | [operations-1.md](operations-1.md#listcontroloperations) |
| `ListEnabledBaselines` | Returns a list of summaries describing `EnabledBaseline` resources. | [operations-1.md](operations-1.md#listenabledbaselines) |
| `ListEnabledControls` | Lists the controls enabled by Amazon Web Services Control Tower on the specified organizational unit and the accounts ... | [operations-1.md](operations-1.md#listenabledcontrols) |
| `ListLandingZoneOperations` | Lists all landing zone operations from the past 90 days. | [operations-1.md](operations-1.md#listlandingzoneoperations) |
| `ListLandingZones` | Returns the landing zone ARN for the landing zone deployed in your managed account. | [operations-1.md](operations-1.md#listlandingzones) |
| `ListTagsForResource` | Returns a list of tags associated with the resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ResetEnabledBaseline` | Re-enables an `EnabledBaseline` resource. | [operations-1.md](operations-1.md#resetenabledbaseline) |
| `ResetEnabledControl` | Resets an enabled control. | [operations-1.md](operations-1.md#resetenabledcontrol) |
| `ResetLandingZone` | This API call resets a landing zone. | [operations-1.md](operations-1.md#resetlandingzone) |
| `TagResource` | Applies tags to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateEnabledBaseline` | Updates an `EnabledBaseline` resource's applied parameters or version. | [operations-1.md](operations-1.md#updateenabledbaseline) |
| `UpdateEnabledControl` | Updates the configuration of an already enabled control. | [operations-1.md](operations-1.md#updateenabledcontrol) |
| `UpdateLandingZone` | This API call updates the landing zone. | [operations-1.md](operations-1.md#updatelandingzone) |
| Data types | Structures, unions, enums and errors referenced by the operations of `controltower`. | [shapes-1.md](shapes-1.md) |
