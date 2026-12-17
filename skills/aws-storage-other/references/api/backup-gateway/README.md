# AWS Backup Gateway API (backup-gateway)

| Name | Description | Path |
|---|---|---|
| `AssociateGatewayToServer` | Associates a backup gateway with your server. | [operations-1.md](operations-1.md#associategatewaytoserver) |
| `CreateGateway` | Creates a backup gateway. | [operations-1.md](operations-1.md#creategateway) |
| `DeleteGateway` | Deletes a backup gateway. | [operations-1.md](operations-1.md#deletegateway) |
| `DeleteHypervisor` | Deletes a hypervisor. | [operations-1.md](operations-1.md#deletehypervisor) |
| `DisassociateGatewayFromServer` | Disassociates a backup gateway from the specified server. | [operations-1.md](operations-1.md#disassociategatewayfromserver) |
| `GetBandwidthRateLimitSchedule` | Retrieves the bandwidth rate limit schedule for a specified gateway. | [operations-1.md](operations-1.md#getbandwidthratelimitschedule) |
| `GetGateway` | By providing the ARN (Amazon Resource Name), this API returns the gateway. | [operations-1.md](operations-1.md#getgateway) |
| `GetHypervisor` | This action requests information about the specified hypervisor to which the gateway will connect. | [operations-1.md](operations-1.md#gethypervisor) |
| `GetHypervisorPropertyMappings` | This action retrieves the property mappings for the specified hypervisor. | [operations-1.md](operations-1.md#gethypervisorpropertymappings) |
| `GetVirtualMachine` | By providing the ARN (Amazon Resource Name), this API returns the virtual machine. | [operations-1.md](operations-1.md#getvirtualmachine) |
| `ImportHypervisorConfiguration` | Connect to a hypervisor by importing its configuration. | [operations-1.md](operations-1.md#importhypervisorconfiguration) |
| `ListGateways` | Lists backup gateways owned by an Amazon Web Services account in an Amazon Web Services Region. | [operations-1.md](operations-1.md#listgateways) |
| `ListHypervisors` | Lists your hypervisors. | [operations-1.md](operations-1.md#listhypervisors) |
| `ListTagsForResource` | Lists the tags applied to the resource identified by its Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListVirtualMachines` | Lists your virtual machines. | [operations-1.md](operations-1.md#listvirtualmachines) |
| `PutBandwidthRateLimitSchedule` | This action sets the bandwidth rate limit schedule for a specified gateway. | [operations-1.md](operations-1.md#putbandwidthratelimitschedule) |
| `PutHypervisorPropertyMappings` | This action sets the property mappings for the specified hypervisor. | [operations-1.md](operations-1.md#puthypervisorpropertymappings) |
| `PutMaintenanceStartTime` | Set the maintenance start time for a gateway. | [operations-1.md](operations-1.md#putmaintenancestarttime) |
| `StartVirtualMachinesMetadataSync` | This action sends a request to sync metadata across the specified virtual machines. | [operations-1.md](operations-1.md#startvirtualmachinesmetadatasync) |
| `TagResource` | Tag the resource. | [operations-1.md](operations-1.md#tagresource) |
| `TestHypervisorConfiguration` | Tests your hypervisor configuration to validate that backup gateway can connect with the hypervisor and its resources. | [operations-1.md](operations-1.md#testhypervisorconfiguration) |
| `UntagResource` | Removes tags from the resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateGatewayInformation` | Updates a gateway's name. | [operations-1.md](operations-1.md#updategatewayinformation) |
| `UpdateGatewaySoftwareNow` | Updates the gateway virtual machine (VM) software. | [operations-1.md](operations-1.md#updategatewaysoftwarenow) |
| `UpdateHypervisor` | Updates a hypervisor metadata, including its host, username, and password. | [operations-1.md](operations-1.md#updatehypervisor) |
| Data types | Structures, unions, enums and errors referenced by the operations of `backup-gateway`. | [shapes-1.md](shapes-1.md) |
