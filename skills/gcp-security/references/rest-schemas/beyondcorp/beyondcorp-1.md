---
source:
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1
  - https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha
---

# BeyondCorp API message schemas (beyondcorp) (part 1/2)

## Signature / Usage

Message types referenced by the methods listed under `references/rest/beyondcorp/`.

### `AllocatedConnection`

- Allocated connection of the AppGateway.
- Version: v1 (same fields in v1alpha)

### `AppGateway`

- A BeyondCorp AppGateway resource represents a BeyondCorp protected AppGateway to a remote application. It creates all the necessary GCP components needed for creating a BeyondCorp protected AppGateway. Multiple connectors can be authorised for a single AppGateway.
- Version: v1 (same fields in v1alpha)

### `AppGatewayOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `ApplicationEndpoint`

- ApplicationEndpoint represents a remote application endpoint.
- Version: v1alpha

### `CloudPubSubNotificationConfig`

- The configuration for Pub/Sub messaging for the connector.
- Version: v1alpha

### `CloudSecurityZerotrustApplinkAppConnectorProtoConnectionConfig`

- ConnectionConfig represents a Connection Configuration object.
- Version: v1 (same fields in v1alpha)

### `CloudSecurityZerotrustApplinkAppConnectorProtoConnectorDetails`

- ConnectorDetails reflects the details of a connector.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `CloudSecurityZerotrustApplinkAppConnectorProtoGateway`

- Gateway represents a GCE VM Instance endpoint for use by IAP TCP.
- Version: v1 (same fields in v1alpha)

### `CloudSecurityZerotrustApplinkLogagentProtoLogAgentDetails`

- LogAgentDetails reflects the details of a log agent.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Connection`

- A BeyondCorp Connection resource represents a BeyondCorp protected connection to a remote application. It creates all the necessary GCP components needed for creating a BeyondCorp protected connection. Multiple connectors can be authorised for a single Connection.
- Version: v1alpha

### `ConnectionDetails`

- Details of the Connection.
- Version: v1alpha

### `ConnectionOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1alpha

### `Connector`

- A BeyondCorp connector resource that represents an application facing component deployed proximal to and with direct access to the application instances. It is used to establish connectivity between the remote enterprise environment and GCP. It initiates connections to the applications and can proxy the data from users over the connection.
- Version: v1alpha

### `ConnectorInstanceConfig`

- ConnectorInstanceConfig defines the instance config of a connector.
- Version: v1alpha

### `ConnectorOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1alpha

### `ContainerHealthDetails`

- ContainerHealthDetails reflects the health details of a container.
- Version: v1alpha

### `Empty`

- A generic empty message that you can re-use to avoid defining duplicated empty messages in your APIs. A typical example is to use it as the request or the response type of an API method. For instance: service Foo { rpc Bar(google.protobuf.Empty) returns (google.protobuf.Empty); }
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `Gateway`

- Gateway represents a user facing component that serves as an entrance to enable connectivity.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnection`

- A BeyondCorp AppConnection resource represents a BeyondCorp protected AppConnection to a remote application. It creates all the necessary GCP components needed for creating a BeyondCorp protected AppConnection. Multiple connectors can be authorized for a single AppConnection.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionApplicationEndpoint`

- ApplicationEndpoint represents a remote application endpoint.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionGateway`

- Gateway represents a user facing component that serves as an entrance to enable connectivity.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectionsV1ListAppConnectionsResponse`

- Response message for BeyondCorp.ListAppConnections.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponse`

- Response message for BeyondCorp.ResolveAppConnections.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponseAppConnectionDetails`

- Details of the AppConnection.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnection`

- A BeyondCorp AppConnection resource represents a BeyondCorp protected AppConnection to a remote application. It creates all the necessary GCP components needed for creating a BeyondCorp protected AppConnection. Multiple connectors can be authorized for a single AppConnection.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionApplicationEndpoint`

- ApplicationEndpoint represents a remote application endpoint.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionGateway`

- Gateway represents a user facing component that serves as an entrance to enable connectivity.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectionsV1alphaListAppConnectionsResponse`

- Response message for BeyondCorp.ListAppConnections.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponse`

- Response message for BeyondCorp.ResolveAppConnections.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponseAppConnectionDetails`

- Details of the AppConnection.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnector`

- A BeyondCorp connector resource that represents an application facing component deployed proximal to and with direct access to the application instances. It is used to establish connectivity between the remote enterprise environment and GCP. It initiates connections to the applications and can proxy the data from users over the connection.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorInstanceConfig`

- AppConnectorInstanceConfig defines the instance config of a AppConnector.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfo`

- PrincipalInfo represents an Identity oneof.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfoServiceAccount`

- ServiceAccount represents a GCP service account.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1ContainerHealthDetails`

- ContainerHealthDetails reflects the health details of a container.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectorsV1ImageConfig`

- ImageConfig defines the control plane images to run.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1ListAppConnectorsResponse`

- Response message for BeyondCorp.ListAppConnectors.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1NotificationConfig`

- NotificationConfig defines the mechanisms to notify instance agent.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1NotificationConfigCloudPubSubNotificationConfig`

- The configuration for Pub/Sub messaging for the AppConnector.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1RemoteAgentDetails`

- RemoteAgentDetails reflects the details of a remote agent.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpAppconnectorsV1ResolveInstanceConfigResponse`

- Response message for BeyondCorp.ResolveInstanceConfig.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1ResourceInfo`

- ResourceInfo represents the information or status of an app connector resource component that's used to report on various parts of the system. For example, ResourceInfo can be used to convey the status of a remote_agent, including the status of an appgateway for an runtime environment in a container instance.
- Version: v1

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnector`

- A BeyondCorp connector resource that represents an application facing component deployed proximal to and with direct access to the application instances. It is used to establish connectivity between the remote enterprise environment and GCP. It initiates connections to the applications and can proxy the data from users over the connection.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorInstanceConfig`

- AppConnectorInstanceConfig defines the instance config of a AppConnector.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfo`

- PrincipalInfo represents an Identity oneof.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfoServiceAccount`

- ServiceAccount represents a GCP service account.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaContainerHealthDetails`

- ContainerHealthDetails reflects the health details of a container.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpAppconnectorsV1alphaImageConfig`

- ImageConfig defines the control plane images to run.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaListAppConnectorsResponse`

- Response message for BeyondCorp.ListAppConnectors.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfig`

- NotificationConfig defines the mechanisms to notify instance agent.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfigCloudPubSubNotificationConfig`

- The configuration for Pub/Sub messaging for the AppConnector.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaRemoteAgentDetails`

- RemoteAgentDetails reflects the details of a remote agent.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpAppconnectorsV1alphaResolveInstanceConfigResponse`

- Response message for BeyondCorp.ResolveInstanceConfig.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppconnectorsV1alphaResourceInfo`

- ResourceInfo represents the information or status of an app connector resource component that's used to report on various parts of the system. For example, ResourceInfo can be used to convey the status of a remote_agent, including the status of an appgateway for an runtime environment in a container instance.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppgatewaysV1AppGatewayOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1alpha

### `GoogleCloudBeyondcorpAppgatewaysV1alphaAppGatewayOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudBeyondcorpConnectionsV1alphaConnectionOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudBeyondcorpConnectorsV1alphaConnectorOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1

### `GoogleCloudBeyondcorpConnectorsV1alphaContainerHealthDetails`

- ContainerHealthDetails reflects the health details of a container.
- Version: v1

### `GoogleCloudBeyondcorpConnectorsV1alphaRemoteAgentDetails`

- RemoteAgentDetails reflects the details of a remote agent.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpPartnerservicesV1alphaPartnerServiceOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpPartnerservicesV1mainPartnerServiceOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaAppliedConfig`

- The configuration that was applied to generate the result.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse`

- The response for the configured insight.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaCustomGrouping`

- Customised grouping option that allows setting the group_by fields and also the filters togather for a configured insight request.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsight`

- The Insight object with configuration that was returned and actual list of records.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadata`

- Insight filters, groupings and aggregations that can be applied for the insight. Examples: aggregations, groups, field filters.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadataField`

- Field metadata. Commonly understandable name and description for the field. Multiple such fields constitute the Insight.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse`

- The response for the list of insights.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRow`

- Row of the fetch response consisting of a set of entries.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRowFieldVal`

- Column or key value pair from the request as part of key to use in query or a single pair of the fetch response.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaCancelSubscriptionResponse`

- Response message for BeyondCorp.CancelSubscription
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaListSubscriptionsResponse`

- Response message for BeyondCorp.ListSubscriptions.
- Version: v1alpha

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaRestartSubscriptionResponse`

- Response message for BeyondCorp.RestartSubscription
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription`

- A BeyondCorp Subscription resource represents BeyondCorp Enterprise Subscription. BeyondCorp Enterprise Subscription enables BeyondCorp Enterprise permium features for an organization.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1Application`

- The information about an application resource.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstream`

- Which upstream resource to forward traffic to.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamExternal`

- Endpoints to forward traffic to.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamNetwork`

- Network to forward traffic to.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeaders`

- Contextual headers configuration.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDeviceInfo`

- The delegated device information configuration.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDispatchInfo`

- The delegated dispatch information configuration.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedGroupInfo`

- The delegated group configuration details.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedUserInfo`

- The configuration information for the delegated user.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1EgressPolicy`

- Routing policy information.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1Endpoint`

- Internet Gateway endpoint to forward traffic to.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1EndpointMatcher`

- EndpointMatcher contains the information of the endpoint that will match the application.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1Hub`

- The Hub message contains information pertaining to the regional data path deployments.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1InternetGateway`

- Represents the Internet Gateway configuration.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ListApplicationsResponse`

- Message for response to listing Applications.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ListSecurityGatewaysResponse`

- Message for response to listing SecurityGateways.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1LoggingConfig`

- Configuration for Cloud Logging.
- Version: v1
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpSecuritygatewaysV1ProxyProtocolConfig`

- The configuration for the proxy.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway`

- The information about a security gateway resource.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGatewayOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscovery`

- Settings related to the Service Discovery.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGateway`

- If Service Discovery is done through API, defines its settings.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGatewayOperationDescriptor`

- API operation descriptor.
- Version: v1

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication`

- The information about an application resource.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstream`

- Which upstream resource to forward traffic to.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamExternal`

- Endpoints to forward traffic to.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamNetwork`

- Network to forward traffic to.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeaders`

- Contextual headers configuration.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDeviceInfo`

- The delegated device information configuration.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDispatchInfo`

- The delegated dispatch information configuration.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedGroupInfo`

- The delegated group configuration details.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedUserInfo`

- The configuration information for the delegated user.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEgressPolicy`

- Routing policy information.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpoint`

- Internet Gateway endpoint to forward traffic to.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpointMatcher`

- EndpointMatcher contains the information of the endpoint that will match the application.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaHub`

- The Hub message contains information pertaining to the regional data path deployments.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaInternetGateway`

- Represents the Internet Gateway configuration.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaListApplicationsResponse`

- Message for response to listing Applications.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaListSecurityGatewaysResponse`

- Message for response to listing SecurityGateways.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaLoggingConfig`

- Configuration for Cloud Logging.
- Version: v1alpha
- Fields: none in the Discovery document (REST JSON form: `{}`)

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaProxyProtocolConfig`

- The configuration for the proxy.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway`

- The information about a security gateway resource.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGatewayOperationMetadata`

- Represents the metadata of the long-running operation.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscovery`

- Settings related to the Service Discovery.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGateway`

- If Service Discovery is done through API, defines its settings.
- Version: v1alpha

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGatewayOperationDescriptor`

- API operation descriptor.
- Version: v1alpha

### `GoogleCloudLocationListLocationsResponse`

- The response message for Locations.ListLocations.
- Version: v1 (same fields in v1alpha)

### `GoogleCloudLocationLocation`

- A resource that represents a Google Cloud location.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1AuditConfig`

- Specifies the audit configuration for a service. The configuration determines which permission types are logged, and what identities, if any, are exempted from logging. An AuditConfig must have one or more AuditLogConfigs. If there are AuditConfigs for both `allServices` and a specific service, the union of the two AuditConfigs is used for that service: the log_types specified in each AuditConfig are enabled, and the exempted_members in each AuditLogConfig are exempted. The `Policy` example of this description is shown below with the REST JSON field names. For sampleservice, this policy enables DATA_READ, DATA_WRITE and ADMIN_READ logging. It also exempts `jose@example.com` from DATA_READ logging, and `aliya@example.com` from DATA_WRITE logging.
- Version: v1 (same fields in v1alpha)

Adapted (not in the official docs): the `Policy` example of the Discovery `AuditConfig` description, with the proto field names `audit_configs`, `audit_log_configs`, `log_type` and `exempted_members` written as the REST JSON names `auditConfigs`, `auditLogConfigs`, `logType` and `exemptedMembers` (see Notes).

```json
{
  "auditConfigs": [
    {
      "service": "allServices",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ",
          "exemptedMembers": [
            "user:jose@example.com"
          ]
        },
        {
          "logType": "DATA_WRITE"
        },
        {
          "logType": "ADMIN_READ"
        }
      ]
    },
    {
      "service": "sampleservice.googleapis.com",
      "auditLogConfigs": [
        {
          "logType": "DATA_READ"
        },
        {
          "logType": "DATA_WRITE",
          "exemptedMembers": [
            "user:aliya@example.com"
          ]
        }
      ]
    }
  ]
}
```

### `GoogleIamV1AuditLogConfig`

- Provides the configuration for logging a type of permissions. Example (two `AuditLogConfig` values, the elements of `auditLogConfigs` in an `AuditConfig`, with REST JSON field names; example corrected, see Notes): `{ "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }` and `{ "logType": "DATA_WRITE" }`. This enables 'DATA_READ' and 'DATA_WRITE' logging, while exempting jose@example.com from DATA_READ logging.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1Binding`

- Associates `members`, or principals, with a `role`.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1Policy`

- An Identity and Access Management (IAM) policy, which specifies access controls for Google Cloud resources. A `Policy` is a collection of `bindings`. A `binding` binds one or more `members`, or principals, to a single `role`. Principals can be user accounts, service accounts, Google groups, and domains (such as G Suite). A `role` is a named list of permissions; each `role` can be an IAM predefined role or a user-created custom role. For some types of Google Cloud resources, a `binding` can also specify a `condition`, which is a logical expression that allows access to a resource only if the expression evaluates to `true`. A condition can add constraints based on attributes of the request, the resource, or both. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). The JSON and YAML examples of this description are shown below. For a description of IAM and its features, see the IAM documentation (https://cloud.google.com/iam/docs/).
- Version: v1 (same fields in v1alpha)

Adapted (not in the official docs): the JSON example of the Discovery `Policy` description, quoted as a JSON block; only the trailing comma after the `condition.expression` value is removed, so that the block is valid JSON, and the `domain:google.com` member is written as `domain:example.com` (see Notes).

```json
{
  "bindings": [
    {
      "role": "roles/resourcemanager.organizationAdmin",
      "members": [
        "user:mike@example.com",
        "group:admins@example.com",
        "domain:example.com",
        "serviceAccount:my-project-id@appspot.gserviceaccount.com"
      ]
    },
    {
      "role": "roles/resourcemanager.organizationViewer",
      "members": [
        "user:eve@example.com"
      ],
      "condition": {
        "title": "expirable access",
        "description": "Does not grant access after Sep 2020",
        "expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')"
      }
    }
  ],
  "etag": "BwWWja0YfJA=",
  "version": 3
}
```

Adapted (not in the official docs): the YAML example of the description, with line breaks and indentation restored from the source proto and the `domain:google.com` member written as `domain:example.com` (see Notes).

```yaml
bindings:
- members:
  - user:mike@example.com
  - group:admins@example.com
  - domain:example.com
  - serviceAccount:my-project-id@appspot.gserviceaccount.com
  role: roles/resourcemanager.organizationAdmin
- members:
  - user:eve@example.com
  role: roles/resourcemanager.organizationViewer
  condition:
    title: expirable access
    description: Does not grant access after Sep 2020
    expression: request.time < timestamp('2020-10-01T00:00:00.000Z')
etag: BwWWja0YfJA=
version: 3
```

### `GoogleIamV1SetIamPolicyRequest`

- Request message for `SetIamPolicy` method.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1TestIamPermissionsRequest`

- Request message for `TestIamPermissions` method.
- Version: v1 (same fields in v1alpha)

### `GoogleIamV1TestIamPermissionsResponse`

- Response message for `TestIamPermissions` method.
- Version: v1 (same fields in v1alpha)

### `GoogleLongrunningCancelOperationRequest`

- The request message for Operations.CancelOperation.
- Version: v1 (same fields in v1alpha)
- Fields: none in the Discovery document (REST JSON form: `{}`)

### Shape of `AllocatedConnection`

Generated from the Discovery schema (not in the official docs); values show each field type:

```json
{
  "ingressPort": "integer (int32)",
  "pscUri": "string"
}
```

### Example `AllocatedConnection` value

Generated from the field types (not in the official docs): a JSON value that matches the table, with empty strings, `0` (`1` where the description allows only positive values), `false`, empty arrays and objects (a nested object is left empty, so its required fields are not shown), and for an enum its first value other than `*_UNSPECIFIED` and deprecated values. int64 values are JSON strings, as in the Discovery `format`. It shows the JSON shape only; it is not a request to send as is (fill in the values the method needs, and omit output-only fields in requests). A required string field (`Required.` in its description) takes a placeholder in capitals named after the field, for example `PSC_URI`; replace it with your value.

```json
{
  "ingressPort": 0,
  "pscUri": "PSC_URI"
}
```

## Options / Props

### `AllocatedConnection` fields

| Field | Type | Description |
|---|---|---|
| `ingressPort` | integer (int32) | Required. The ingress port of an allocated connection |
| `pscUri` | string | Required. The PSC uri of an allocated connection |

### `AppGateway` fields

| Field | Type | Description |
|---|---|---|
| `allocatedConnections` | `array<AllocatedConnection>` | Output only. A list of connections allocated for the Gateway |
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the AppGateway. Cannot exceed 64 characters. |
| `hostType` | string enum | Required. The type of hosting used by the AppGateway. Values: `HOST_TYPE_UNSPECIFIED`, `GCP_REGIONAL_MIG`. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the AppGateway. The name is ignored when creating an AppGateway. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The current state of the AppGateway. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `type` | string enum | Required. The type of network connectivity used by the AppGateway. Values: `TYPE_UNSPECIFIED`, `TCP_PROXY`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |
| `uri` | string | Output only. Server-defined URI for this resource. |

### `AppGatewayOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `ApplicationEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Required. Hostname or IP address of the remote application endpoint. |
| `port` | integer (int32) | Required. Port of the remote application endpoint. |

### `CloudPubSubNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubSubscription` | string | The Pub/Sub subscription the connector uses to receive notifications. |

### `CloudSecurityZerotrustApplinkAppConnectorProtoConnectionConfig` fields

| Field | Type | Description |
|---|---|---|
| `applicationEndpoint` | string | application_endpoint is the endpoint of the application the form of host:port. For example, "localhost:80". |
| `applicationName` | string | application_name represents the given name of the application the connection is connecting with. |
| `gateway` | `array<CloudSecurityZerotrustApplinkAppConnectorProtoGateway>` | gateway lists all instances running a gateway in GCP. They all connect to a connector on the host. |
| `name` | string | name is the unique ID for each connection. TODO((internal link)) returns connection name from user-specified name in config. Now, name = ${application_name}:${application_endpoint} |
| `project` | string | project represents the consumer project the connection belongs to. |
| `tunnelsPerGateway` | integer (uint32) | tunnels_per_gateway reflects the number of tunnels between a connector and a gateway. |
| `userPort` | integer (int32) | user_port specifies the reserved port on gateways for user connections. |

### `CloudSecurityZerotrustApplinkAppConnectorProtoGateway` fields

| Field | Type | Description |
|---|---|---|
| `interface` | string | interface specifies the network interface of the gateway to connect to. |
| `name` | string | name is the name of an instance running a gateway. It is the unique ID for a gateway. All gateways under the same connection have the same prefix. It is derived from the gateway URL. For example, name=${instance} assuming a gateway URL. https://www.googleapis.com/compute/${version}/projects/${project}/zones/${zone}/instances/${instance} |
| `port` | integer (uint32) | port specifies the port of the gateway for tunnel connections from the connectors. |
| `project` | string | project is the tenant project the gateway belongs to. Different from the project in the connection, it is a BeyondCorpAPI internally created project to manage all the gateways. It is sharing the same network with the consumer project user owned. It is derived from the gateway URL. For example, project=${project} assuming a gateway URL. https://www.googleapis.com/compute/${version}/projects/${project}/zones/${zone}/instances/${instance} |
| `selfLink` | string | self_link is the gateway URL in the form https://www.googleapis.com/compute/${version}/projects/${project}/zones/${zone}/instances/${instance} |
| `zone` | string | zone represents the zone the instance belongs. It is derived from the gateway URL. For example, zone=${zone} assuming a gateway URL. https://www.googleapis.com/compute/${version}/projects/${project}/zones/${zone}/instances/${instance} |

### `Connection` fields

| Field | Type | Description |
|---|---|---|
| `applicationEndpoint` | ApplicationEndpoint | Required. Address of the remote application endpoint for the BeyondCorp Connection. |
| `connectors` | `array<string>` | Optional. List of \[google.cloud.beyondcorp.v1main.Connector.name\] that are authorised to be associated with this Connection. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the connection. Cannot exceed 64 characters. |
| `gateway` | Gateway | Optional. Gateway used by the connection. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the connection. The name is ignored when creating a connection. |
| `state` | string enum | Output only. The current state of the connection. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `type` | string enum | Required. The type of network connectivity used by the connection. Values: `TYPE_UNSPECIFIED`, `TCP_PROXY`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `ConnectionDetails` fields

| Field | Type | Description |
|---|---|---|
| `connection` | Connection | A BeyondCorp Connection in the project. |
| `recentMigVms` | `array<string>` | If type=GCP_REGIONAL_MIG, contains most recent VM instances, like "https://www.googleapis.com/compute/v1/projects/{project_id}/zones/{zone_id}/instances/{instance_id}". |

### `ConnectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `Connector` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the connector. Cannot exceed 64 characters. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the connector. The name is ignored when creating a connector. |
| `principalInfo` | PrincipalInfo | Required. Principal information about the Identity of the connector. |
| `resourceInfo` | ResourceInfo | Optional. Resource info of the connector. |
| `state` | string enum | Output only. The current state of the connector. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `ConnectorInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageConfig` | ImageConfig | ImageConfig defines the GCR images to run for the remote agent's control plane. |
| `instanceConfig` | `map<string, any>` | The SLM instance agent configuration. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `notificationConfig` | NotificationConfig | NotificationConfig defines the notification mechanism that the remote instance should subscribe to in order to receive notification. |
| `sequenceNumber` | string (int64) | Required. A monotonically increasing number generated and maintained by the API provider. Every time a config changes in the backend, the sequenceNumber should be bumped up to reflect the change. |

### `ConnectorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `ContainerHealthDetails` fields

| Field | Type | Description |
|---|---|---|
| `currentConfigVersion` | string | The version of the current config. |
| `errorMsg` | string | The latest error message. |
| `expectedConfigVersion` | string | The version of the expected config. |
| `extendedStatus` | `map<string, string>` | The extended status. Such as ExitCode, StartedAt, FinishedAt, etc. |

### `Gateway` fields

| Field | Type | Description |
|---|---|---|
| `type` | string enum | Required. The type of hosting used by the gateway. Values: `TYPE_UNSPECIFIED`, `GCP_REGIONAL_MIG`. |
| `uri` | string | Output only. Server-defined URI for this resource. |
| `userPort` | integer (int32) | Output only. User port reserved on the gateways for this connection, if not specified or zero, the default port is 19443. |

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnection` fields

| Field | Type | Description |
|---|---|---|
| `applicationEndpoint` | GoogleCloudBeyondcorpAppconnectionsV1AppConnectionApplicationEndpoint | Required. Address of the remote application endpoint for the BeyondCorp AppConnection. |
| `connectors` | `array<string>` | Optional. List of \[google.cloud.beyondcorp.v1main.Connector.name\] that are authorized to be associated with this AppConnection. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the AppConnection. Cannot exceed 64 characters. |
| `gateway` | GoogleCloudBeyondcorpAppconnectionsV1AppConnectionGateway | Optional. Gateway used by the AppConnection. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the AppConnection. The name is ignored when creating a AppConnection. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The current state of the AppConnection. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `type` | string enum | Required. The type of network connectivity used by the AppConnection. Values: `TYPE_UNSPECIFIED`, `TCP_PROXY`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionApplicationEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Required. Hostname or IP address of the remote application endpoint. |
| `port` | integer (int32) | Required. Port of the remote application endpoint. |

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionGateway` fields

| Field | Type | Description |
|---|---|---|
| `appGateway` | string | Required. AppGateway name in following format: `projects/{project_id}/locations/{location_id}/appgateways/{gateway_id}` |
| `ingressPort` | integer (int32) | Output only. Ingress port reserved on the gateways for this AppConnection, if not specified or zero, the default port is 19443. |
| `l7psc` | string | Output only. L7 private service connection for this resource. |
| `type` | string enum | Required. The type of hosting used by the gateway. Values: `TYPE_UNSPECIFIED`, `GCP_REGIONAL_MIG`. |
| `uri` | string | Output only. Server-defined URI for this resource. |

### `GoogleCloudBeyondcorpAppconnectionsV1AppConnectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpAppconnectionsV1ListAppConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnections` | `array<GoogleCloudBeyondcorpAppconnectionsV1AppConnection>` | A list of BeyondCorp AppConnections in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnectionDetails` | `array<GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponseAppConnectionDetails>` | A list of BeyondCorp AppConnections with details in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectionsV1ResolveAppConnectionsResponseAppConnectionDetails` fields

| Field | Type | Description |
|---|---|---|
| `appConnection` | GoogleCloudBeyondcorpAppconnectionsV1AppConnection | A BeyondCorp AppConnection in the project. |
| `recentMigVms` | `array<string>` | If type=GCP_REGIONAL_MIG, contains most recent VM instances, like `https://www.googleapis.com/compute/v1/projects/{project_id}/zones/{zone_id}/instances/{instance_id}`. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnection` fields

| Field | Type | Description |
|---|---|---|
| `applicationEndpoint` | GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionApplicationEndpoint | Required. Address of the remote application endpoint for the BeyondCorp AppConnection. |
| `connectors` | `array<string>` | Optional. List of \[google.cloud.beyondcorp.v1main.Connector.name\] that are authorized to be associated with this AppConnection. |
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the AppConnection. Cannot exceed 64 characters. |
| `gateway` | GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionGateway | Optional. Gateway used by the AppConnection. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the AppConnection. The name is ignored when creating a AppConnection. |
| `satisfiesPzi` | boolean | Output only. Reserved for future use. |
| `satisfiesPzs` | boolean | Output only. Reserved for future use. |
| `state` | string enum | Output only. The current state of the AppConnection. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `type` | string enum | Required. The type of network connectivity used by the AppConnection. Values: `TYPE_UNSPECIFIED`, `TCP_PROXY`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionApplicationEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `host` | string | Required. Hostname or IP address of the remote application endpoint. |
| `port` | integer (int32) | Required. Port of the remote application endpoint. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionGateway` fields

| Field | Type | Description |
|---|---|---|
| `appGateway` | string | Required. AppGateway name in following format: `projects/{project_id}/locations/{location_id}/appgateways/{gateway_id}` |
| `ingressPort` | integer (int32) | Output only. Ingress port reserved on the gateways for this AppConnection, if not specified or zero, the default port is 19443. |
| `l7psc` | string | Output only. L7 private service connection for this resource. |
| `type` | string enum | Required. The type of hosting used by the gateway. Values: `TYPE_UNSPECIFIED`, `GCP_REGIONAL_MIG`. |
| `uri` | string | Output only. Server-defined URI for this resource. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaListAppConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnections` | `array<GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnection>` | A list of BeyondCorp AppConnections in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnectionDetails` | `array<GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponseAppConnectionDetails>` | A list of BeyondCorp AppConnections with details in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectionsV1alphaResolveAppConnectionsResponseAppConnectionDetails` fields

| Field | Type | Description |
|---|---|---|
| `appConnection` | GoogleCloudBeyondcorpAppconnectionsV1alphaAppConnection | A BeyondCorp AppConnection in the project. |
| `recentMigVms` | `array<string>` | If type=GCP_REGIONAL_MIG, contains most recent VM instances, like `https://www.googleapis.com/compute/v1/projects/{project_id}/zones/{zone_id}/instances/{instance_id}`. |

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnector` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the AppConnector. Cannot exceed 64 characters. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the AppConnector. The name is ignored when creating a AppConnector. |
| `principalInfo` | GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfo | Required. Principal information about the Identity of the AppConnector. |
| `resourceInfo` | GoogleCloudBeyondcorpAppconnectorsV1ResourceInfo | Optional. Resource info of the connector. |
| `state` | string enum | Output only. The current state of the AppConnector. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageConfig` | GoogleCloudBeyondcorpAppconnectorsV1ImageConfig | ImageConfig defines the GCR images to run for the remote agent's control plane. |
| `instanceConfig` | `map<string, any>` | The SLM instance agent configuration. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `notificationConfig` | GoogleCloudBeyondcorpAppconnectorsV1NotificationConfig | NotificationConfig defines the notification mechanism that the remote instance should subscribe to in order to receive notification. |
| `sequenceNumber` | string (int64) | Required. A monotonically increasing number generated and maintained by the API provider. Every time a config changes in the backend, the sequenceNumber should be bumped up to reflect the change. |

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfo` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfoServiceAccount | A GCP service account. |

### `GoogleCloudBeyondcorpAppconnectorsV1AppConnectorPrincipalInfoServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |

### `GoogleCloudBeyondcorpAppconnectorsV1ContainerHealthDetails` fields

| Field | Type | Description |
|---|---|---|
| `currentConfigVersion` | string | The version of the current config. |
| `errorMsg` | string | The latest error message. |
| `expectedConfigVersion` | string | The version of the expected config. |
| `extendedStatus` | `map<string, string>` | The extended status. Such as ExitCode, StartedAt, FinishedAt, etc. |

### `GoogleCloudBeyondcorpAppconnectorsV1ImageConfig` fields

| Field | Type | Description |
|---|---|---|
| `stableImage` | string | The stable image that the remote agent will fallback to if the target image fails. Format would be a gcr image path, e.g.: gcr.io/PROJECT-ID/my-image:tag1 |
| `targetImage` | string | The initial image the remote agent will attempt to run for the control plane. Format would be a gcr image path, e.g.: gcr.io/PROJECT-ID/my-image:tag1 |

### `GoogleCloudBeyondcorpAppconnectorsV1ListAppConnectorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnectors` | `array<GoogleCloudBeyondcorpAppconnectorsV1AppConnector>` | A list of BeyondCorp AppConnectors in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectorsV1NotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubNotification` | GoogleCloudBeyondcorpAppconnectorsV1NotificationConfigCloudPubSubNotificationConfig | Cloud Pub/Sub Configuration to receive notifications. |

### `GoogleCloudBeyondcorpAppconnectorsV1NotificationConfigCloudPubSubNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubSubscription` | string | The Pub/Sub subscription the AppConnector uses to receive notifications. |

### `GoogleCloudBeyondcorpAppconnectorsV1ResolveInstanceConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `instanceConfig` | GoogleCloudBeyondcorpAppconnectorsV1AppConnectorInstanceConfig | AppConnectorInstanceConfig. |

### `GoogleCloudBeyondcorpAppconnectorsV1ResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. Unique Id for the resource. |
| `resource` | `map<string, any>` | Specific details for the resource. This is for internal use only. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `status` | string enum | Overall health status. Overall status is derived based on the status of each sub level resources. Values: `HEALTH_STATUS_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `UNRESPONSIVE`, `DEGRADED`. |
| `sub` | `array<GoogleCloudBeyondcorpAppconnectorsV1ResourceInfo>` | List of Info for the sub level resources. |
| `time` | string (google-datetime) | The timestamp to collect the info. It is suggested to be set by the topmost level resource only. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnector` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the AppConnector. Cannot exceed 64 characters. |
| `labels` | `map<string, string>` | Optional. Resource labels to represent user provided metadata. |
| `name` | string | Required. Unique resource name of the AppConnector. The name is ignored when creating a AppConnector. |
| `principalInfo` | GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfo | Required. Principal information about the Identity of the AppConnector. |
| `resourceInfo` | GoogleCloudBeyondcorpAppconnectorsV1alphaResourceInfo | Optional. Resource info of the connector. |
| `state` | string enum | Output only. The current state of the AppConnector. Values: `STATE_UNSPECIFIED`, `CREATING`, `CREATED`, `UPDATING`, `DELETING`, `DOWN`. |
| `uid` | string | Output only. A unique identifier for the instance generated by the system. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorInstanceConfig` fields

| Field | Type | Description |
|---|---|---|
| `imageConfig` | GoogleCloudBeyondcorpAppconnectorsV1alphaImageConfig | ImageConfig defines the GCR images to run for the remote agent's control plane. |
| `instanceConfig` | `map<string, any>` | The SLM instance agent configuration. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `notificationConfig` | GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfig | NotificationConfig defines the notification mechanism that the remote instance should subscribe to in order to receive notification. |
| `sequenceNumber` | string (int64) | Required. A monotonically increasing number generated and maintained by the API provider. Every time a config changes in the backend, the sequenceNumber should be bumped up to reflect the change. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfo` fields

| Field | Type | Description |
|---|---|---|
| `serviceAccount` | GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfoServiceAccount | A GCP service account. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorPrincipalInfoServiceAccount` fields

| Field | Type | Description |
|---|---|---|
| `email` | string | Email address of the service account. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaContainerHealthDetails` fields

| Field | Type | Description |
|---|---|---|
| `currentConfigVersion` | string | The version of the current config. |
| `errorMsg` | string | The latest error message. |
| `expectedConfigVersion` | string | The version of the expected config. |
| `extendedStatus` | `map<string, string>` | The extended status. Such as ExitCode, StartedAt, FinishedAt, etc. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaImageConfig` fields

| Field | Type | Description |
|---|---|---|
| `stableImage` | string | The stable image that the remote agent will fallback to if the target image fails. Format would be a gcr image path, e.g.: gcr.io/PROJECT-ID/my-image:tag1 |
| `targetImage` | string | The initial image the remote agent will attempt to run for the control plane. Format would be a gcr image path, e.g.: gcr.io/PROJECT-ID/my-image:tag1 |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaListAppConnectorsResponse` fields

| Field | Type | Description |
|---|---|---|
| `appConnectors` | `array<GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnector>` | A list of BeyondCorp AppConnectors in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubNotification` | GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfigCloudPubSubNotificationConfig | Cloud Pub/Sub Configuration to receive notifications. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaNotificationConfigCloudPubSubNotificationConfig` fields

| Field | Type | Description |
|---|---|---|
| `pubsubSubscription` | string | The Pub/Sub subscription the AppConnector uses to receive notifications. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaResolveInstanceConfigResponse` fields

| Field | Type | Description |
|---|---|---|
| `instanceConfig` | GoogleCloudBeyondcorpAppconnectorsV1alphaAppConnectorInstanceConfig | AppConnectorInstanceConfig. |

### `GoogleCloudBeyondcorpAppconnectorsV1alphaResourceInfo` fields

| Field | Type | Description |
|---|---|---|
| `id` | string | Required. Unique Id for the resource. |
| `resource` | `map<string, any>` | Specific details for the resource. This is for internal use only. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `status` | string enum | Overall health status. Overall status is derived based on the status of each sub level resources. Values: `HEALTH_STATUS_UNSPECIFIED`, `HEALTHY`, `UNHEALTHY`, `UNRESPONSIVE`, `DEGRADED`. |
| `sub` | `array<GoogleCloudBeyondcorpAppconnectorsV1alphaResourceInfo>` | List of Info for the sub level resources. |
| `time` | string (google-datetime) | The timestamp to collect the info. It is suggested to be set by the topmost level resource only. |

### `GoogleCloudBeyondcorpAppgatewaysV1AppGatewayOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpAppgatewaysV1alphaAppGatewayOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have google.longrunning.Operation.error value with a google.rpc.Status.code of `1`, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpConnectionsV1alphaConnectionOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpConnectorsV1alphaConnectorOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpConnectorsV1alphaContainerHealthDetails` fields

| Field | Type | Description |
|---|---|---|
| `currentConfigVersion` | string | The version of the current config. |
| `errorMsg` | string | The latest error message. |
| `expectedConfigVersion` | string | The version of the expected config. |
| `extendedStatus` | `map<string, string>` | The extended status. Such as ExitCode, StartedAt, FinishedAt, etc. |

### `GoogleCloudBeyondcorpPartnerservicesV1alphaPartnerServiceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the caller has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpPartnerservicesV1mainPartnerServiceOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the caller has requested cancellation of the operation. Operations that have successfully been cancelled have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaAppliedConfig` fields

| Field | Type | Description |
|---|---|---|
| `aggregation` | string enum | Output only. Aggregation type applied. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `customGrouping` | GoogleCloudBeyondcorpSaasplatformInsightsV1alphaCustomGrouping | Output only. Customised grouping applied. |
| `endTime` | string (google-datetime) | Output only. Ending time for the duration for which insight was pulled. |
| `fieldFilter` | string | Output only. Filters applied. |
| `group` | string | Output only. Group id of the grouping applied. |
| `startTime` | string (google-datetime) | Output only. Starting time for the duration for which insight was pulled. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaConfiguredInsightResponse` fields

| Field | Type | Description |
|---|---|---|
| `appliedConfig` | GoogleCloudBeyondcorpSaasplatformInsightsV1alphaAppliedConfig | Output only. Applied insight config to generate the result data rows. |
| `nextPageToken` | string | Output only. Next page token to be fetched. Set to empty or NULL if there are no more pages available. |
| `rows` | `array<GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRow>` | Output only. Result rows returned containing the required value(s) for configured insight. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaCustomGrouping` fields

| Field | Type | Description |
|---|---|---|
| `fieldFilter` | string | Optional. Filterable parameters to be added to the grouping clause. Available fields could be fetched by calling insight list and get APIs in `BASIC` view. `=` is the only comparison operator supported. `AND` is the only logical operator supported. Usage: field_filter="fieldName1=fieldVal1 AND fieldName2=fieldVal2". NOTE: Only `AND` conditions are allowed. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for the filtering the corresponding fields in this filter field. (These expressions are based on the filter language described at https://google.aip.dev/160). |
| `groupFields` | `array<string>` | Required. Fields to be used for grouping. NOTE: Use the `filter_alias` from `Insight.Metadata.Field` message for declaring the fields to be grouped-by here. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsight` fields

| Field | Type | Description |
|---|---|---|
| `appliedConfig` | GoogleCloudBeyondcorpSaasplatformInsightsV1alphaAppliedConfig | Output only. Applied insight config to generate the result data rows. |
| `metadata` | GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadata | Output only. Metadata for the Insight. |
| `name` | string | Output only. The insight resource name. e.g. `organizations/{organization_id}/locations/{location_id}/insights/{insight_id}` OR `projects/{project_id}/locations/{location_id}/insights/{insight_id}`. |
| `rows` | `array<GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRow>` | Output only. Result rows returned containing the required value(s). |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadata` fields

| Field | Type | Description |
|---|---|---|
| `aggregations` | `array<string enum>` | Output only. List of aggregation types available for insight. Values: `AGGREGATION_UNSPECIFIED`, `HOURLY`, `DAILY`, `WEEKLY`, `MONTHLY`, `CUSTOM_DATE_RANGE`. |
| `category` | string | Output only. Category of the insight. |
| `displayName` | string | Output only. Common name of the insight. |
| `fields` | `array<GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadataField>` | Output only. List of fields available for insight. |
| `groups` | `array<string>` | Output only. List of groupings available for insight. |
| `subCategory` | string | Output only. Sub-Category of the insight. |
| `type` | string | Output only. Type of the insight. It is metadata describing whether the insight is a metric (e.g. count) or a report (e.g. list, status). |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsightMetadataField` fields

| Field | Type | Description |
|---|---|---|
| `description` | string | Output only. Description of the field. |
| `displayName` | string | Output only. Name of the field. |
| `filterAlias` | string | Output only. Field name to be used in filter while requesting configured insight filtered on this field. |
| `filterable` | boolean | Output only. Indicates whether the field can be used for filtering. |
| `groupable` | boolean | Output only. Indicates whether the field can be used for grouping in custom grouping request. |
| `id` | string | Output only. Field id for which this is the metadata. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaListInsightsResponse` fields

| Field | Type | Description |
|---|---|---|
| `insights` | `array<GoogleCloudBeyondcorpSaasplatformInsightsV1alphaInsight>` | Output only. List of all insights. |
| `nextPageToken` | string | Output only. Next page token to be fetched. Set to empty or NULL if there are no more pages available. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRow` fields

| Field | Type | Description |
|---|---|---|
| `fieldValues` | `array<GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRowFieldVal>` | Output only. Columns/entries/key-vals in the result. |

### `GoogleCloudBeyondcorpSaasplatformInsightsV1alphaRowFieldVal` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | Output only. Name of the field. |
| `filterAlias` | string | Output only. Field name to be used in filter while requesting configured insight filtered on this field. |
| `id` | string | Output only. Field id. |
| `value` | string | Output only. Value of the field in string format. Acceptable values are strings or numbers. |

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaCancelSubscriptionResponse` fields

| Field | Type | Description |
|---|---|---|
| `effectiveCancellationTime` | string (google-datetime) | Time when the cancellation will become effective |

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaListSubscriptionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `subscriptions` | `array<GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription>` | A list of BeyondCorp Subscriptions in the organization. |

### `GoogleCloudBeyondcorpSaasplatformSubscriptionsV1alphaSubscription` fields

| Field | Type | Description |
|---|---|---|
| `autoRenewEnabled` | boolean | Output only. Represents that, if subscription will renew or end when the term ends. |
| `billingAccount` | string | Optional. Name of the billing account in the format. e.g. billingAccounts/123456-123456-123456 Required if Subscription is of Paid type. |
| `createTime` | string (google-datetime) | Output only. Create time of the subscription. |
| `csgCustomer` | boolean | Optional. Whether the subscription is being created as part of the Citrix flow. If this field is set to true, the subscription should have both the start_time and end_time set in the request and the billing account used will be the Citrix master billing account regardless of what its set to in the request. This field can only be set to true in create requests. |
| `endTime` | string (google-datetime) | Optional. End time of the subscription. |
| `name` | string | Identifier. Unique resource name of the Subscription. The name is ignored when creating a subscription. |
| `seatCount` | string (int64) | Optional. Number of seats in the subscription. |
| `signupSource` | string | Optional. Input only. The source from which the subscription was initiated, for example "admin-console-browser-overview" or "admin-console-security-insights". |
| `sku` | string enum | Required. SKU of subscription. Values: `SKU_UNSPECIFIED`, `BCE_STANDARD_SKU`. |
| `startTime` | string (google-datetime) | Optional. Start time of the subscription. |
| `state` | string enum | Output only. The current state of the subscription. Values: `STATE_UNSPECIFIED`, `ACTIVE`, `INACTIVE`, `COMPLETED`. |
| `subscriberType` | string enum | Output only. Type of subscriber. Values: `SUBSCRIBER_TYPE_UNSPECIFIED`, `ONLINE`, `OFFLINE`, `CEP_TRIAL`. |
| `type` | string enum | Required. Type of subscription. Values: `TYPE_UNSPECIFIED`, `TRIAL`, `PAID`, `ALLOWLIST`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1Application` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the application resource. Cannot exceed 64 characters. |
| `endpointMatchers` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1EndpointMatcher>` | Optional. An array of conditions to match the application's network endpoint. Each element in the array is an EndpointMatcher object, which defines a specific combination of a hostname pattern and one or more ports. The application is considered matched if at least one of the EndpointMatcher conditions in this array is met (the conditions are combined using OR logic). Each EndpointMatcher must contain a hostname pattern, such as "example.com", and one or more port numbers specified as a string, such as "443". Hostname and port number examples: "\*.example.com", "443" "example.com" and "22" "example.com" and "22,33" |
| `name` | string | Identifier. Name of the resource. |
| `schema` | string enum | Optional. Type of the external application. Values: `SCHEMA_UNSPECIFIED`, `PROXY_GATEWAY`, `API_GATEWAY`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |
| `upstreams` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstream>` | Optional. Which upstream resources to forward traffic to. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstream` fields

| Field | Type | Description |
|---|---|---|
| `egressPolicy` | GoogleCloudBeyondcorpSecuritygatewaysV1EgressPolicy | Optional. Routing policy information. |
| `external` | GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamExternal | List of the external endpoints to forward traffic to. |
| `network` | GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamNetwork | Network to forward traffic to. |
| `proxyProtocol` | GoogleCloudBeyondcorpSecuritygatewaysV1ProxyProtocolConfig | Optional. Enables proxy protocol configuration for the upstream. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamExternal` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1Endpoint>` | Required. List of the endpoints to forward traffic to. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ApplicationUpstreamNetwork` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Network name is of the format: \`projects/{project}/global/networks/{network} |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeaders` fields

| Field | Type | Description |
|---|---|---|
| `deviceInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDeviceInfo | Optional. The device information configuration. |
| `dispatchInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDispatchInfo | Optional. The dispatch information configuration. |
| `groupInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedGroupInfo | Optional. Group details. |
| `outputType` | string enum | Optional. Default output type for all enabled headers. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |
| `userInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedUserInfo | Optional. User details. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDeviceInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type details for the delegated device. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedDispatchInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type details for the delegated dispatch information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedGroupInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type of the delegated group information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeadersDelegatedUserInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The delegated user's information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1EgressPolicy` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<string>` | Required. List of the regions where the application sends traffic. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1Endpoint` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname of the endpoint. |
| `port` | integer (int32) | Required. Port of the endpoint. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1EndpointMatcher` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname of the application. |
| `ports` | `array<integer (int32)>` | Required. The ports of the application. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1Hub` fields

| Field | Type | Description |
|---|---|---|
| `internetGateway` | GoogleCloudBeyondcorpSecuritygatewaysV1InternetGateway | Optional. Internet Gateway configuration. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1InternetGateway` fields

| Field | Type | Description |
|---|---|---|
| `assignedIps` | `array<string>` | Output only. List of IP addresses assigned to the Cloud NAT. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ListApplicationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `applications` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1Application>` | A list of BeyondCorp Application in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ListSecurityGatewaysResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `securityGateways` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway>` | A list of BeyondCorp SecurityGateway in the project. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ProxyProtocolConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedClientHeaders` | `array<string>` | Optional. List of the allowed client header names. |
| `clientIp` | boolean | Optional. Client IP configuration. The client IP address is included if true. |
| `contextualHeaders` | GoogleCloudBeyondcorpSecuritygatewaysV1ContextualHeaders | Optional. Configuration for the contextual headers. |
| `gatewayIdentity` | string enum | Optional. The security gateway identity configuration. Values: `GATEWAY_IDENTITY_UNSPECIFIED`, `RESOURCE_NAME`. |
| `metadataHeaders` | `map<string, string>` | Optional. Custom resource specific headers along with the values. The names should conform to RFC 9110: >Field names can contain alphanumeric characters, hyphens, and periods, can contain only ASCII-printable characters and tabs, and must start with a letter. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGateway` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `delegatingServiceAccount` | string | Output only. Service account used for operations that involve resources in consumer projects. |
| `displayName` | string | Optional. An arbitrary user-provided name for the SecurityGateway. Cannot exceed 64 characters. |
| `externalIps` | `array<string>` | Output only. IP addresses that will be used for establishing connection to the endpoints. |
| `hubs` | `map<string, GoogleCloudBeyondcorpSecuritygatewaysV1Hub>` | Optional. Map of Hubs that represents regional data path deployment with GCP region as a key. |
| `logging` | GoogleCloudBeyondcorpSecuritygatewaysV1LoggingConfig | Optional. Configuration for Cloud Logging. If this field is present, the logging will be enabled. |
| `name` | string | Identifier. Name of the resource. |
| `proxyProtocolConfig` | GoogleCloudBeyondcorpSecuritygatewaysV1ProxyProtocolConfig | Optional. Shared proxy configuration for all apps. |
| `serviceDiscovery` | GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscovery | Optional. Settings related to the Service Discovery. |
| `state` | string enum | Output only. The operational state of the SecurityGateway. Values: `STATE_UNSPECIFIED`, `CREATING`, `UPDATING`, `DELETING`, `RUNNING`, `DOWN`, `ERROR`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1SecurityGatewayOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscovery` fields

| Field | Type | Description |
|---|---|---|
| `apiGateway` | GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGateway | Optional. External API configuration. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGateway` fields

| Field | Type | Description |
|---|---|---|
| `resourceOverride` | GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGatewayOperationDescriptor | Optional. Enables fetching resource model updates to alter service behavior per Chrome profile. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1ServiceDiscoveryApiGatewayOperationDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Optional. Contains the URI path fragment where HTTP request is sent. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `displayName` | string | Optional. An arbitrary user-provided name for the application resource. Cannot exceed 64 characters. |
| `endpointMatchers` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpointMatcher>` | Optional. An array of conditions to match the application's network endpoint. Each element in the array is an EndpointMatcher object, which defines a specific combination of a hostname pattern and one or more ports. The application is considered matched if at least one of the EndpointMatcher conditions in this array is met (the conditions are combined using OR logic). Each EndpointMatcher must contain a hostname pattern, such as "example.com", and one or more port numbers specified as a string, such as "443". Hostname and port number examples: "\*.example.com", "443" "example.com" and "22" "example.com" and "22,33" |
| `name` | string | Identifier. Name of the resource. |
| `schema` | string enum | Optional. Type of the external application. Values: `SCHEMA_UNSPECIFIED`, `PROXY_GATEWAY`, `API_GATEWAY`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |
| `upstreams` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstream>` | Optional. Which upstream resources to forward traffic to. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstream` fields

| Field | Type | Description |
|---|---|---|
| `egressPolicy` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaEgressPolicy | Optional. Routing policy information. |
| `external` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamExternal | List of the external endpoints to forward traffic to. |
| `network` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamNetwork | Network to forward traffic to. |
| `proxyProtocol` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaProxyProtocolConfig | Optional. Enables proxy protocol configuration for the upstream. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamExternal` fields

| Field | Type | Description |
|---|---|---|
| `endpoints` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpoint>` | Required. List of the endpoints to forward traffic to. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplicationUpstreamNetwork` fields

| Field | Type | Description |
|---|---|---|
| `name` | string | Required. Network name is of the format: \`projects/{project}/global/networks/{network} |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeaders` fields

| Field | Type | Description |
|---|---|---|
| `deviceInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDeviceInfo | Optional. The device information configuration. |
| `dispatchInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDispatchInfo | Optional. The dispatch information configuration. |
| `groupInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedGroupInfo | Optional. Group details. |
| `outputType` | string enum | Optional. Default output type for all enabled headers. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |
| `userInfo` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedUserInfo | Optional. User details. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDeviceInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type details for the delegated device. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedDispatchInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type details for the delegated dispatch information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedGroupInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The output type of the delegated group information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeadersDelegatedUserInfo` fields

| Field | Type | Description |
|---|---|---|
| `outputType` | string enum | Optional. The delegated user's information. Values: `OUTPUT_TYPE_UNSPECIFIED`, `PROTOBUF`, `JSON`, `NONE`. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEgressPolicy` fields

| Field | Type | Description |
|---|---|---|
| `regions` | `array<string>` | Required. List of the regions where the application sends traffic. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpoint` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname of the endpoint. |
| `port` | integer (int32) | Required. Port of the endpoint. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaEndpointMatcher` fields

| Field | Type | Description |
|---|---|---|
| `hostname` | string | Required. Hostname of the application. |
| `ports` | `array<integer (int32)>` | Required. The ports of the application. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaHub` fields

| Field | Type | Description |
|---|---|---|
| `internetGateway` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaInternetGateway | Optional. Internet Gateway configuration. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaInternetGateway` fields

| Field | Type | Description |
|---|---|---|
| `assignedIps` | `array<string>` | Output only. List of IP addresses assigned to the Cloud NAT. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaListApplicationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `applications` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1alphaApplication>` | A list of BeyondCorp Application in the project. |
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaListSecurityGatewaysResponse` fields

| Field | Type | Description |
|---|---|---|
| `nextPageToken` | string | A token to retrieve the next page of results, or empty if there are no more results in the list. |
| `securityGateways` | `array<GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway>` | A list of BeyondCorp SecurityGateway in the project. |
| `unreachable` | `array<string>` | A list of locations that could not be reached. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaProxyProtocolConfig` fields

| Field | Type | Description |
|---|---|---|
| `allowedClientHeaders` | `array<string>` | Optional. List of the allowed client header names. |
| `clientIp` | boolean | Optional. Client IP configuration. The client IP address is included if true. |
| `contextualHeaders` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaContextualHeaders | Optional. Configuration for the contextual headers. |
| `gatewayIdentity` | string enum | Optional. The security gateway identity configuration. Values: `GATEWAY_IDENTITY_UNSPECIFIED`, `RESOURCE_NAME`. |
| `metadataHeaders` | `map<string, string>` | Optional. Custom resource specific headers along with the values. The names should conform to RFC 9110: >Field names can contain alphanumeric characters, hyphens, and periods, can contain only ASCII-printable characters and tabs, and must start with a letter. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGateway` fields

| Field | Type | Description |
|---|---|---|
| `createTime` | string (google-datetime) | Output only. Timestamp when the resource was created. |
| `delegatingServiceAccount` | string | Output only. Service account used for operations that involve resources in consumer projects. |
| `displayName` | string | Optional. An arbitrary user-provided name for the SecurityGateway. Cannot exceed 64 characters. |
| `externalIps` | `array<string>` | Output only. IP addresses that will be used for establishing connection to the endpoints. |
| `hubs` | `map<string, GoogleCloudBeyondcorpSecuritygatewaysV1alphaHub>` | Optional. Map of Hubs that represents regional data path deployment with GCP region as a key. |
| `logging` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaLoggingConfig | Optional. Configuration for Cloud Logging. If this field is present, the logging will be enabled. |
| `name` | string | Identifier. Name of the resource. |
| `proxyProtocolConfig` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaProxyProtocolConfig | Optional. Shared proxy configuration for all apps. |
| `serviceDiscovery` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscovery | Optional. Settings related to the Service Discovery. |
| `state` | string enum | Output only. The operational state of the SecurityGateway. Values: `STATE_UNSPECIFIED`, `CREATING`, `UPDATING`, `DELETING`, `RUNNING`, `DOWN`, `ERROR`. |
| `updateTime` | string (google-datetime) | Output only. Timestamp when the resource was last modified. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaSecurityGatewayOperationMetadata` fields

| Field | Type | Description |
|---|---|---|
| `apiVersion` | string | Output only. API version used to start the operation. |
| `createTime` | string (google-datetime) | Output only. The time the operation was created. |
| `endTime` | string (google-datetime) | Output only. The time the operation finished running. |
| `requestedCancellation` | boolean | Output only. Identifies whether the user has requested cancellation of the operation. Operations that have been cancelled successfully have Operation.error value with a google.rpc.Status.code of 1, corresponding to `Code.CANCELLED`. |
| `statusMessage` | string | Output only. Human-readable status of the operation, if any. |
| `target` | string | Output only. Server-defined resource path for the target of the operation. |
| `verb` | string | Output only. Name of the verb executed by the operation. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscovery` fields

| Field | Type | Description |
|---|---|---|
| `apiGateway` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGateway | Optional. External API configuration. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGateway` fields

| Field | Type | Description |
|---|---|---|
| `resourceOverride` | GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGatewayOperationDescriptor | Optional. Enables fetching resource model updates to alter service behavior per Chrome profile. |

### `GoogleCloudBeyondcorpSecuritygatewaysV1alphaServiceDiscoveryApiGatewayOperationDescriptor` fields

| Field | Type | Description |
|---|---|---|
| `path` | string | Optional. Contains the URI path fragment where HTTP request is sent. |

### `GoogleCloudLocationListLocationsResponse` fields

| Field | Type | Description |
|---|---|---|
| `locations` | `array<GoogleCloudLocationLocation>` | A list of locations that matches the specified filter in the request. |
| `nextPageToken` | string | The standard List next-page token. |

### `GoogleCloudLocationLocation` fields

| Field | Type | Description |
|---|---|---|
| `displayName` | string | The friendly name for this location, typically a nearby city name. For example, "Tokyo". |
| `labels` | `map<string, string>` | Cross-service attributes for the location. For example {"cloud.googleapis.com/region": "us-east1"} |
| `locationId` | string | The canonical id for this location. For example: `"us-east1"`. |
| `metadata` | `map<string, any>` | Service-specific metadata. For example the available capacity at the given location. `google.protobuf.Any` in REST JSON: an object with `@type` (the type URL) and the fields of that message; see Notes. |
| `name` | string | Resource name for the location, which may vary between implementations. For example: `"projects/example-project/locations/us-east1"` |

### `GoogleIamV1AuditConfig` fields

| Field | Type | Description |
|---|---|---|
| `auditLogConfigs` | `array<GoogleIamV1AuditLogConfig>` | The configuration for logging of each type of permission. |
| `service` | string | Specifies a service that will be enabled for audit logging. For example, `storage.googleapis.com`, `cloudsql.googleapis.com`. `allServices` is a special value that covers all services. |

### `GoogleIamV1AuditLogConfig` fields

| Field | Type | Description |
|---|---|---|
| `exemptedMembers` | `array<string>` | Specifies the identities that do not cause logging for this type of permission. Follows the same format of Binding.members. |
| `logType` | string enum | The log type that this config enables. Values: `LOG_TYPE_UNSPECIFIED`, `ADMIN_READ`, `DATA_WRITE`, `DATA_READ`. |

### `GoogleIamV1Binding` fields

| Field | Type | Description |
|---|---|---|
| `condition` | GoogleTypeExpr | The condition that is associated with this binding. If the condition evaluates to `true`, then this binding applies to the current request. If the condition evaluates to `false`, then this binding does not apply to the current request. However, a different role binding might grant the same role to one or more of the principals in this binding. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |
| `members` | `array<string>` | Specifies the principals requesting access for a Google Cloud resource. `members` can have the following values: \* `allUsers`: A special identifier that represents anyone who is on the internet; with or without a Google account. \* `allAuthenticatedUsers`: A special identifier that represents anyone who is authenticated with a Google account or a service account. Does not include identities that come from external identity providers (IdPs) through identity federation. \* `user:{emailid}`: An email address that represents a specific Google account. For example, `alice@example.com` . \* `serviceAccount:{emailid}`: An email address that represents a Google service account. For example, `my-other-app@appspot.gserviceaccount.com`. \* `serviceAccount:{projectid}.svc.id.goog[{namespace}/{kubernetes-sa}]`: An identifier for a Kubernetes service account (https://cloud.google.com/kubernetes-engine/docs/how-to/kubernetes-service-accounts). For example, `my-project.svc.id.goog[my-namespace/my-kubernetes-sa]`. \* `group:{emailid}`: An email address that represents a Google group. For example, `admins@example.com`. \* `domain:{domain}`: The G Suite domain (primary) that represents all the users of that domain. For example, `google.com` or `example.com`. \* `principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workforce identity pool. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/group/{group_id}`: All workforce identities in a group. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All workforce identities with a specific attribute value. \* `principalSet://iam.googleapis.com/locations/global/workforcePools/{pool_id}/*`: All identities in a workforce identity pool. \* `principal://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/subject/{subject_attribute_value}`: A single identity in a workload identity pool. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/group/{group_id}`: A workload identity pool group. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/attribute.{attribute_name}/{attribute_value}`: All identities in a workload identity pool with a certain attribute. \* `principalSet://iam.googleapis.com/projects/{project_number}/locations/global/workloadIdentityPools/{pool_id}/*`: All identities in a workload identity pool. \* `deleted:user:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a user that has been recently deleted. For example, `alice@example.com?uid=123456789012345678901`. If the user is recovered, this value reverts to `user:{emailid}` and the recovered user retains the role in the binding. \* `deleted:serviceAccount:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a service account that has been recently deleted. For example, `my-other-app@appspot.gserviceaccount.com?uid=123456789012345678901`. If the service account is undeleted, this value reverts to `serviceAccount:{emailid}` and the undeleted service account retains the role in the binding. \* `deleted:group:{emailid}?uid={uniqueid}`: An email address (plus unique identifier) representing a Google group that has been recently deleted. For example, `admins@example.com?uid=123456789012345678901`. If the group is recovered, this value reverts to `group:{emailid}` and the recovered group retains the role in the binding. \* `deleted:principal://iam.googleapis.com/locations/global/workforcePools/{pool_id}/subject/{subject_attribute_value}`: Deleted single identity in a workforce identity pool. For example, `deleted:principal://iam.googleapis.com/locations/global/workforcePools/my-pool-id/subject/my-subject-attribute-value`. |
| `role` | string | Role that is assigned to the list of `members`, or principals. For example, `roles/viewer`, `roles/editor`, or `roles/owner`. For an overview of the IAM roles and permissions, see the IAM documentation (https://cloud.google.com/iam/docs/roles-overview). For a list of the available pre-defined roles, see here (https://cloud.google.com/iam/docs/understanding-roles). |

### `GoogleIamV1Policy` fields

| Field | Type | Description |
|---|---|---|
| `auditConfigs` | `array<GoogleIamV1AuditConfig>` | Specifies cloud audit logging configuration for this policy. |
| `bindings` | `array<GoogleIamV1Binding>` | Associates a list of `members`, or principals, with a `role`. Optionally, may specify a `condition` that determines how and when the `bindings` are applied. Each of the `bindings` must contain at least one principal. The `bindings` in a `Policy` can refer to up to 1,500 principals; up to 250 of these principals can be Google groups. Each occurrence of a principal counts towards these limits. For example, if the `bindings` grant 50 different roles to `user:alice@example.com`, and not to any other principal, then you can add another 1,450 principals to the `bindings` in the `Policy`. |
| `etag` | string (byte) | `etag` is used for optimistic concurrency control as a way to help prevent simultaneous updates of a policy from overwriting each other. It is strongly suggested that systems make use of the `etag` in the read-modify-write cycle to perform policy updates in order to avoid race conditions: An `etag` is returned in the response to `getIamPolicy`, and systems are expected to put that etag in the request to `setIamPolicy` to ensure that their change will be applied to the same version of the policy. \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. |
| `version` | integer (int32) | Specifies the format of the policy. Valid values are `0`, `1`, and `3`. Requests that specify an invalid value are rejected. Any operation that affects conditional role bindings must specify version `3`. This requirement applies to the following operations: \* Getting a policy that includes a conditional role binding \* Adding a conditional role binding to a policy \* Changing a conditional role binding in a policy \* Removing any role binding, with or without a condition, from a policy that includes conditions \*\*Important:\*\* If you use IAM Conditions, you must include the `etag` field whenever you call `setIamPolicy`. If you omit this field, then IAM allows you to overwrite a version `3` policy with a version `1` policy, and all of the conditions in the version `3` policy are lost. If a policy does not include any conditions, operations on that policy may specify any valid version or leave the field unset. To learn which resources support conditions in their IAM policies, see the IAM documentation (https://cloud.google.com/iam/help/conditions/resource-policies). |

### `GoogleIamV1SetIamPolicyRequest` fields

| Field | Type | Description |
|---|---|---|
| `policy` | GoogleIamV1Policy | REQUIRED: The complete policy to be applied to the `resource`. The size of the policy is limited to a few 10s of KB. An empty policy is a valid policy but certain Google Cloud services (such as Projects) might reject them. |
| `updateMask` | string (google-fieldmask) | OPTIONAL: A FieldMask specifying which fields of the policy to modify. Only the fields in the mask will be modified. If no mask is provided, the following default mask is used: `paths: "bindings, etag"` |

### `GoogleIamV1TestIamPermissionsRequest` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | The set of permissions to check for the `resource`. Permissions with wildcards (such as `*` or `storage.*`) are not allowed. For more information see IAM Overview (https://cloud.google.com/iam/docs/overview#permissions). |

### `GoogleIamV1TestIamPermissionsResponse` fields

| Field | Type | Description |
|---|---|---|
| `permissions` | `array<string>` | A subset of `TestIamPermissionsRequest.permissions` that the caller is allowed (request type name corrected; see Notes). |

## Notes

- Generated from the Discovery document(s) v1, v1alpha of `beyondcorp` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/beyondcorp.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1.json, v1alpha (revision 20261014) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/beyondcorp.v1alpha.json); a type with the same fields in several versions shows the preferred version; a type whose fields differ between versions is listed once per version (the preferred version's heading has no suffix, the other versions' headings have the suffix `(version)`), and each type's `Version` line names the document it was taken from. A `$ref` resolves to the definition of the same version.
- Adapted from the Discovery document: the JSON and YAML examples of the `Policy` description grant `roles/resourcemanager.organizationAdmin` to `domain:google.com`, a real domain; this page writes that member as `domain:example.com`, a domain reserved for examples (RFC 2606). The examples show the policy format only: do not apply them as they are, and grant each principal only the narrowest role it needs on the target resource.
- Adapted from the Discovery document: the `AuditConfig` description embeds an "Example Policy with multiple AuditConfigs" in one line with the proto field names (`audit_configs`, `audit_log_configs`, `log_type`, `exempted_members`); this page shows it as a JSON block of a `Policy` with the REST JSON (camelCase) field names; the values are unchanged.
- Corrected from the Discovery document: the JSON example in the `Policy` description (the `google.iam.v1` text shared by the IAM methods) has a trailing comma after the `condition.expression` value (`"expression": "request.time < timestamp('2020-10-01T00:00:00.000Z')", } }`), which is not valid JSON; the same comma is in the proto comment. This page shows the example as a JSON block without that comma. The Discovery text of the YAML example has lost its line breaks and indentation, so the YAML block is taken from the proto comment (`google/iam/v1/policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- Corrected from the Discovery document: the `AuditLogConfig` description gives the example `{ "audit_log_configs": [ { "log_type": "DATA_READ", "exempted_members": [ "user:jose@example.com" ] }, { "log_type": "DATA_WRITE" } ] }`, which is the `auditLogConfigs` array of the parent `AuditConfig` written with proto field names, not an `AuditLogConfig` value; the `AuditLogConfig` example above shows the two array elements as `AuditLogConfig` values with the REST JSON (camelCase) field names `logType` and `exemptedMembers` (a whole `AuditConfig` with the same values in REST JSON: `{ "service": "allServices", "auditLogConfigs": [ { "logType": "DATA_READ", "exemptedMembers": [ "user:jose@example.com" ] }, { "logType": "DATA_WRITE" } ] }`).
- Corrected from the Discovery document: the `TestIamPermissionsResponse.permissions` description reads "A subset of `TestPermissionsRequest.permissions` that the caller is allowed."; the same text is in the `google.iam.v1` proto, where the request message of `TestIamPermissions` is `TestIamPermissionsRequest` (`google/iam/v1/iam_policy.proto`, https://github.com/googleapis/googleapis/blob/5ce024537af135bb2a0d3228072dd660047956aa/google/iam/v1/iam_policy.proto, commit `5ce0245`, retrieved 2026-11-21).
- A field marked `google.protobuf.Any` is `map<string, any>` in the Discovery document, whose definition says "Contains field @type with type URL". The protobuf JSON mapping (https://protobuf.dev/programming-guides/json/) writes it as an object with `@type` and the fields of the embedded message; a message with a special JSON form (such as `Duration`) goes in a `value` field next to `@type`.
- Google-internal links in the Discovery descriptions (short links `go/`, `b/`, `cs/`, `google3/` and `yaqs/`, their `http://` forms such as `http://go/...`, and links to Google-internal hosts such as `*.corp.google.com` and `*.googleplex.com`, with or without a scheme) are replaced with `(internal link)`; they are not reachable outside Google.
- A field typed `string (byte)` holds binary data as a base64-encoded string in REST JSON: encode the bytes before sending them, and decode a returned value. Source inconsistency on the alphabet: the Discovery format reference (https://developers.google.com/discovery/v1/type-format, retrieved 2026-11-24) says "A padded, base64-encoded string of bytes, encoded with a URL and filename safe alphabet", while the ProtoJSON format (https://protobuf.dev/programming-guides/json/, retrieved 2026-11-24) says "standard base64 encoding with paddings" and "Either standard or URL-safe base64 encoding with/without paddings are accepted". Neither page is specific to this API, so which alphabet it returns is not confirmed; a decoder should accept both.
- Source: https://beyondcorp.googleapis.com/$discovery/rest?version=v1, https://beyondcorp.googleapis.com/$discovery/rest?version=v1alpha (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
