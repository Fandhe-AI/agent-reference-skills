---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json
---

# AWS Device Farm operations (device-farm) (part 1/2)

## Signature / Usage

Operations of `device-farm` (sdkId `Device Farm`, protocol `awsJson1_1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `CreateDevicePool`

- Creates a device pool.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateDevicePool`
- CLI: `aws devicefarm create-device-pool`
- boto3: `create_device_pool` (client `devicefarm`)
- IAM actions: `devicefarm:CreateDevicePool`

Request (`CreateDevicePoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the project for the device pool. |
| `name` | string | yes | length 0..256 | The device pool's name. |
| `description` | string | no | length 0..16384 | The device pool's description. |
| `rules` | list<[Rule](shapes-1.md#rule)> | yes |  | The device pool's rules.<br>Note:<br>A device pool contains either physical devices or virtual devices, but not both. If you define the pool with attribute rules and those rules do not include a `DEVICE_TYPE` rule, the pool contains only physical devices. If you define the pool by listing device ARNs, the pool contains the devices you list. |
| `maxDevices` | integer | no |  | The number of devices that Device Farm can add to your device pool. Device Farm adds devices that are available and meet the criteria that you assign for the `rules` parameter. Depending on how many devices meet these constraints, your device pool might contain fewer devices than the value for this parameter.<br>By specifying the maximum number of devices, you can control the costs that you incur by running tests. |

Response (`CreateDevicePoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `devicePool` | [DevicePool](shapes-1.md#devicepool) |  | The newly created device pool. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `CreateDevicePool`, lines 551-563 of the model file, verbatim): To create a new device pool

```json
          {
            "title": "To create a new device pool",
            "documentation": "The following example creates a new device pool named MyDevicePool inside an existing project.",
            "input": {
              "projectArn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "name": "MyDevicePool",
              "description": "My Android devices",
              "rules": []
            },
            "output": {
              "devicePool": {}
            }
          }
```

### `CreateInstanceProfile`

- Creates a profile that can be applied to one or more private fleet device instances.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateInstanceProfile`
- CLI: `aws devicefarm create-instance-profile`
- boto3: `create_instance_profile` (client `devicefarm`)
- IAM actions: `devicefarm:CreateInstanceProfile`

Request (`CreateInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..256 | The name of your instance profile. |
| `description` | string | no | length 0..16384 | The description of your instance profile. |
| `packageCleanup` | boolean | no |  | When set to `true`, Device Farm removes app packages after a test run. The default value is `false` for private devices. |
| `excludeAppPackagesFromCleanup` | list<string> | no |  | An array of strings that specifies the list of app packages that should not be cleaned up from the device after a test run.<br>The list of packages is considered only if you set `packageCleanup` to `true`. |
| `rebootAfterUse` | boolean | no |  | When set to `true`, Device Farm reboots the instance after a test run. The default value is `true`. |

Response (`CreateInstanceProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | An object that contains information about your instance profile. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `CreateNetworkProfile`

- Creates a network profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateNetworkProfile`
- CLI: `aws devicefarm create-network-profile`
- boto3: `create_network_profile` (client `devicefarm`)
- IAM actions: `devicefarm:CreateNetworkProfile`

Request (`CreateNetworkProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to create a network profile. |
| `name` | string | yes | length 0..256 | The name for the new network profile. |
| `description` | string | no | length 0..16384 | The description of the network profile. |
| `type` | [NetworkProfileType](shapes-1.md#networkprofiletype) | no |  | The type of network profile to create. Valid values are listed here. |
| `uplinkBandwidthBits` | long | no |  | The data throughput rate in bits per second, as an integer from 0 to 104857600. |
| `downlinkBandwidthBits` | long | no |  | The data throughput rate in bits per second, as an integer from 0 to 104857600. |
| `uplinkDelayMs` | long | no |  | Delay time for all packets to destination in milliseconds as an integer from 0 to 2000. |
| `downlinkDelayMs` | long | no |  | Delay time for all packets to destination in milliseconds as an integer from 0 to 2000. |
| `uplinkJitterMs` | long | no |  | Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000. |
| `downlinkJitterMs` | long | no |  | Time variation in the delay of received packets in milliseconds as an integer from 0 to 2000. |
| `uplinkLossPercent` | integer | no | range 0..100; model default `0` | Proportion of transmitted packets that fail to arrive from 0 to 100 percent. |
| `downlinkLossPercent` | integer | no | range 0..100; model default `0` | Proportion of received packets that fail to arrive from 0 to 100 percent. |

Response (`CreateNetworkProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `networkProfile` | [NetworkProfile](shapes-1.md#networkprofile) |  | The network profile that is returned by the create network profile request. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `CreateProject`

- Creates a project.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateProject`
- CLI: `aws devicefarm create-project`
- boto3: `create_project` (client `devicefarm`)
- IAM actions: `devicefarm:CreateProject`, `iam:PassRole`

Request (`CreateProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 0..256 | The project's name. |
| `defaultJobTimeoutMinutes` | integer | no |  | Sets the execution timeout value (in minutes) for a project. All test runs in this project use the specified execution timeout value unless overridden when scheduling a run. |
| `vpcConfig` | [VpcConfig](shapes-1.md#vpcconfig) | no |  | The VPC security groups and subnets that are attached to a project. |
| `environmentVariables` | list<[EnvironmentVariable](shapes-1.md#environmentvariable)> | no | length 1..32 | A set of environment variables which are used by default for all runs in the project. These environment variables are applied to the test run during the execution of a test spec file.<br>For more information about using test spec files, please see [Custom test environments](https://docs.aws.amazon.com/devicefarm/latest/developerguide/custom-test-environments.html) in AWS Device Farm. |
| `executionRoleArn` | string | no | length 20..2048; pattern `^arn:aws:iam::[0-9]{12}:role/.+$` | An IAM role to be assumed by the test host for all runs in the project. |

Response (`CreateProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `project` | [Project](shapes-1.md#project) |  | The newly created project. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception), [`TagOperationException`](shapes-1.md#tagoperationexception)

### `CreateRemoteAccessSession`

- Specifies and starts a remote access session.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateRemoteAccessSession`
- CLI: `aws devicefarm create-remote-access-session`
- boto3: `create_remote_access_session` (client `devicefarm`)
- IAM actions: `devicefarm:CreateRemoteAccessSession`

Request (`CreateRemoteAccessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to create a remote access session. |
| `deviceArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the device for which you want to create a remote access session. |
| `appArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the app to create the remote access session. |
| `instanceArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the device instance for which you want to create a remote access session. |
| `name` | string | no | length 0..256 | The name of the remote access session to create. |
| `configuration` | [CreateRemoteAccessSessionConfiguration](shapes-1.md#createremoteaccesssessionconfiguration) | no |  | The configuration information for the remote access session request. |
| `interactionMode` | [InteractionMode](shapes-1.md#interactionmode) | no | length 0..64; deprecated: Changing the interactive mode of Remote Access sessions is no longer available. | The interaction mode of the remote access session. Changing the interactive mode of remote access sessions is no longer available. |
| `skipAppResign` | boolean | no |  | When set to `true`, for private devices, Device Farm does not sign your app again. For public devices, Device Farm always signs your apps again.<br>For more information on how Device Farm modifies your uploads during tests, see [Do you modify my app?](http://aws.amazon.com/device-farm/faqs/) |

Response (`CreateRemoteAccessSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `remoteAccessSession` | [RemoteAccessSession](shapes-1.md#remoteaccesssession) |  | A container that describes the remote access session when the request to create a remote access session is sent. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `CreateRemoteAccessSession`, lines 936-950 of the model file, verbatim): To create a remote access session

```json
          {
            "title": "To create a remote access session",
            "documentation": "The following example creates a remote access session named MySession.",
            "input": {
              "projectArn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "deviceArn": "arn:aws:devicefarm:us-west-2::device:123EXAMPLE",
              "name": "MySession",
              "configuration": {
                "billingMethod": "METERED"
              }
            },
            "output": {
              "remoteAccessSession": {}
            }
          }
```

### `CreateTestGridProject`

- Creates a Selenium testing project. Projects are used to track TestGridSession instances.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateTestGridProject`
- CLI: `aws devicefarm create-test-grid-project`
- boto3: `create_test_grid_project` (client `devicefarm`)
- IAM actions: `devicefarm:CreateTestGridProject`

Request (`CreateTestGridProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..64; pattern `\S` | Human-readable name of the Selenium testing project. |
| `description` | string | no | length 1..2048; pattern `\S` | Human-readable description of the project. |
| `vpcConfig` | [TestGridVpcConfig](shapes-1.md#testgridvpcconfig) | no |  | The VPC security groups and subnets that are attached to a project. |

Response (`CreateTestGridProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridProject` | [TestGridProject](shapes-1.md#testgridproject) |  | ARN of the Selenium testing project that was created. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `CreateTestGridUrl`

- Creates a signed, short-term URL that can be passed to a Selenium `RemoteWebDriver` constructor.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateTestGridUrl`
- CLI: `aws devicefarm create-test-grid-url`
- boto3: `create_test_grid_url` (client `devicefarm`)
- IAM actions: `devicefarm:CreateTestGridUrl`

Request (`CreateTestGridUrlRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | ARN (from CreateTestGridProject or ListTestGridProjects) to associate with the short-term URL. |
| `expiresInSeconds` | integer | yes | range 60..86400 | Lifetime, in seconds, of the URL. |

Response (`CreateTestGridUrlResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `url` | string | sensitive | A signed URL, expiring in the time specified by the `CreateTestGridUrlRequest`, to be passed to a `RemoteWebDriver`. |
| `expires` | timestamp |  | The number of seconds the URL stays active from creation. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `CreateUpload`

- Uploads an app or test scripts.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateUpload`
- CLI: `aws devicefarm create-upload`
- boto3: `create_upload` (client `devicefarm`)
- IAM actions: `devicefarm:CreateUpload`

Request (`CreateUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the project for the upload. |
| `name` | string | yes | length 0..256 | The upload's file name. The name should not contain any forward slashes (`/`). If you are uploading an iOS app, the file name must end with the `.ipa` extension. If you are uploading an Android app, the file name must end with the `.apk` extension. For all others, the file name must end with the `.zip` file extension. |
| `type` | [UploadType](shapes-1.md#uploadtype) | yes |  | The upload's upload type.<br>Must be one of the following values:<br>- ANDROID_APP<br>- IOS_APP<br>- WEB_APP<br>- EXTERNAL_DATA<br>- APPIUM_JAVA_JUNIT_TEST_PACKAGE<br>- APPIUM_JAVA_TESTNG_TEST_PACKAGE<br>- APPIUM_PYTHON_TEST_PACKAGE<br>- APPIUM_NODE_TEST_PACKAGE<br>- APPIUM_RUBY_TEST_PACKAGE<br>- APPIUM_WEB_JAVA_JUNIT_TEST_PACKAGE<br>- APPIUM_WEB_JAVA_TESTNG_TEST_PACKAGE<br>- APPIUM_WEB_PYTHON_TEST_PACKAGE<br>- APPIUM_WEB_NODE_TEST_PACKAGE<br>- APPIUM_WEB_RUBY_TEST_PACKAGE<br>- INSTRUMENTATION_TEST_PACKAGE<br>- XCTEST_TEST_PACKAGE<br>- XCTEST_UI_TEST_PACKAGE<br>- APPIUM_JAVA_JUNIT_TEST_SPEC<br>- APPIUM_JAVA_TESTNG_TEST_SPEC<br>- APPIUM_PYTHON_TEST_SPEC<br>- APPIUM_NODE_TEST_SPEC<br>- APPIUM_RUBY_TEST_SPEC<br>- APPIUM_WEB_JAVA_JUNIT_TEST_SPEC<br>- APPIUM_WEB_JAVA_TESTNG_TEST_SPEC<br>- APPIUM_WEB_PYTHON_TEST_SPEC<br>- APPIUM_WEB_NODE_TEST_SPEC<br>- APPIUM_WEB_RUBY_TEST_SPEC<br>- INSTRUMENTATION_TEST_SPEC<br>- XCTEST_UI_TEST_SPEC<br>If you call `CreateUpload` with `WEB_APP` specified, AWS Device Farm throws an `ArgumentException` error. |
| `contentType` | string | no | length 0..64 | The upload's content type (for example, `application/octet-stream`). |

Response (`CreateUploadResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `upload` | [Upload](shapes-1.md#upload) |  | The newly created upload. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `CreateVPCEConfiguration`

- Creates a configuration record in Device Farm for your Amazon Virtual Private Cloud (VPC) endpoint.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.CreateVPCEConfiguration`
- CLI: `aws devicefarm create-vpce-configuration`
- boto3: `create_vpce_configuration` (client `devicefarm`)
- IAM actions: `devicefarm:CreateVPCEConfiguration`

Request (`CreateVPCEConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `vpceConfigurationName` | string | yes | length 0..1024 | The friendly name you give to your VPC endpoint configuration, to manage your configurations more easily. |
| `vpceServiceName` | string | yes | length 0..2048 | The name of the VPC endpoint service running in your AWS account that you want Device Farm to test. |
| `serviceDnsName` | string | yes | length 0..2048 | The DNS name of the service running in your VPC that you want Device Farm to test. |
| `vpceConfigurationDescription` | string | no | length 0..2048 | An optional description that provides details about your VPC endpoint configuration. |

Response (`CreateVPCEConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpceConfiguration` | [VPCEConfiguration](shapes-1.md#vpceconfiguration) |  | An object that contains information about your VPC endpoint configuration. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `DeleteDevicePool`

- Deletes a device pool given the pool ARN. Does not allow deletion of curated pools owned by the system.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteDevicePool`
- CLI: `aws devicefarm delete-device-pool`
- boto3: `delete_device_pool` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteDevicePool`

Request (`DeleteDevicePoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Represents the Amazon Resource Name (ARN) of the Device Farm device pool to delete. |

Response (`DeleteDevicePoolResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `DeleteDevicePool`, lines 1413-1420 of the model file, verbatim): To delete a device pool

```json
          {
            "title": "To delete a device pool",
            "documentation": "The following example deletes a specific device pool.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2::devicepool:123-456-EXAMPLE-GUID"
            },
            "output": {}
          }
```

### `DeleteInstanceProfile`

- Deletes a profile that can be applied to one or more private device instances.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteInstanceProfile`
- CLI: `aws devicefarm delete-instance-profile`
- boto3: `delete_instance_profile` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteInstanceProfile`

Request (`DeleteInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the instance profile you are requesting to delete. |

Response (`DeleteInstanceProfileResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `DeleteNetworkProfile`

- Deletes a network profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteNetworkProfile`
- CLI: `aws devicefarm delete-network-profile`
- boto3: `delete_network_profile` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteNetworkProfile`

Request (`DeleteNetworkProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the network profile to delete. |

Response (`DeleteNetworkProfileResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `DeleteProject`

- Deletes an AWS Device Farm project, given the project ARN. You cannot delete a project if it has an active run or session.<br>Important:<br>You cannot undo this operation.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteProject`
- CLI: `aws devicefarm delete-project`
- boto3: `delete_project` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteProject`

Request (`DeleteProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Represents the Amazon Resource Name (ARN) of the Device Farm project to delete. |

Response (`DeleteProjectResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `DeleteProject`, lines 1569-1576 of the model file, verbatim): To delete a project

```json
          {
            "title": "To delete a project",
            "documentation": "The following example deletes a specific project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456"
            },
            "output": {}
          }
```

### `DeleteRemoteAccessSession`

- Deletes a completed remote access session and its results. You cannot delete a remote access session if it is still active.<br>Important:<br>You cannot undo this operation.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteRemoteAccessSession`
- CLI: `aws devicefarm delete-remote-access-session`
- boto3: `delete_remote_access_session` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteRemoteAccessSession`

Request (`DeleteRemoteAccessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the session for which you want to delete remote access. |

Response (`DeleteRemoteAccessSessionResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `DeleteRemoteAccessSession`, lines 1629-1636 of the model file, verbatim): To delete a specific remote access session

```json
          {
            "title": "To delete a specific remote access session",
            "documentation": "The following example deletes a specific remote access session.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456"
            },
            "output": {}
          }
```

### `DeleteRun`

- Deletes the run, given the run ARN. You cannot delete a run if it is still active.<br>Important:<br>You cannot undo this operation.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteRun`
- CLI: `aws devicefarm delete-run`
- boto3: `delete_run` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteRun`

Request (`DeleteRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) for the run to delete. |

Response (`DeleteRunResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `DeleteRun`, lines 1689-1696 of the model file, verbatim): To delete a run

```json
          {
            "title": "To delete a run",
            "documentation": "The following example deletes a specific test run.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456"
            },
            "output": {}
          }
```

### `DeleteTestGridProject`

- Deletes a Selenium testing project and all content generated under it. You cannot delete a project if it has active sessions.<br>Important:<br>You cannot undo this operation.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteTestGridProject`
- CLI: `aws devicefarm delete-test-grid-project`
- boto3: `delete_test_grid_project` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteTestGridProject`

Request (`DeleteTestGridProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the project to delete, from CreateTestGridProject or ListTestGridProjects. |

Response (`DeleteTestGridProjectResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`CannotDeleteException`](shapes-1.md#cannotdeleteexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `DeleteUpload`

- Deletes an upload given the upload ARN.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteUpload`
- CLI: `aws devicefarm delete-upload`
- boto3: `delete_upload` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteUpload`

Request (`DeleteUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | Represents the Amazon Resource Name (ARN) of the Device Farm upload to delete. |

Response (`DeleteUploadResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `DeleteUpload`, lines 1797-1804 of the model file, verbatim): To delete a specific upload

```json
          {
            "title": "To delete a specific upload",
            "documentation": "The following example deletes a specific upload.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:upload:EXAMPLE-GUID-123-456"
            },
            "output": {}
          }
```

### `DeleteVPCEConfiguration`

- Deletes a configuration for your Amazon Virtual Private Cloud (VPC) endpoint.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.DeleteVPCEConfiguration`
- CLI: `aws devicefarm delete-vpce-configuration`
- boto3: `delete_vpce_configuration` (client `devicefarm`)
- IAM actions: `devicefarm:DeleteVPCEConfiguration`

Request (`DeleteVPCEConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to delete. |

Response (`DeleteVPCEConfigurationResult`):

(no members)

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InvalidOperationException`](shapes-1.md#invalidoperationexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetAccountSettings`

- Returns the number of unmetered iOS or unmetered Android devices that have been purchased by the account.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetAccountSettings`
- CLI: `aws devicefarm get-account-settings`
- boto3: `get_account_settings` (client `devicefarm`)
- IAM actions: `devicefarm:GetAccountSettings`

Request (`GetAccountSettingsRequest`):

(no members)

Response (`GetAccountSettingsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `accountSettings` | [AccountSettings](shapes-1.md#accountsettings) |  | The account settings. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetAccountSettings`, lines 3899-3911 of the model file, verbatim): To get information about account settings

```json
          {
            "title": "To get information about account settings",
            "documentation": "The following example returns information about your Device Farm account settings.",
            "output": {
              "accountSettings": {
                "unmeteredDevices": {
                  "ANDROID": 1,
                  "IOS": 2
                },
                "awsAccountNumber": "123456789101"
              }
            }
          }
```

### `GetDevice`

- Gets information about a unique device type.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetDevice`
- CLI: `aws devicefarm get-device`
- boto3: `get_device` (client `devicefarm`)
- IAM actions: `devicefarm:GetDevice`

Request (`GetDeviceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The device type's ARN. |

Response (`GetDeviceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `device` | [Device](shapes-1.md#device) |  | An object that contains information about the requested device. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetDevice`, lines 3963-3993 of the model file, verbatim): To get information about a device

```json
          {
            "title": "To get information about a device",
            "documentation": "The following example returns information about a specific device.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2::device:123EXAMPLE"
            },
            "output": {
              "device": {
                "formFactor": "PHONE",
                "name": "LG G2 (Sprint)",
                "resolution": {
                  "width": 1080,
                  "height": 1920
                },
                "image": "75B2B7EF6C12345EXAMPLE",
                "platform": "ANDROID",
                "type": "PHYSICAL",
                "heapSize": 256000000,
                "memory": 16000000000,
                "model": "G2 (Sprint)",
                "os": "4.2.2",
                "cpu": {
                  "frequency": "MHz",
                  "architecture": "armeabi-v7a",
                  "clock": 2265.6
                },
                "arn": "arn:aws:devicefarm:us-west-2::device:A0E6E6E1059E45918208DF75B2B7EF6C",
                "manufacturer": "LG"
              }
            }
          }
```

### `GetDeviceInstance`

- Returns information about a device instance that belongs to a private device fleet.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetDeviceInstance`
- CLI: `aws devicefarm get-device-instance`
- boto3: `get_device_instance` (client `devicefarm`)
- IAM actions: `devicefarm:GetDeviceInstance`

Request (`GetDeviceInstanceRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the instance you're requesting information about. |

Response (`GetDeviceInstanceResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deviceInstance` | [DeviceInstance](shapes-1.md#deviceinstance) |  | An object that contains information about your device instance. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetDevicePool`

- Gets information about a device pool.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetDevicePool`
- CLI: `aws devicefarm get-device-pool`
- boto3: `get_device_pool` (client `devicefarm`)
- IAM actions: `devicefarm:GetDevicePool`

Request (`GetDevicePoolRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The device pool's ARN. |

Response (`GetDevicePoolResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `devicePool` | [DevicePool](shapes-1.md#devicepool) |  | An object that contains information about the requested device pool. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetDevicePool`, lines 4077-4086 of the model file, verbatim): To get information about a device pool

```json
          {
            "title": "To get information about a device pool",
            "documentation": "The following example returns information about a specific device pool, given a project ARN.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456"
            },
            "output": {
              "devicePool": {}
            }
          }
```

### `GetDevicePoolCompatibility`

- Gets information about compatibility with a device pool.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetDevicePoolCompatibility`
- CLI: `aws devicefarm get-device-pool-compatibility`
- boto3: `get_device_pool_compatibility` (client `devicefarm`)
- IAM actions: `devicefarm:GetDevicePoolCompatibility`

Request (`GetDevicePoolCompatibilityRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `devicePoolArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The device pool's ARN. |
| `appArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the app that is associated with the specified device pool. |
| `testType` | [TestType](shapes-1.md#testtype) | no |  | The test type for the specified device pool.<br>Allowed values include the following:<br>- BUILTIN_FUZZ.<br>- APPIUM_JAVA_JUNIT.<br>- APPIUM_JAVA_TESTNG.<br>- APPIUM_PYTHON.<br>- APPIUM_NODE.<br>- APPIUM_RUBY.<br>- APPIUM_WEB_JAVA_JUNIT.<br>- APPIUM_WEB_JAVA_TESTNG.<br>- APPIUM_WEB_PYTHON.<br>- APPIUM_WEB_NODE.<br>- APPIUM_WEB_RUBY.<br>- INSTRUMENTATION.<br>- XCTEST.<br>- XCTEST_UI. |
| `test` | [ScheduleRunTest](shapes-1.md#scheduleruntest) | no |  | Information about the uploaded test to be run against the device pool. |
| `configuration` | [ScheduleRunConfiguration](shapes-1.md#schedulerunconfiguration) | no |  | An object that contains information about the settings for a run. |
| `projectArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the project for which you want to check device pool compatibility. |

Response (`GetDevicePoolCompatibilityResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `compatibleDevices` | list<[DevicePoolCompatibilityResult](shapes-1.md#devicepoolcompatibilityresult)> |  | Information about compatible devices. |
| `incompatibleDevices` | list<[DevicePoolCompatibilityResult](shapes-1.md#devicepoolcompatibilityresult)> |  | Information about incompatible devices. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetDevicePoolCompatibility`, lines 4115-4127 of the model file, verbatim): To get information about the compatibility of a device pool

```json
          {
            "title": "To get information about the compatibility of a device pool",
            "documentation": "The following example returns information about the compatibility of a specific device pool, given its ARN.",
            "input": {
              "devicePoolArn": "arn:aws:devicefarm:us-west-2::devicepool:123-456-EXAMPLE-GUID",
              "appArn": "arn:aws:devicefarm:us-west-2::app:123-456-EXAMPLE-GUID",
              "testType": "APPIUM_PYTHON"
            },
            "output": {
              "compatibleDevices": [],
              "incompatibleDevices": []
            }
          }
```

### `GetInstanceProfile`

- Returns information about the specified instance profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetInstanceProfile`
- CLI: `aws devicefarm get-instance-profile`
- boto3: `get_instance_profile` (client `devicefarm`)
- IAM actions: `devicefarm:GetInstanceProfile`

Request (`GetInstanceProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of an instance profile. |

Response (`GetInstanceProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceProfile` | [InstanceProfile](shapes-1.md#instanceprofile) |  | An object that contains information about an instance profile. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetJob`

- Gets information about a job.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetJob`
- CLI: `aws devicefarm get-job`
- boto3: `get_job` (client `devicefarm`)
- IAM actions: `devicefarm:GetJob`

Request (`GetJobRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The job's ARN. |

Response (`GetJobResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `job` | [Job](shapes-1.md#job) |  | An object that contains information about the requested job. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetJob`, lines 4340-4349 of the model file, verbatim): To get information about a job

```json
          {
            "title": "To get information about a job",
            "documentation": "The following example returns information about a specific job.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2::job:123-456-EXAMPLE-GUID"
            },
            "output": {
              "job": {}
            }
          }
```

### `GetNetworkProfile`

- Returns information about a network profile.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetNetworkProfile`
- CLI: `aws devicefarm get-network-profile`
- boto3: `get_network_profile` (client `devicefarm`)
- IAM actions: `devicefarm:GetNetworkProfile`

Request (`GetNetworkProfileRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the network profile to return information about. |

Response (`GetNetworkProfileResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `networkProfile` | [NetworkProfile](shapes-1.md#networkprofile) |  | The network profile. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetOfferingStatus`

- Gets the current status and future status of all offerings purchased by an AWS account. The response indicates how many offerings are currently available and the offerings that will be available in the next period. The API returns a `NotEligible` error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetOfferingStatus`
- CLI: `aws devicefarm get-offering-status`
- boto3: `get_offering_status` (client `devicefarm`)
- IAM actions: `devicefarm:GetOfferingStatus`
- Paginated: inputToken `nextToken`, outputToken `nextToken`

Request (`GetOfferingStatusRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`GetOfferingStatusResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `current` | map<string, [OfferingStatus](shapes-1.md#offeringstatus)> |  | When specified, gets the offering status for the current period. |
| `nextPeriod` | map<string, [OfferingStatus](shapes-1.md#offeringstatus)> |  | When specified, gets the offering status for the next period. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetProject`

- Gets information about a project.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetProject`
- CLI: `aws devicefarm get-project`
- boto3: `get_project` (client `devicefarm`)
- IAM actions: `devicefarm:GetProject`

Request (`GetProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The project's ARN. |

Response (`GetProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `project` | [Project](shapes-1.md#project) |  | The project to get information about. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetRemoteAccessSession`

- Returns a link to a currently running remote access session.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetRemoteAccessSession`
- CLI: `aws devicefarm get-remote-access-session`
- boto3: `get_remote_access_session` (client `devicefarm`)
- IAM actions: `devicefarm:GetRemoteAccessSession`

Request (`GetRemoteAccessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the remote access session about which you want to get session information. |

Response (`GetRemoteAccessSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `remoteAccessSession` | [RemoteAccessSession](shapes-1.md#remoteaccesssession) |  | A container that lists detailed information about the remote access session. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetRemoteAccessSession`, lines 4596-4605 of the model file, verbatim): To get a remote access session

```json
          {
            "title": "To get a remote access session",
            "documentation": "The following example gets a specific remote access session.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456"
            },
            "output": {
              "remoteAccessSession": {}
            }
          }
```

### `GetRun`

- Gets information about a run.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetRun`
- CLI: `aws devicefarm get-run`
- boto3: `get_run` (client `devicefarm`)
- IAM actions: `devicefarm:GetRun`

Request (`GetRunRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The run's ARN. |

Response (`GetRunResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `run` | [Run](shapes-1.md#run) |  | The run to get results from. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `GetSuite`

- Gets information about a suite.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetSuite`
- CLI: `aws devicefarm get-suite`
- boto3: `get_suite` (client `devicefarm`)
- IAM actions: `devicefarm:GetSuite`

Request (`GetSuiteRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The suite's ARN. |

Response (`GetSuiteResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `suite` | [Suite](shapes-1.md#suite) |  | A collection of one or more tests. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetSuite`, lines 4722-4731 of the model file, verbatim): To get information about a test suite

```json
          {
            "title": "To get information about a test suite",
            "documentation": "The following example gets information about a specific test suite.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:suite:EXAMPLE-GUID-123-456"
            },
            "output": {
              "suite": {}
            }
          }
```

### `GetTest`

- Gets information about a test.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetTest`
- CLI: `aws devicefarm get-test`
- boto3: `get_test` (client `devicefarm`)
- IAM actions: `devicefarm:GetTest`

Request (`GetTestRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The test's ARN. |

Response (`GetTestResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `test` | [Test](shapes-1.md#test) |  | A test condition that is evaluated. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetTest`, lines 4791-4800 of the model file, verbatim): To get information about a specific test

```json
          {
            "title": "To get information about a specific test",
            "documentation": "The following example gets information about a specific test.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:test:EXAMPLE-GUID-123-456"
            },
            "output": {
              "test": {}
            }
          }
```

### `GetTestGridProject`

- Retrieves information about a Selenium testing project.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetTestGridProject`
- CLI: `aws devicefarm get-test-grid-project`
- boto3: `get_test_grid_project` (client `devicefarm`)
- IAM actions: `devicefarm:GetTestGridProject`

Request (`GetTestGridProjectRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the Selenium testing project, from either CreateTestGridProject or ListTestGridProjects. |

Response (`GetTestGridProjectResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridProject` | [TestGridProject](shapes-1.md#testgridproject) |  | A TestGridProject. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetTestGridSession`

- A session is an instance of a browser created through a `RemoteWebDriver` with the URL from `CreateTestGridUrlResult`. You can use the following to look up sessions:<br>- The session ARN.<br>- The project ARN and a session ID.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetTestGridSession`
- CLI: `aws devicefarm get-test-grid-session`
- boto3: `get_test_grid_session` (client `devicefarm`)
- IAM actions: `devicefarm:GetTestGridSession`

Request (`GetTestGridSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `projectArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN for the project that this session belongs to. See CreateTestGridProject and ListTestGridProjects. |
| `sessionId` | string | no | length 1..128; pattern `\S` | An ID associated with this session. |
| `sessionArn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | An ARN that uniquely identifies a TestGridSession. |

Response (`GetTestGridSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `testGridSession` | [TestGridSession](shapes-1.md#testgridsession) |  | The TestGridSession that was requested. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`InternalServiceException`](shapes-1.md#internalserviceexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `GetUpload`

- Gets information about an upload.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetUpload`
- CLI: `aws devicefarm get-upload`
- boto3: `get_upload` (client `devicefarm`)
- IAM actions: `devicefarm:GetUpload`

Request (`GetUploadRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The upload's ARN. |

Response (`GetUploadResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `upload` | [Upload](shapes-1.md#upload) |  | An app or a set of one or more tests to upload or that have been uploaded. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `GetUpload`, lines 4975-4984 of the model file, verbatim): To get information about a specific upload

```json
          {
            "title": "To get information about a specific upload",
            "documentation": "The following example gets information about a specific upload.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:upload:EXAMPLE-GUID-123-456"
            },
            "output": {
              "upload": {}
            }
          }
```

### `GetVPCEConfiguration`

- Returns information about the configuration settings for your Amazon Virtual Private Cloud (VPC) endpoint.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.GetVPCEConfiguration`
- CLI: `aws devicefarm get-vpce-configuration`
- boto3: `get_vpce_configuration` (client `devicefarm`)
- IAM actions: `devicefarm:GetVPCEConfiguration`

Request (`GetVPCEConfigurationRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the VPC endpoint configuration you want to describe. |

Response (`GetVPCEConfigurationResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `vpceConfiguration` | [VPCEConfiguration](shapes-1.md#vpceconfiguration) |  | An object that contains information about your VPC endpoint configuration. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `InstallToRemoteAccessSession`

- Installs an application to the device in a remote access session. For Android applications, the file must be in .apk format. For iOS applications, the file must be in .ipa format.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.InstallToRemoteAccessSession`
- CLI: `aws devicefarm install-to-remote-access-session`
- boto3: `install_to_remote_access_session` (client `devicefarm`)
- IAM actions: `devicefarm:InstallToRemoteAccessSession`

Request (`InstallToRemoteAccessSessionRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `remoteAccessSessionArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the remote access session about which you are requesting information. |
| `appArn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The ARN of the app about which you are requesting information. |

Response (`InstallToRemoteAccessSessionResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `appUpload` | [Upload](shapes-1.md#upload) |  | An app to upload or that has been uploaded. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `InstallToRemoteAccessSession`, lines 5169-5179 of the model file, verbatim): To install to a remote access session

```json
          {
            "title": "To install to a remote access session",
            "documentation": "The following example installs a specific app to a device in a specific remote access session.",
            "input": {
              "remoteAccessSessionArn": "arn:aws:devicefarm:us-west-2:123456789101:session:EXAMPLE-GUID-123-456",
              "appArn": "arn:aws:devicefarm:us-west-2:123456789101:app:EXAMPLE-GUID-123-456"
            },
            "output": {
              "appUpload": {}
            }
          }
```

### `ListArtifacts`

- Gets information about artifacts.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListArtifacts`
- CLI: `aws devicefarm list-artifacts`
- boto3: `list_artifacts` (client `devicefarm`)
- IAM actions: `devicefarm:ListArtifacts`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `artifacts`

Request (`ListArtifactsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The run, job, suite, or test ARN. |
| `type` | [ArtifactCategory](shapes-1.md#artifactcategory) | yes |  | The artifacts' type.<br>Allowed values include:<br>- FILE<br>- LOG<br>- SCREENSHOT |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListArtifactsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `artifacts` | list<[Artifact](shapes-1.md#artifact)> |  | Information about the artifacts. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListArtifacts`, lines 5636-5643 of the model file, verbatim): To list artifacts for a resource

```json
          {
            "title": "To list artifacts for a resource",
            "documentation": "The following example lists screenshot artifacts for a specific run.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:run:EXAMPLE-GUID-123-456",
              "type": "SCREENSHOT"
            }
          }
```

### `ListDeviceInstances`

- Returns information about the private device instances associated with one or more AWS accounts.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListDeviceInstances`
- CLI: `aws devicefarm list-device-instances`
- boto3: `list_device_instances` (client `devicefarm`)
- IAM actions: `devicefarm:ListDeviceInstances`

Request (`ListDeviceInstancesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no |  | An integer that specifies the maximum number of items you want to return in the API response. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListDeviceInstancesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `deviceInstances` | list<[DeviceInstance](shapes-1.md#deviceinstance)> |  | An object that contains information about your device instances. |
| `nextToken` | string | length 4..1024 | An identifier that can be used in the next call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListDevicePools`

- Gets information about device pools.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListDevicePools`
- CLI: `aws devicefarm list-device-pools`
- boto3: `list_device_pools` (client `devicefarm`)
- IAM actions: `devicefarm:ListDevicePools`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `devicePools`

Request (`ListDevicePoolsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The project ARN. |
| `type` | [DevicePoolType](shapes-1.md#devicepooltype) | no |  | The device pools' type.<br>Allowed values include:<br>- CURATED: A device pool that is created and managed by AWS Device Farm.<br>- PRIVATE: A device pool that is created and managed by the device pool developer. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListDevicePoolsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `devicePools` | list<[DevicePool](shapes-1.md#devicepool)> |  | Information about the device pools. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListDevicePools`, lines 5793-5828 of the model file, verbatim): To get information about device pools

```json
          {
            "title": "To get information about device pools",
            "documentation": "The following example returns information about the private device pools in a specific project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456",
              "type": "PRIVATE"
            },
            "output": {
              "devicePools": [
                {
                  "rules": [
                    {
                      "operator": "IN",
                      "attribute": "ARN",
                      "value": "[\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\"]"
                    }
                  ],
                  "name": "Top Devices",
                  "arn": "arn:aws:devicefarm:us-west-2::devicepool:082d10e5-d7d7-48a5-ba5c-12345EXAMPLE",
                  "description": "Top devices"
                },
                {
                  "rules": [
                    {
                      "operator": "IN",
                      "attribute": "ARN",
                      "value": "[\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\",\"arn:aws:devicefarm:us-west-2::device:123456789EXAMPLE\"]"
                    }
                  ],
                  "name": "My Android Device Pool",
                  "arn": "arn:aws:devicefarm:us-west-2:123456789101:devicepool:5e01a8c7-c861-4c0a-b1d5-5ec6e6c6dd23/bf96e75a-28f6-4e61-b6a7-12345EXAMPLE",
                  "description": "Samsung Galaxy Android devices"
                }
              ]
            }
          }
```

### `ListDevices`

- Gets information about unique device types.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListDevices`
- CLI: `aws devicefarm list-devices`
- boto3: `list_devices` (client `devicefarm`)
- IAM actions: `devicefarm:ListDevices`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `devices`

Request (`ListDevicesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | no | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |
| `filters` | list<[DeviceFilter](shapes-1.md#devicefilter)> | no |  | Used to select a set of devices. A filter is made up of an attribute, an operator, and one or more values.<br>- Attribute: The aspect of a device such as platform or model used as the selection criteria in a device filter.<br>Allowed values include:<br>- ARN: The Amazon Resource Name (ARN) of the device (for example, `arn:aws:devicefarm:us-west-2::device:12345Example`).<br>- PLATFORM: The device platform. Valid values are ANDROID or IOS.<br>- OS_VERSION: The operating system version (for example, 10.3.2).<br>- MODEL: The device model (for example, iPad 5th Gen).<br>- AVAILABILITY: The current availability of the device. Valid values are AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE.<br>- FORM_FACTOR: The device form factor. Valid values are PHONE or TABLET.<br>- DEVICE_TYPE: The device type. Valid values are PHYSICAL or VIRTUAL.<br>- MANUFACTURER: The device manufacturer (for example, Apple).<br>- REMOTE_ACCESS_ENABLED: Whether the device is enabled for remote access. Valid values are TRUE or FALSE.<br>- REMOTE_DEBUG_ENABLED: Whether the device is enabled for remote debugging. Valid values are TRUE or FALSE. Because remote debugging is [no longer supported](https://docs.aws.amazon.com/devicefarm/latest/developerguide/history.html), this attribute is ignored.<br>- INSTANCE_ARN: The Amazon Resource Name (ARN) of the device instance.<br>- INSTANCE_LABELS: The label of the device instance.<br>- FLEET_TYPE: The fleet type. Valid values are PUBLIC or PRIVATE.<br>- Operator: The filter operator.<br>- The EQUALS operator is available for every attribute except INSTANCE_LABELS.<br>- The CONTAINS operator is available for the INSTANCE_LABELS and MODEL attributes.<br>- The IN and NOT_IN operators are available for the ARN, OS_VERSION, MODEL, MANUFACTURER, and INSTANCE_ARN attributes.<br>- The LESS_THAN, GREATER_THAN, LESS_THAN_OR_EQUALS, and GREATER_THAN_OR_EQUALS operators are also available for the OS_VERSION attribute.<br>- Values: An array of one or more filter values.<br>- The IN and NOT_IN operators take a values array that has one or more elements.<br>- The other operators require an array with a single element.<br>- In a request, the AVAILABILITY attribute takes the following values: AVAILABLE, HIGHLY_AVAILABLE, BUSY, or TEMPORARY_NOT_AVAILABLE. |

Response (`ListDevicesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `devices` | list<[Device](shapes-1.md#device)> |  | Information about the devices. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListDevices`, lines 5911-5918 of the model file, verbatim): To get information about devices

```json
          {
            "title": "To get information about devices",
            "documentation": "The following example returns information about the available devices in a specific project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456"
            },
            "output": {}
          }
```

### `ListInstanceProfiles`

- Returns information about all the instance profiles in an AWS account.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListInstanceProfiles`
- CLI: `aws devicefarm list-instance-profiles`
- boto3: `list_instance_profiles` (client `devicefarm`)
- IAM actions: `devicefarm:ListInstanceProfiles`

Request (`ListInstanceProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `maxResults` | integer | no |  | An integer that specifies the maximum number of items you want to return in the API response. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListInstanceProfilesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `instanceProfiles` | list<[InstanceProfile](shapes-1.md#instanceprofile)> |  | An object that contains information about your instance profiles. |
| `nextToken` | string | length 4..1024 | An identifier that can be used in the next call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListJobs`

- Gets information about jobs for a given test run.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListJobs`
- CLI: `aws devicefarm list-jobs`
- boto3: `list_jobs` (client `devicefarm`)
- IAM actions: `devicefarm:ListJobs`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `jobs`

Request (`ListJobsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The run's Amazon Resource Name (ARN). |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListJobsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `jobs` | list<[Job](shapes-1.md#job)> |  | Information about the jobs. |
| `nextToken` | string | length 4..1024 | If the number of items that are returned is significantly large, this is an identifier that is also returned. It can be used in a subsequent call to this operation to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

Example from the model (`smithy.api#examples` of `ListJobs`, lines 6066-6072 of the model file, verbatim): To get information about jobs

```json
          {
            "title": "To get information about jobs",
            "documentation": "The following example returns information about jobs in a specific project.",
            "input": {
              "arn": "arn:aws:devicefarm:us-west-2:123456789101:project:EXAMPLE-GUID-123-456"
            }
          }
```

### `ListNetworkProfiles`

- Returns the list of available network profiles.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListNetworkProfiles`
- CLI: `aws devicefarm list-network-profiles`
- boto3: `list_network_profiles` (client `devicefarm`)
- IAM actions: `devicefarm:ListNetworkProfiles`

Request (`ListNetworkProfilesRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `arn` | string | yes | length 32..1011; pattern `^arn:aws:devicefarm:.+$` | The Amazon Resource Name (ARN) of the project for which you want to list network profiles. |
| `type` | [NetworkProfileType](shapes-1.md#networkprofiletype) | no |  | The type of network profile to return information about. Valid values are listed here. |
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListNetworkProfilesResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `networkProfiles` | list<[NetworkProfile](shapes-1.md#networkprofile)> |  | A list of the available network profiles. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListOfferingPromotions`

- Returns a list of offering promotions. Each offering promotion record contains the ID and description of the promotion. The API returns a `NotEligible` error if the caller is not permitted to invoke the operation. Contact aws-devicefarm-support@amazon.com if you must be able to invoke this operation.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListOfferingPromotions`
- CLI: `aws devicefarm list-offering-promotions`
- boto3: `list_offering_promotions` (client `devicefarm`)
- IAM actions: `devicefarm:ListOfferingPromotions`

Request (`ListOfferingPromotionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListOfferingPromotionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `offeringPromotions` | list<[OfferingPromotion](shapes-1.md#offeringpromotion)> |  | Information about the offering promotions. |
| `nextToken` | string | length 4..1024 | An identifier to be used in the next call to this operation, to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

### `ListOfferingTransactions`

- Returns a list of all historical purchases, renewals, and system renewal transactions for an AWS account. The list is paginated and ordered by a descending timestamp (most recent transactions are first). The API returns a `NotEligible` error if the user is not permitted to invoke the operation. If you must be able to invoke this operation, contact aws-devicefarm-support@amazon.com.
- HTTP: `POST /` with `X-Amz-Target: DeviceFarm_20150623.ListOfferingTransactions`
- CLI: `aws devicefarm list-offering-transactions`
- boto3: `list_offering_transactions` (client `devicefarm`)
- IAM actions: `devicefarm:ListOfferingTransactions`
- Paginated: inputToken `nextToken`, outputToken `nextToken`, items `offeringTransactions`

Request (`ListOfferingTransactionsRequest`):

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `nextToken` | string | no | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Response (`ListOfferingTransactionsResult`):

| Name | Type | Constraints | Description |
|---|---|---|---|
| `offeringTransactions` | list<[OfferingTransaction](shapes-1.md#offeringtransaction)> |  | The audit log of subscriptions you have purchased and modified through AWS Device Farm. |
| `nextToken` | string | length 4..1024 | An identifier that was returned from the previous call to this operation, which can be used to return the next set of items in the list. |

Errors: [`ArgumentException`](shapes-1.md#argumentexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotEligibleException`](shapes-1.md#noteligibleexception), [`NotFoundException`](shapes-1.md#notfoundexception), [`ServiceAccountException`](shapes-1.md#serviceaccountexception)

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/device-farm/service/2015-06-23/device-farm-2015-06-23.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: input members of the operation `CreateRemoteAccessSession`: `interactionMode` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Changing the interactive mode of Remote Access sessions is no longer available.", since "2019-09-09").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_devicefarm.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation.
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/devicefarm/2015-06-23/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/devicefarm/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
