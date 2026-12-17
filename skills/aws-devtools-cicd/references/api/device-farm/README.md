# AWS Device Farm API (device-farm)

| Name | Description | Path |
|---|---|---|
| `CreateDevicePool` | Creates a device pool. | [operations-1.md](operations-1.md#createdevicepool) |
| `CreateInstanceProfile` | Creates a profile that can be applied to one or more private fleet device instances. | [operations-1.md](operations-1.md#createinstanceprofile) |
| `CreateNetworkProfile` | Creates a network profile. | [operations-1.md](operations-1.md#createnetworkprofile) |
| `CreateProject` | Creates a project. | [operations-1.md](operations-1.md#createproject) |
| `CreateRemoteAccessSession` | Specifies and starts a remote access session. | [operations-1.md](operations-1.md#createremoteaccesssession) |
| `CreateTestGridProject` | Creates a Selenium testing project. | [operations-1.md](operations-1.md#createtestgridproject) |
| `CreateTestGridUrl` | Creates a signed, short-term URL that can be passed to a Selenium `RemoteWebDriver` constructor. | [operations-1.md](operations-1.md#createtestgridurl) |
| `CreateUpload` | Uploads an app or test scripts. | [operations-1.md](operations-1.md#createupload) |
| `CreateVPCEConfiguration` | Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint. | [operations-1.md](operations-1.md#createvpceconfiguration) |
| `DeleteDevicePool` | Deletes a device pool given the pool ARN. | [operations-1.md](operations-1.md#deletedevicepool) |
| `DeleteInstanceProfile` | Deletes a profile that can be applied to one or more private device instances. | [operations-1.md](operations-1.md#deleteinstanceprofile) |
| `DeleteNetworkProfile` | Deletes a network profile. | [operations-1.md](operations-1.md#deletenetworkprofile) |
| `DeleteProject` | Deletes an AWS Device Farm project, given the project ARN. | [operations-1.md](operations-1.md#deleteproject) |
| `DeleteRemoteAccessSession` | Deletes a completed remote access session and its results. | [operations-1.md](operations-1.md#deleteremoteaccesssession) |
| `DeleteRun` | Deletes the run, given the run ARN. | [operations-1.md](operations-1.md#deleterun) |
| `DeleteTestGridProject` | Deletes a Selenium testing project and all content generated under it. | [operations-1.md](operations-1.md#deletetestgridproject) |
| `DeleteUpload` | Deletes an upload given the upload ARN. | [operations-1.md](operations-1.md#deleteupload) |
| `DeleteVPCEConfiguration` | Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint. | [operations-1.md](operations-1.md#deletevpceconfiguration) |
| `GetAccountSettings` | Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account. | [operations-1.md](operations-1.md#getaccountsettings) |
| `GetDevice` | Gets information about a unique device type. | [operations-1.md](operations-1.md#getdevice) |
| `GetDeviceInstance` | Returns information about a device instance that belongs to a private device fleet. | [operations-1.md](operations-1.md#getdeviceinstance) |
| `GetDevicePool` | Gets information about a device pool. | [operations-1.md](operations-1.md#getdevicepool) |
| `GetDevicePoolCompatibility` | Gets information about compatibility with a device pool. | [operations-1.md](operations-1.md#getdevicepoolcompatibility) |
| `GetInstanceProfile` | Returns information about the specified instance profile. | [operations-1.md](operations-1.md#getinstanceprofile) |
| `GetJob` | Gets information about a job. | [operations-1.md](operations-1.md#getjob) |
| `GetNetworkProfile` | Returns information about a network profile. | [operations-1.md](operations-1.md#getnetworkprofile) |
| `GetOfferingStatus` | Gets the current status and future status of all offerings purchased by an AWS account. | [operations-1.md](operations-1.md#getofferingstatus) |
| `GetProject` | Gets information about a project. | [operations-1.md](operations-1.md#getproject) |
| `GetRemoteAccessSession` | Returns a link to a currently running remote access session. | [operations-1.md](operations-1.md#getremoteaccesssession) |
| `GetRun` | Gets information about a run. | [operations-1.md](operations-1.md#getrun) |
| `GetSuite` | Gets information about a suite. | [operations-1.md](operations-1.md#getsuite) |
| `GetTest` | Gets information about a test. | [operations-1.md](operations-1.md#gettest) |
| `GetTestGridProject` | Retrieves information about a Selenium testing project. | [operations-1.md](operations-1.md#gettestgridproject) |
| `GetTestGridSession` | A session is an instance of a browser created through a `RemoteWebDriver` with the URL from `CreateTestGridUrlResult`. | [operations-1.md](operations-1.md#gettestgridsession) |
| `GetUpload` | Gets information about an upload. | [operations-1.md](operations-1.md#getupload) |
| `GetVPCEConfiguration` | Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint. | [operations-1.md](operations-1.md#getvpceconfiguration) |
| `InstallToRemoteAccessSession` | Installs an application to the device in a remote access session. | [operations-1.md](operations-1.md#installtoremoteaccesssession) |
| `ListArtifacts` | Gets information about artifacts. | [operations-1.md](operations-1.md#listartifacts) |
| `ListDeviceInstances` | Returns information about the private device instances associated with one or more AWS accounts. | [operations-1.md](operations-1.md#listdeviceinstances) |
| `ListDevicePools` | Gets information about device pools. | [operations-1.md](operations-1.md#listdevicepools) |
| `ListDevices` | Gets information about unique device types. | [operations-1.md](operations-1.md#listdevices) |
| `ListInstanceProfiles` | Returns information about all the instance profiles in an AWS account. | [operations-1.md](operations-1.md#listinstanceprofiles) |
| `ListJobs` | Gets information about jobs for a given test run. | [operations-1.md](operations-1.md#listjobs) |
| `ListNetworkProfiles` | Returns the list of available network profiles. | [operations-1.md](operations-1.md#listnetworkprofiles) |
| `ListOfferingPromotions` | Returns a list of offering promotions. | [operations-1.md](operations-1.md#listofferingpromotions) |
| `ListOfferingTransactions` | Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. | [operations-1.md](operations-1.md#listofferingtransactions) |
| `ListOfferings` | Returns a list of products or offerings that the user can manage through the API. | [operations-2.md](operations-2.md#listofferings) |
| `ListProjects` | Gets information about projects. | [operations-2.md](operations-2.md#listprojects) |
| `ListRemoteAccessSessions` | Returns a list of all currently running remote access sessions. | [operations-2.md](operations-2.md#listremoteaccesssessions) |
| `ListRuns` | Gets information about runs, given an AWS Device Farm project ARN. | [operations-2.md](operations-2.md#listruns) |
| `ListSamples` | Gets information about samples, given an AWS Device Farm job ARN. | [operations-2.md](operations-2.md#listsamples) |
| `ListSuites` | Gets information about test suites for a given job. | [operations-2.md](operations-2.md#listsuites) |
| `ListTagsForResource` | List the tags for an AWS Device Farm resource. | [operations-2.md](operations-2.md#listtagsforresource) |
| `ListTestGridProjects` | Gets a list of all Selenium testing projects in your account. | [operations-2.md](operations-2.md#listtestgridprojects) |
| `ListTestGridSessionActions` | Returns a list of the actions taken in a TestGridSession. | [operations-2.md](operations-2.md#listtestgridsessionactions) |
| `ListTestGridSessionArtifacts` | Retrieves a list of artifacts created during the session. | [operations-2.md](operations-2.md#listtestgridsessionartifacts) |
| `ListTestGridSessions` | Retrieves a list of sessions for a TestGridProject. | [operations-2.md](operations-2.md#listtestgridsessions) |
| `ListTests` | Gets information about tests in a given test suite. | [operations-2.md](operations-2.md#listtests) |
| `ListUniqueProblems` | Gets information about unique problems, such as exceptions or crashes. | [operations-2.md](operations-2.md#listuniqueproblems) |
| `ListUploads` | Gets information about uploads, given an AWS Device Farm project ARN. | [operations-2.md](operations-2.md#listuploads) |
| `ListVPCEConfigurations` | Returns information about all Amazon Virtual Private Cloud (VPC) endpoint configurations in the AWS account. | [operations-2.md](operations-2.md#listvpceconfigurations) |
| `PurchaseOffering` | Immediately purchases offerings for an AWS account. | [operations-2.md](operations-2.md#purchaseoffering) |
| `RenewOffering` | Explicitly sets the quantity of devices to renew for an offering, starting from the `effectiveDate` of the next period. | [operations-2.md](operations-2.md#renewoffering) |
| `ScheduleRun` | Schedules a run. | [operations-2.md](operations-2.md#schedulerun) |
| `StopJob` | Initiates a stop request for the current job. | [operations-2.md](operations-2.md#stopjob) |
| `StopRemoteAccessSession` | Ends a specified remote access session. | [operations-2.md](operations-2.md#stopremoteaccesssession) |
| `StopRun` | Initiates a stop request for the current test run. | [operations-2.md](operations-2.md#stoprun) |
| `TagResource` | Associates the specified tags to a resource with the specified `resourceArn`. | [operations-2.md](operations-2.md#tagresource) |
| `UntagResource` | Deletes the specified tags from a resource. | [operations-2.md](operations-2.md#untagresource) |
| `UpdateDeviceInstance` | Updates information about a private device instance. | [operations-2.md](operations-2.md#updatedeviceinstance) |
| `UpdateDevicePool` | Modifies the name, description, and rules in a device pool given the attributes and the pool ARN. | [operations-2.md](operations-2.md#updatedevicepool) |
| `UpdateInstanceProfile` | Updates information about an existing private device instance profile. | [operations-2.md](operations-2.md#updateinstanceprofile) |
| `UpdateNetworkProfile` | Updates the network profile. | [operations-2.md](operations-2.md#updatenetworkprofile) |
| `UpdateProject` | Modifies the specified project name, given the project ARN and a new name. | [operations-2.md](operations-2.md#updateproject) |
| `UpdateTestGridProject` | Change details of a project. | [operations-2.md](operations-2.md#updatetestgridproject) |
| `UpdateUpload` | Updates an uploaded test spec. | [operations-2.md](operations-2.md#updateupload) |
| `UpdateVPCEConfiguration` | Updates information about an Amazon Virtual Private Cloud (VPC) endpoint configuration. | [operations-2.md](operations-2.md#updatevpceconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `device-farm`. | [shapes-1.md](shapes-1.md) |
