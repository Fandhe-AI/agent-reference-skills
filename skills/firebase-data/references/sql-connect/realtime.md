---
source: https://firebase.google.com/docs/sql-connect/realtime
---

# Real-time updates

`subscribe` delivers a new result when a query is refreshed by a mutation or by a timer.

## Signature / Usage

```graphql
# dataconnect/connector/operations.gql

query GetMovieById($id: UUID!) @auth(level: PUBLIC) {
  movie(id: $id) {
    id
    title
    releaseYear
    genre
    description
  }
}

mutation UpdateMovie(
  $id: UUID!,
  $genre: String!,
  $description: String!
) {
  movie_update(id: $id,
    data: {
      genre: $genre
      description: $description
    })
}
```

### Subscribe

```ts
import { subscribe, DataConnectError, QueryResult } from 'firebase/data-connect';
import { getMovieByIdRef, GetMovieByIdData, GetMovieByIdVariables } from '@dataconnect/generated';

const queryRef = getMovieByIdRef({ id: "<MOVIE_ID>" });

// Called when receiving an update.
const onNext = (result: QueryResult<GetMovieByIdData, GetMovieByIdVariables>) => {
  console.log("Movie <MOVIE_ID> updated", result);
}

const onError = (err?: DataConnectError) => {
  console.error("received error", err);
}

// Called when unsubscribing or when the subscription is automatically released.
const onComplete = () => {
  console.log("subscription complete!");
}

const unsubscribe = subscribe(queryRef, onNext, onError, onComplete);
```

In React:

Adapted (not in the official docs): only the effect is shown.

```tsx
  useEffect(() => {
    const queryRef = getMovieByIdRef({ id: movieId });

    function updateUi(result: QueryResult<GetMovieByIdData, GetMovieByIdVariables>): void {
      setMovieInfo(result.data);
      setLoading(false);
    }

    const unsubscribe = subscribe(
      queryRef,
      updateUi,
      (err) => {
        setError(err ?? new Error("Unknown error occurred"));
        setLoading(false);
      }
    );

    return () => unsubscribe();
  }, [movieId]);
```

### Refresh on a timer

```graphql
# dataconnect/connector/operations.gql

query GetMovieRating($id: UUID!) @auth(level: PUBLIC) @refresh(every: {seconds: 30}) {
  movie(id: $id) {
    id
    averageRating
  }
}
```

### Refresh on a mutation

```graphql
query ListMoviesByGenre($genre: String, $offset: Int)
    @auth(level: PUBLIC, insecureReason: "Anyone can list movies.")
    @refresh(onMutationExecuted: {
      operation: "UpdateMovie",
      condition: "request.variables.genre == mutation.variables.genre"
    }) {
  movies(
      where: { genre: { eq: $genre } },
      limit: 10,
      offset: $offset) {
    id
    title
    releaseYear
    genre
    description
  }
}
```

A user's own record:

```graphql
query GetExtendedProfileByUser @auth(level: USER) {
  profile(key: { id_expr: "auth.uid" }) {
    id
    status
    photoUrl
    socialLink
  }
}
```

Adapted (not in the official docs): the selection after `profile_upsert(...)` is removed, because the field returns a key.

```graphql
mutation UpsertExtendedProfile($status: String, $photoUrl: String, $socialLink: String) @auth(level: USER) {
  profile_upsert(
    data: {
      id_expr: "auth.uid"
      status: $status
      photoUrl: $photoUrl
      socialLink: $socialLink
    }
  )
}
```

## Options / Props

| Signal | When |
| --- | --- |
| Implicit | The query looks up one row by primary key, and an insert, upsert, update or delete writes the same row by primary key |
| `@refresh(every: {seconds: 30})` | Time interval |
| `@refresh(onMutationExecuted: {operation, condition})` | A named mutation runs and the condition is true |

| Binding in `condition` | Meaning |
| --- | --- |
| `request.variables`, `request.auth.uid`, `request.auth.token` | The subscribed query and its user |
| `mutation.variables`, `mutation.auth.uid`, `mutation.auth.token` | The mutation and its user |

| Requirement | Version |
| --- | --- |
| Firebase JS SDK | 12.12.0 or later |
| Firebase CLI for the generated SDK | 15.14.0 or later |
| `clientCache` in `connector.yaml` | In every generated SDK |

## Notes

- Lists, joins, aggregates, native SQL and custom resolvers need an explicit `@refresh`.
- `_updateMany` and `_deleteMany` never send an implicit signal.
- `@refresh` can be repeated; any of them triggers.
- Give `onMutationExecuted` a condition. Without one, every run refreshes all subscribers.
- `ListMoviesByGenre` compares only the new genre. When a movie moves to another genre, lists of the old genre are not refreshed. Add a timer if that matters.
- `UpdateMovie` has no `@auth`, so only the Admin SDK can run it. Do not open it to all users; every user could then change every movie.
- Call `unsubscribe` when the view goes away.
- The examples assume a `Movie` table with a stored `averageRating` field, and a `Profile` table whose key is the user ID.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/mutation (return type of `_upsert`, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (type definitions, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/realtime (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Web SDK](./web-sdk.md)
- [Expressions (CEL)](./cel-reference.md)
- [Queries](./queries-guide-1.md)
