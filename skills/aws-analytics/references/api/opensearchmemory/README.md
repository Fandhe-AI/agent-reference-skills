# Amazon OpenSearch Memory API (opensearchmemory)

| Name | Description | Path |
|---|---|---|
| `BatchGetEvent` | Gets up to 10 events by ID, each as `GetEvent` returns it, including its payload. | [operations-1.md](operations-1.md#batchgetevent) |
| `CreateEvent` | Submits an event (conversation turns, structured data, or a PDF document stored in Amazon S3) to a session in a space. | [operations-1.md](operations-1.md#createevent) |
| `CreateMemory` | Writes a memory that you have already formed, without extracting it from events. | [operations-1.md](operations-1.md#creatememory) |
| `CreateSpace` | Creates a space. | [operations-1.md](operations-1.md#createspace) |
| `DeleteEvent` | Deletes an event. | [operations-1.md](operations-1.md#deleteevent) |
| `DeleteMemory` | Deletes a memory, including its content and embedding. | [operations-1.md](operations-1.md#deletememory) |
| `DeleteSpace` | Deletes a space and its memories. | [operations-1.md](operations-1.md#deletespace) |
| `GetEvent` | Gets an event by ID, including its payload. | [operations-1.md](operations-1.md#getevent) |
| `GetMemory` | Gets a memory by ID, as returned by `SearchMemories` or `ListMemories`. | [operations-1.md](operations-1.md#getmemory) |
| `GetSpace` | Returns a space's configuration and status. | [operations-1.md](operations-1.md#getspace) |
| `ListEvents` | Lists the events in a session, sorted by time. | [operations-1.md](operations-1.md#listevents) |
| `ListMemories` | Lists a space's memories without a query, for example the most recent memories or the memories of one strategy. | [operations-1.md](operations-1.md#listmemories) |
| `ListSpaces` | Lists the spaces in your account in the current Region. | [operations-1.md](operations-1.md#listspaces) |
| `ListTagsForResource` | Lists the tags for the specified space. | [operations-1.md](operations-1.md#listtagsforresource) |
| `SearchEvents` | Searches a space's events by relevance. | [operations-1.md](operations-1.md#searchevents) |
| `SearchMemories` | Searches a space's memories by relevance. | [operations-1.md](operations-1.md#searchmemories) |
| `TagResource` | Adds the specified tags to the specified space. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Removes the specified tags from the specified space. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateMemory` | Updates a memory in place. | [operations-1.md](operations-1.md#updatememory) |
| `UpdateSpace` | Updates a space's memory strategies, retention settings, or extraction model. | [operations-1.md](operations-1.md#updatespace) |
| Data types | Structures, unions, enums and errors referenced by the operations of `opensearchmemory`. | [shapes-1.md](shapes-1.md) |
