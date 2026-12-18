# AWS Transfer Family API (transfer)

| Name | Description | Path |
|---|---|---|
| `CreateAccess` | Used by administrators to choose which groups in the directory should have access to upload and download files over the ... | [operations-1.md](operations-1.md#createaccess) |
| `CreateAgreement` | Creates an agreement. | [operations-1.md](operations-1.md#createagreement) |
| `CreateConnector` | Creates the connector, which captures the parameters for a connection for the AS2 or SFTP protocol. | [operations-1.md](operations-1.md#createconnector) |
| `CreateProfile` | Creates the local or partner profile to use for AS2 transfers. | [operations-1.md](operations-1.md#createprofile) |
| `CreateServer` | Instantiates an auto-scaling virtual server based on the selected file transfer protocol in Amazon Web Services. | [operations-1.md](operations-1.md#createserver) |
| `CreateUser` | Creates a user and associates them with an existing file transfer protocol-enabled server. | [operations-1.md](operations-1.md#createuser) |
| `CreateWebApp` | Creates a web app based on specified parameters, and returns the ID for the new web app. | [operations-1.md](operations-1.md#createwebapp) |
| `CreateWorkflow` | Allows you to create a workflow with specified steps and step details the workflow invokes after file transfer ... | [operations-1.md](operations-1.md#createworkflow) |
| `DeleteAccess` | Allows you to delete the access specified in the `ServerID` and `ExternalID` parameters. | [operations-1.md](operations-1.md#deleteaccess) |
| `DeleteAgreement` | Delete the agreement that's specified in the provided `AgreementId`. | [operations-1.md](operations-1.md#deleteagreement) |
| `DeleteCertificate` | Deletes the certificate that's specified in the `CertificateId` parameter. | [operations-1.md](operations-1.md#deletecertificate) |
| `DeleteConnector` | Deletes the connector that's specified in the provided `ConnectorId`. | [operations-1.md](operations-1.md#deleteconnector) |
| `DeleteHostKey` | Deletes the host key that's specified in the `HostKeyId` parameter. | [operations-1.md](operations-1.md#deletehostkey) |
| `DeleteProfile` | Deletes the profile that's specified in the `ProfileId` parameter. | [operations-1.md](operations-1.md#deleteprofile) |
| `DeleteServer` | Deletes the file transfer protocol-enabled server that you specify. | [operations-1.md](operations-1.md#deleteserver) |
| `DeleteSshPublicKey` | Deletes a user's Secure Shell (SSH) public key. | [operations-1.md](operations-1.md#deletesshpublickey) |
| `DeleteUser` | Deletes the user belonging to a file transfer protocol-enabled server you specify. | [operations-1.md](operations-1.md#deleteuser) |
| `DeleteWebApp` | Deletes the specified web app. | [operations-1.md](operations-1.md#deletewebapp) |
| `DeleteWebAppCustomization` | Deletes the `WebAppCustomization` object that corresponds to the web app ID specified. | [operations-1.md](operations-1.md#deletewebappcustomization) |
| `DeleteWorkflow` | Deletes the specified workflow. | [operations-1.md](operations-1.md#deleteworkflow) |
| `DescribeAccess` | Describes the access that is assigned to the specific file transfer protocol-enabled server, as identified by its ... | [operations-1.md](operations-1.md#describeaccess) |
| `DescribeAgreement` | Describes the agreement that's identified by the `AgreementId`. | [operations-1.md](operations-1.md#describeagreement) |
| `DescribeCertificate` | Describes the certificate that's identified by the `CertificateId`. | [operations-1.md](operations-1.md#describecertificate) |
| `DescribeConnector` | Describes the connector that's identified by the `ConnectorId.` | [operations-1.md](operations-1.md#describeconnector) |
| `DescribeExecution` | You can use `DescribeExecution` to check the details of the execution of the specified workflow. | [operations-1.md](operations-1.md#describeexecution) |
| `DescribeHostKey` | Returns the details of the host key that's specified by the `HostKeyId` and `ServerId`. | [operations-1.md](operations-1.md#describehostkey) |
| `DescribeProfile` | Returns the details of the profile that's specified by the `ProfileId`. | [operations-1.md](operations-1.md#describeprofile) |
| `DescribeSecurityPolicy` | Describes the security policy that is attached to your server or SFTP connector. | [operations-1.md](operations-1.md#describesecuritypolicy) |
| `DescribeServer` | Describes a file transfer protocol-enabled server that you specify by passing the `ServerId` parameter. | [operations-1.md](operations-1.md#describeserver) |
| `DescribeUser` | Describes the user assigned to the specific file transfer protocol-enabled server, as identified by its `ServerId` ... | [operations-1.md](operations-1.md#describeuser) |
| `DescribeWebApp` | Describes the web app that's identified by `WebAppId`. | [operations-1.md](operations-1.md#describewebapp) |
| `DescribeWebAppCustomization` | Describes the web app customization object that's identified by `WebAppId`. | [operations-1.md](operations-1.md#describewebappcustomization) |
| `DescribeWorkflow` | Describes the specified workflow. | [operations-1.md](operations-1.md#describeworkflow) |
| `ImportCertificate` | Imports the signing and encryption certificates that you need to create local (AS2) profiles and partner profiles. | [operations-1.md](operations-1.md#importcertificate) |
| `ImportHostKey` | Adds a host key to the server that's specified by the `ServerId` parameter. | [operations-1.md](operations-1.md#importhostkey) |
| `ImportSshPublicKey` | Adds a Secure Shell (SSH) public key to a Transfer Family user identified by a `UserName` value assigned to the ... | [operations-1.md](operations-1.md#importsshpublickey) |
| `ListAccesses` | Lists the details for all the accesses you have on your server. | [operations-1.md](operations-1.md#listaccesses) |
| `ListAgreements` | Returns a list of the agreements for the server that's identified by the `ServerId` that you supply. | [operations-1.md](operations-1.md#listagreements) |
| `ListCertificates` | Returns a list of the current certificates that have been imported into Transfer Family. | [operations-1.md](operations-1.md#listcertificates) |
| `ListConnectors` | Lists the connectors for the specified Region. | [operations-1.md](operations-1.md#listconnectors) |
| `ListExecutions` | Lists all in-progress executions for the specified workflow. | [operations-1.md](operations-1.md#listexecutions) |
| `ListFileTransferResults` | Returns real-time updates and detailed information on the status of each individual file being transferred in a ... | [operations-1.md](operations-1.md#listfiletransferresults) |
| `ListHostKeys` | Returns a list of host keys for the server that's specified by the `ServerId` parameter. | [operations-1.md](operations-1.md#listhostkeys) |
| `ListProfiles` | Returns a list of the profiles for your system. | [operations-1.md](operations-1.md#listprofiles) |
| `ListSecurityPolicies` | Lists the security policies that are attached to your servers and SFTP connectors. | [operations-1.md](operations-1.md#listsecuritypolicies) |
| `ListServers` | Lists the file transfer protocol-enabled servers that are associated with your Amazon Web Services account. | [operations-1.md](operations-1.md#listservers) |
| `ListTagsForResource` | Lists all of the tags associated with the Amazon Resource Name (ARN) that you specify. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListUsers` | Lists the users for a file transfer protocol-enabled server that you specify by passing the `ServerId` parameter. | [operations-1.md](operations-1.md#listusers) |
| `ListWebApps` | Lists all web apps associated with your Amazon Web Services account for your current region. | [operations-1.md](operations-1.md#listwebapps) |
| `ListWorkflows` | Lists all workflows associated with your Amazon Web Services account for your current region. | [operations-1.md](operations-1.md#listworkflows) |
| `SendWorkflowStepState` | Sends a callback for asynchronous custom steps. | [operations-1.md](operations-1.md#sendworkflowstepstate) |
| `StartDirectoryListing` | Retrieves a list of the contents of a directory from a remote SFTP server. | [operations-1.md](operations-1.md#startdirectorylisting) |
| `StartFileTransfer` | Begins a file transfer between local Amazon Web Services storage and a remote AS2 or SFTP server. | [operations-1.md](operations-1.md#startfiletransfer) |
| `StartRemoteDelete` | Deletes a file or directory on the remote SFTP server. | [operations-1.md](operations-1.md#startremotedelete) |
| `StartRemoteMove` | Moves or renames a file or directory on the remote SFTP server. | [operations-1.md](operations-1.md#startremotemove) |
| `StartServer` | Changes the state of a file transfer protocol-enabled server from `OFFLINE` to `ONLINE`. | [operations-1.md](operations-1.md#startserver) |
| `StopServer` | Changes the state of a file transfer protocol-enabled server from `ONLINE` to `OFFLINE`. | [operations-1.md](operations-1.md#stopserver) |
| `TagResource` | Attaches a key-value pair to a resource, as identified by its Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#tagresource) |
| `TestConnection` | Tests whether your SFTP connector is set up successfully. | [operations-1.md](operations-1.md#testconnection) |
| `TestIdentityProvider` | If the `IdentityProviderType` of a file transfer protocol-enabled server is `AWS_DIRECTORY_SERVICE` or `API_Gateway`, ... | [operations-2.md](operations-2.md#testidentityprovider) |
| `UntagResource` | Detaches a key-value pair from a resource, as identified by its Amazon Resource Name (ARN). | [operations-2.md](operations-2.md#untagresource) |
| `UpdateAccess` | Allows you to update parameters for the access specified in the `ServerID` and `ExternalID` parameters. | [operations-2.md](operations-2.md#updateaccess) |
| `UpdateAgreement` | Updates some of the parameters for an existing agreement. | [operations-2.md](operations-2.md#updateagreement) |
| `UpdateCertificate` | Updates the active and inactive dates for a certificate. | [operations-2.md](operations-2.md#updatecertificate) |
| `UpdateConnector` | Updates some of the parameters for an existing connector. | [operations-2.md](operations-2.md#updateconnector) |
| `UpdateHostKey` | Updates the host key that's specified by the `ServerId` and `HostKeyId` parameters. | [operations-2.md](operations-2.md#updatehostkey) |
| `UpdateProfile` | Updates some of the parameters for an existing profile. | [operations-2.md](operations-2.md#updateprofile) |
| `UpdateServer` | Updates the file transfer protocol-enabled server's properties after that server has been created. | [operations-2.md](operations-2.md#updateserver) |
| `UpdateUser` | Assigns new properties to a user. | [operations-2.md](operations-2.md#updateuser) |
| `UpdateWebApp` | Assigns new properties to a web app. | [operations-2.md](operations-2.md#updatewebapp) |
| `UpdateWebAppCustomization` | Assigns new customization properties to a web app. | [operations-2.md](operations-2.md#updatewebappcustomization) |
| Data types (shapes-1) | Structures, unions, enums and errors referenced by the operations of `transfer`. | [shapes-1.md](shapes-1.md) |
| Data types (shapes-2) | Structures, unions, enums and errors referenced by the operations of `transfer`. | [shapes-2.md](shapes-2.md) |
