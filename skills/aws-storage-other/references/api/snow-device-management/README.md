# AWS Snow Device Management API (snow-device-management)

| Name | Description | Path |
|---|---|---|
| `CancelTask` | Sends a cancel request for a specified task. | [operations-1.md](operations-1.md#canceltask) |
| `CreateTask` | Instructs one or more devices to start a task, such as unlocking or rebooting. | [operations-1.md](operations-1.md#createtask) |
| `DescribeDevice` | Checks device-specific information, such as the device type, software version, IP addresses, and lock status. | [operations-1.md](operations-1.md#describedevice) |
| `DescribeDeviceEc2Instances` | Checks the current state of the Amazon EC2 instances. | [operations-1.md](operations-1.md#describedeviceec2instances) |
| `DescribeExecution` | Checks the status of a remote task running on one or more target devices. | [operations-1.md](operations-1.md#describeexecution) |
| `DescribeTask` | Checks the metadata for a given task on a device. | [operations-1.md](operations-1.md#describetask) |
| `ListDeviceResources` | Returns a list of the Amazon Web Services resources available for a device. | [operations-1.md](operations-1.md#listdeviceresources) |
| `ListDevices` | Returns a list of all devices on your Amazon Web Services account that have Amazon Web Services Snow Device Management ... | [operations-1.md](operations-1.md#listdevices) |
| `ListExecutions` | Returns the status of tasks for one or more target devices. | [operations-1.md](operations-1.md#listexecutions) |
| `ListTagsForResource` | Returns a list of tags for a managed device or task. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTasks` | Returns a list of tasks that can be filtered by state. | [operations-1.md](operations-1.md#listtasks) |
| `TagResource` | Adds or replaces tags on a device or task. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag from a device or task. | [operations-1.md](operations-1.md#untagresource) |
| Data types | Structures, unions, enums and errors referenced by the operations of `snow-device-management`. | [shapes-1.md](shapes-1.md) |
