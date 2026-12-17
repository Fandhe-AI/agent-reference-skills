# AWS CodeStar connections API (codestar-connections)

| Name | Description | Path |
|---|---|---|
| `CreateConnection` | Creates a connection that can then be given to other Amazon Web Services services like CodePipeline so that it can ... | [operations-1.md](operations-1.md#createconnection) |
| `CreateHost` | Creates a resource that represents the infrastructure where a third-party provider is installed. | [operations-1.md](operations-1.md#createhost) |
| `CreateRepositoryLink` | Creates a link to a specified external Git repository. | [operations-1.md](operations-1.md#createrepositorylink) |
| `CreateSyncConfiguration` | Creates a sync configuration which allows Amazon Web Services to sync content from a Git repository to update a ... | [operations-1.md](operations-1.md#createsyncconfiguration) |
| `DeleteConnection` | The connection to be deleted. | [operations-1.md](operations-1.md#deleteconnection) |
| `DeleteHost` | The host to be deleted. | [operations-1.md](operations-1.md#deletehost) |
| `DeleteRepositoryLink` | Deletes the association between your connection and a specified external Git repository. | [operations-1.md](operations-1.md#deleterepositorylink) |
| `DeleteSyncConfiguration` | Deletes the sync configuration for a specified repository and connection. | [operations-1.md](operations-1.md#deletesyncconfiguration) |
| `GetConnection` | Returns the connection ARN and details such as status, owner, and provider type. | [operations-1.md](operations-1.md#getconnection) |
| `GetHost` | Returns the host ARN and details such as status, provider type, endpoint, and, if applicable, the VPC configuration. | [operations-1.md](operations-1.md#gethost) |
| `GetRepositoryLink` | Returns details about a repository link. | [operations-1.md](operations-1.md#getrepositorylink) |
| `GetRepositorySyncStatus` | Returns details about the sync status for a repository. | [operations-1.md](operations-1.md#getrepositorysyncstatus) |
| `GetResourceSyncStatus` | Returns the status of the sync with the Git repository for a specific Amazon Web Services resource. | [operations-1.md](operations-1.md#getresourcesyncstatus) |
| `GetSyncBlockerSummary` | Returns a list of the most recent sync blockers. | [operations-1.md](operations-1.md#getsyncblockersummary) |
| `GetSyncConfiguration` | Returns details about a sync configuration, including the sync type and resource name. | [operations-1.md](operations-1.md#getsyncconfiguration) |
| `ListConnections` | Lists the connections associated with your account. | [operations-1.md](operations-1.md#listconnections) |
| `ListHosts` | Lists the hosts associated with your account. | [operations-1.md](operations-1.md#listhosts) |
| `ListRepositoryLinks` | Lists the repository links created for connections in your account. | [operations-1.md](operations-1.md#listrepositorylinks) |
| `ListRepositorySyncDefinitions` | Lists the repository sync definitions for repository links in your account. | [operations-1.md](operations-1.md#listrepositorysyncdefinitions) |
| `ListSyncConfigurations` | Returns a list of sync configurations for a specified repository. | [operations-1.md](operations-1.md#listsyncconfigurations) |
| `ListTagsForResource` | Gets the set of key-value pairs (metadata) that are used to manage the resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `TagResource` | Adds to or modifies the tags of the given resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes tags from an Amazon Web Services resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateHost` | Updates a specified host with the provided configurations. | [operations-1.md](operations-1.md#updatehost) |
| `UpdateRepositoryLink` | Updates the association between your connection and a specified external Git repository. | [operations-1.md](operations-1.md#updaterepositorylink) |
| `UpdateSyncBlocker` | Allows you to update the status of a sync blocker, resolving the blocker and allowing syncing to continue. | [operations-1.md](operations-1.md#updatesyncblocker) |
| `UpdateSyncConfiguration` | Updates the sync configuration for your connection and a specified external Git repository. | [operations-1.md](operations-1.md#updatesyncconfiguration) |
| Data types | Structures, unions, enums and errors referenced by the operations of `codestar-connections`. | [shapes-1.md](shapes-1.md) |
