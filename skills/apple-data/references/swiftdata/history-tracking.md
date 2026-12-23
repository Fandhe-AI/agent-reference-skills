# History tracking (HistoryDescriptor / HistoryToken / HistoryTransaction / HistoryChange / HistoryObserver)

Types for fetching and observing time-based changes to persisted model data, used to sync a local store with remote changes or replay recent edits.

## Signature / Usage

```swift
struct HistoryDescriptor<TransactionType> where TransactionType : HistoryTransaction {
    init(predicate: Predicate<TransactionType>?)
    init(predicate: Predicate<TransactionType>?, sortBy: [SortDescriptor<TransactionType>])

    var predicate: Predicate<TransactionType>?
    var sortBy: [SortDescriptor<TransactionType>]
    var fetchLimit: UInt64
}

protocol HistoryTransaction : Hashable, Identifiable, Sendable {
    associatedtype TokenType : Comparable, Hashable, Identifiable, Sendable
    associatedtype TransactionIdentifier : Comparable, Hashable, Sendable

    var author: String? { get }
    var changes: [HistoryChange] { get }
    var storeIdentifier: String { get }
    var timestamp: Date { get }
    var token: Self.TokenType { get }
    var transactionIdentifier: Self.TransactionIdentifier { get }
}

protocol HistoryToken : Comparable, Decodable, Encodable, Hashable, Identifiable, Sendable {
    associatedtype TokenType : Decodable, Encodable, Hashable, Sendable
    var tokenValue: Self.TokenType? { get }
}

enum HistoryChange {
    case insert(any HistoryInsert)
    case update(any HistoryUpdate)
    case delete(any HistoryDelete)

    var changedPersistentIdentifier: PersistentIdentifier { get }
}

final class HistoryObserver {
    convenience init(
        historyTokens: [String : any HistoryToken]? = nil,
        observedModels: [any PersistentModel.Type] = [],
        authors: Set<String> = [],
        modelContainer: ModelContainer,
        isolation: isolated (any Actor)? = #isolation
    ) throws

    var eventCounter: Int { get }
    let modelContainer: ModelContainer
    let observedModels: [any PersistentModel.Type]
    let authors: Set<String>
}
```

```swift
// Fetch history transactions since a saved token
let descriptor = HistoryDescriptor<DefaultHistoryTransaction>(
    predicate: #Predicate { $0.author == "sync-engine" }
)
let transactions = try context.fetchHistory(descriptor)

// Observe remote changes as they happen
let observer = try HistoryObserver(
    observedModels: [Trip.self],
    modelContainer: container
)
```

## Options / Props

| Member | Type | Description |
|--------|------|-------------|
| `HistoryDescriptor.predicate` | `Predicate<TransactionType>?` | Filters transactions when fetching history |
| `HistoryDescriptor.sortBy` | `[SortDescriptor<TransactionType>]` | Sort order applied to fetched history |
| `HistoryDescriptor.fetchLimit` | `UInt64` | Maximum number of transactions to retrieve |
| `HistoryTransaction.changes` | `[HistoryChange]` | Individual inserts/updates/deletes in the transaction |
| `HistoryTransaction.token` | `Self.TokenType` | Position marker for incremental history fetching |
| `HistoryToken.tokenValue` | `Self.TokenType?` | Underlying token value used to resume from a point in history |
| `HistoryObserver` `historyTokens` | `[String : any HistoryToken]?` | Per-store tokens marking the last processed position |
| `HistoryObserver` `observedModels` | `[any PersistentModel.Type]` | Model types to filter transactions for; empty observes all |
| `HistoryObserver` `authors` | `Set<String>` | Transaction authors to filter for |
| `HistoryObserver.eventCounter` | `Int` | Increments each time a relevant change is detected |

## Notes

- `HistoryDescriptor`, `HistoryTransaction`, `HistoryToken`, `HistoryChange` (plus `HistoryInsert`/`HistoryUpdate`/`HistoryDelete`/`HistoryTombstone` and their `Default*` implementations): iOS 18.0+, iPadOS 18.0+, Mac Catalyst 18.0+, macOS 15.0+, tvOS 18.0+, visionOS 2.0+, watchOS 11.0+
- `HistoryDescriptor.sortBy` is new in June 2025 (SwiftData updates: "added flexibility in accessing and sorting transaction history")
- `HistoryObserver`: iOS 27.0+, iPadOS 27.0+, Mac Catalyst 27.0+, macOS 27.0+, tvOS 27.0+, visionOS 27.0+, watchOS 27.0+
- `HistoryObserver` listens for `ModelContainer.remoteChange` notifications and is `@Observable`, so SwiftUI views can react to `eventCounter` changes directly
- A custom `DataStore` must additionally conform to `HistoryProviding` to expose transaction history for these types
- Source: https://developer.apple.com/documentation/swiftdata/historyobserver , https://developer.apple.com/documentation/swiftdata/historyproviding , https://developer.apple.com/documentation/updates/swiftdata (fetched 2026-10-16, iOS 27 SDK docs)
- Source: https://developer.apple.com/documentation/swiftdata/historyobserver/init(historytokens:observedmodels:authors:modelcontainer:isolation:) (fetched 2026-12-23, DocC JSON, iOS 27.3 SDK)

### iOS 27.0 additions: store identifiers and save notifications

Declarations as given on the official pages (all iOS 27.0+ and the other OSes at 27.0+):

```swift
// HistoryToken / DefaultHistoryToken
var storeIdentifier: String { get }

// ModelContext.NotificationKey
case historyTokens

// DataStoreSaveChangesResult
final let historyToken: (any HistoryToken)?
init(for storeIdentifier: String, remappedIdentifiers: [PersistentIdentifier : PersistentIdentifier] = [:], snapshotsToReregister: [PersistentIdentifier : T] = [:], historyToken: (any HistoryToken)?)
```

Official example for `ModelContext.NotificationKey.historyTokens` (verbatim):

```swift
NotificationCenter.default.addObserver(
    forName: ModelContext.didSave,
    object: nil,
    queue: nil
) { notification in
    guard let token = notification.userInfo?[ModelContext.NotificationKey.historyToken] as? DefaultHistoryToken else {
        return
    }

    // Use token to fetch changes since this save
    let descriptor = HistoryDescriptor<DefaultHistoryTransaction>(
        predicate: #Predicate { $0.token > token }
    )
}
```

- `HistoryToken.storeIdentifier` is the on-disk identifier of the data store the token covers; map it back to the `ModelConfiguration` name with `ModelContainer.configurationName(forStoreIdentifier:)`
- The key is available in `ModelContext.didSave` notifications only (not `willSave`); the official page says the value conforms to `HistoryToken`, but the value observed at runtime is a dictionary of tokens (next note)
- The official example subscripts `ModelContext.NotificationKey.historyToken` (singular) and is kept verbatim, but it does not compile against the 27.3 SDK (`type 'ModelContext.NotificationKey' has no member 'historyToken'`). The declared case is `historyTokens` (plural), but swapping only the name is not enough: the code then compiles, yet the `guard` always returns early. `userInfo` must be subscripted with the raw value (`notification.userInfo?[ModelContext.NotificationKey.historyTokens.rawValue]`; subscripting with the enum case gives `nil`), and the value is a `[String: any HistoryToken]` dictionary, so `as? DefaultHistoryToken` on it fails. Cast it to `[String: any HistoryToken]`, then cast each element to `DefaultHistoryToken` (observed with a 27.3 SDK build and an on-disk store on macOS 27.2.1; not verified on iOS or a 27.3 runtime)
- `DataStoreSaveChangesResult.historyToken` lets a custom `DataStore` return the history token produced by a save
- Source: https://developer.apple.com/documentation/swiftdata/historytoken/storeidentifier , https://developer.apple.com/documentation/swiftdata/defaulthistorytoken/storeidentifier , https://developer.apple.com/documentation/swiftdata/modelcontext/notificationkey/historytokens , https://developer.apple.com/documentation/swiftdata/datastoresavechangesresult/historytoken (fetched 2026-12-23, DocC JSON, iOS 27.3 SDK)

## Related

- [ModelContainer](./model-container.md)
- [ModelContext](./model-context.md)
- [DataStore / DataStoreBatching](./data-store-protocol.md)
- [ResultsObserver](./results-observer.md)
