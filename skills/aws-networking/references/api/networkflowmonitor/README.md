# Network Flow Monitor API (networkflowmonitor)

| Name | Description | Path |
|---|---|---|
| `CreateMonitor` | Create a monitor for specific network flows between local and remote resources, so that you can monitor network ... | [operations-1.md](operations-1.md#createmonitor) |
| `CreatePerformanceMonitor` | Create a performance monitor to monitor the traffic of the Amazon Virtual Private Clouds (VPCs) that you specify as ... | [operations-1.md](operations-1.md#createperformancemonitor) |
| `CreateScope` | In Network Flow Monitor, you specify a scope for the service to generate metrics for. | [operations-1.md](operations-1.md#createscope) |
| `DeleteMonitor` | Deletes a monitor in Network Flow Monitor. | [operations-1.md](operations-1.md#deletemonitor) |
| `DeletePerformanceMonitor` | Delete a performance monitor. | [operations-1.md](operations-1.md#deleteperformancemonitor) |
| `DeleteScope` | Deletes a scope that has been defined. | [operations-1.md](operations-1.md#deletescope) |
| `GetMonitor` | Gets information about a monitor in Network Flow Monitor based on a monitor name. | [operations-1.md](operations-1.md#getmonitor) |
| `GetMonitorScopeSuggestions` | Returns the accounts that are sending traffic to, or receiving traffic from, resources in a monitor, but that aren't ... | [operations-1.md](operations-1.md#getmonitorscopesuggestions) |
| `GetPerformanceMonitor` | Returns information about a performance monitor, including the resources that it monitors, its status, and the tags for ... | [operations-1.md](operations-1.md#getperformancemonitor) |
| `GetQueryResultsMonitorTopContributors` | Return the data for a query with the Network Flow Monitor query interface. | [operations-1.md](operations-1.md#getqueryresultsmonitortopcontributors) |
| `GetQueryResultsPerformanceMonitor` | Returns the results of a query for the Network Flow Monitor query interface, for a specified query ID and performance ... | [operations-1.md](operations-1.md#getqueryresultsperformancemonitor) |
| `GetQueryResultsWorkloadInsightsTopContributors` | Return the data for a query with the Network Flow Monitor query interface. | [operations-1.md](operations-1.md#getqueryresultsworkloadinsightstopcontributors) |
| `GetQueryResultsWorkloadInsightsTopContributorsData` | Return the data for a query with the Network Flow Monitor query interface. | [operations-1.md](operations-1.md#getqueryresultsworkloadinsightstopcontributorsdata) |
| `GetQueryStatusMonitorTopContributors` | Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and ... | [operations-1.md](operations-1.md#getquerystatusmonitortopcontributors) |
| `GetQueryStatusPerformanceMonitor` | Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and ... | [operations-1.md](operations-1.md#getquerystatusperformancemonitor) |
| `GetQueryStatusWorkloadInsightsTopContributors` | Return the data for a query with the Network Flow Monitor query interface. | [operations-1.md](operations-1.md#getquerystatusworkloadinsightstopcontributors) |
| `GetQueryStatusWorkloadInsightsTopContributorsData` | Returns the current status of a query for the Network Flow Monitor query interface, for a specified query ID and ... | [operations-1.md](operations-1.md#getquerystatusworkloadinsightstopcontributorsdata) |
| `GetScope` | Gets information about a scope, including the name, status, tags, and target details. | [operations-1.md](operations-1.md#getscope) |
| `ListMonitors` | List all monitors in an account. | [operations-1.md](operations-1.md#listmonitors) |
| `ListPerformanceMonitors` | Returns a list of the performance monitors in an account. | [operations-1.md](operations-1.md#listperformancemonitors) |
| `ListScopes` | List all the scopes for an account. | [operations-1.md](operations-1.md#listscopes) |
| `ListTagsForResource` | Returns all the tags for a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `StartQueryMonitorTopContributors` | Create a query that you can use with the Network Flow Monitor query interface to return the top contributors for a ... | [operations-1.md](operations-1.md#startquerymonitortopcontributors) |
| `StartQueryPerformanceMonitor` | Create a query that you can use with the Network Flow Monitor query interface to return the top paths for a performance ... | [operations-1.md](operations-1.md#startqueryperformancemonitor) |
| `StartQueryWorkloadInsightsTopContributors` | Create a query with the Network Flow Monitor query interface that you can run to return workload insights top ... | [operations-1.md](operations-1.md#startqueryworkloadinsightstopcontributors) |
| `StartQueryWorkloadInsightsTopContributorsData` | Create a query with the Network Flow Monitor query interface that you can run to return data for workload insights top ... | [operations-1.md](operations-1.md#startqueryworkloadinsightstopcontributorsdata) |
| `StopQueryMonitorTopContributors` | Stop a top contributors query for a monitor. | [operations-1.md](operations-1.md#stopquerymonitortopcontributors) |
| `StopQueryPerformanceMonitor` | Stop a query for the Network Flow Monitor query interface, for a specified query ID and performance monitor. | [operations-1.md](operations-1.md#stopqueryperformancemonitor) |
| `StopQueryWorkloadInsightsTopContributors` | Stop a top contributors query for workload insights. | [operations-1.md](operations-1.md#stopqueryworkloadinsightstopcontributors) |
| `StopQueryWorkloadInsightsTopContributorsData` | Stop a top contributors data query for workload insights. | [operations-1.md](operations-1.md#stopqueryworkloadinsightstopcontributorsdata) |
| `TagResource` | Adds a tag to a resource. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes a tag from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateMonitor` | Update a monitor to add or remove local or remote resources. | [operations-1.md](operations-1.md#updatemonitor) |
| `UpdatePerformanceMonitor` | Update a performance monitor, to add or remove the resources that the monitor tracks network performance for. | [operations-1.md](operations-1.md#updateperformancemonitor) |
| `UpdateScope` | Update a scope to add or remove resources that you want to be available for Network Flow Monitor to generate metrics ... | [operations-1.md](operations-1.md#updatescope) |
| Data types | Structures, unions, enums and errors referenced by the operations of `networkflowmonitor`. | [shapes-1.md](shapes-1.md) |
