---
source: https://firebase.google.com/docs/sql-connect/web-sdk
---

# Web SDK

The CLI generates typed functions for your queries and mutations. React and Angular bindings are optional.

## Signature / Usage

### Generate

```bash
firebase init dataconnect:sdk
```

```bash
firebase dataconnect:sdk:generate --watch
```

Leave out `--watch` in a build pipeline.

### Call a query

```js
import { executeQuery } from 'firebase/data-connect';
import { listMoviesRef } from '@dataconnect/generated';

const ref = listMoviesRef();
const { data } = await executeQuery(ref);
console.log(data.movies);
```

The shortcut function does the same:

Adapted (not in the official docs): reads the movies from the `data` field of the result and handles errors.

```js
import { listMovies } from '@dataconnect/generated';
function onBtnClick() {
// This will call the generated JS from the CLI and then make an HTTP request out
// to the server.
  listMovies()
    .then(({ data }) => showInUI(data.movies)) // == executeQuery(listMoviesRef());
    .catch((error) => console.error(error));
}
```

### Call a mutation

Adapted (not in the official docs): the variables match the `CreateMovie` example of the mutation guide.

```js
import { executeMutation } from 'firebase/data-connect';
import { createMovieRef } from '@dataconnect/generated';

const { data } = await executeMutation(createMovieRef({
  title: 'Empire Strikes Back', releaseYear: 1980, genre: 'sci-fi', rating: 5
}));
```

### Emulator

Adapted (not in the official docs): `getDataConnect` is imported, and the app is initialized and passed to it.

```js
import { initializeApp } from 'firebase/app';
import { connectDataConnectEmulator, getDataConnect } from 'firebase/data-connect';
import { connectorConfig } from '@dataconnect/generated';

// TODO: Replace the following with your app's Firebase project configuration
const firebaseConfig = {
  //...
};

const app = initializeApp(firebaseConfig);

const dataConnect = getDataConnect(app, connectorConfig);
connectDataConnectEmulator(dataConnect, 'localhost', 9399);

// Make calls from your app
```

### Client cache

Adapted (not in the official docs): the two settings are indented below `clientCache`.

```yaml
generate:
  javascriptSdk:
    outputDir: ../web/
    package: "@dataconnect/generated"
    clientCache:
      maxAge: 5s
      storage: memory
```

```ts
await executeQuery(queryRef, { fetchPolicy: QueryFetchPolicy.SERVER_ONLY });
```

### Enums that may grow

Adapted (not in the official docs): the query result is read from its `movies` field, the default branch prints the value, and the second check with `Object.values(AspectRatio)`, whose message uses an undefined variable, is left out.

```js
const { data } = await getOldestMovie();
const oldestMovie = data.movies[0];

if (oldestMovie) {
  // we can use a switch statement's "default" case to check for unexpected values
  switch (oldestMovie.originalAspectRatio) {
      case AspectRatio.ACADEMY:
      case AspectRatio.WIDESCREEN:
      case AspectRatio.ANAMORPHIC:
        console.log('This movie was filmed in Academy, widescreen or anamorphic aspect ratio!');
        break;
      default:
        // the default case will catch FULLSCREEN, UNAVAILABLE or _UNKNOWN
        // it will also catch unexpected values the SDK isn't aware of, such as CINEMASCOPE
        console.log(`Other aspect ratio: ${oldestMovie.originalAspectRatio}`);
        break;
  }
} else {
  console.log("no movies found!");
}
```

### React

```bash
npm i --save @tanstack/react-query @tanstack-query-firebase/react
```

Adapted (not in the official docs): the component returns the list and shows the message of the error, and `queryClient` is created once.

```jsx
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { useListAllMovies } from '@dataconnect/generated/react';

function MyComponent() {
  const { isLoading, data, error } = useListAllMovies();
  if(isLoading) {
    return <div>Loading...</div>
  }
  if(error) {
    return <div> An Error Occurred: {error.message} </div>
  }
  return <ul>{data.movies.map(movie => <li key={movie.id}>{movie.title}</li>)}</ul>
}

const queryClient = new QueryClient();

function App() {
  return <QueryClientProvider client={queryClient}>
    <MyComponent />
  </QueryClientProvider>
}
```

Reload a list after a change:

Adapted (not in the official docs): a function component instead of a class, because hooks do not work in classes.

```jsx
import { listAllMoviesRef } from '@dataconnect/generated';
import { useCreateMovie } from '@dataconnect/generated/react';

export function AddMovieButton() {
  const mutation = useCreateMovie({ invalidate: [listAllMoviesRef()] });
  // The following will automatically cause TanStack to reload its listAllMovies query
  const addMovie = () => mutation.mutate({
    title: 'The Matrix', releaseYear: 1999, genre: 'sci-fi', rating: 5
  });
  return <button onClick={addMovie}>Add movie</button>;
}
```

### Angular

```bash
ng add @angular/fire
```

```text
// class
export class MovieListComponent {
  movies = injectListAllMovies();
}

// template
@if (movies.isPending()) {
    Loading...
}
@if (movies.error()) {
    An error has occurred: {{  movies.error() }}
}
@if (movies.data(); as data) {
    @for (movie of data.movies; track movie.id) {
    <mat-card appearance="outlined">
        <mat-card-content>{{movie.description}}</mat-card-content>
    </mat-card>
    } @empty {
        <h2>No items!</h2>
    }
}
```

## Options / Props

| Generated for `ListMovies` | Use |
| --- | --- |
| `listMovies()` | Runs the query |
| `listMoviesRef()` | Reference for `executeQuery` and `subscribe` |
| `useListMovies()` | React hook, with `react: true` |
| `injectListMovies()` | Angular function, with `angular: true` |
| `connectorConfig` | Service, connector and location for `getDataConnect` |

| `fetchPolicy` | Result |
| --- | --- |
| `PREFER_CACHE` (default) | Cache if not older than `maxAge`, else the server |
| `CACHE_ONLY` | Only the cache |
| `SERVER_ONLY` | Always the server |

| `clientCache` | Meaning |
| --- | --- |
| `maxAge` | `"0"` (default), `"30s"`, `"1h30m"` |
| `storage` | Only `memory` in web SDKs |

| SQL Connect type | TypeScript |
| --- | --- |
| `Timestamp`, `Date`, `UUID`, `Int64` | `string` |
| `Float` | `number` |

## Notes

- Call `initializeApp` first. `getDataConnect` is only needed for the emulator or for settings. `getDataConnect(connectorConfig)` is valid too and uses the default app.
- The React and Angular examples use a query named `ListAllMovies`, for example `query ListAllMovies @auth(level: PUBLIC) { movies { id title description } }`. The names in the table follow `ListMovies`.
- `queryRef` is a reference such as `listMoviesRef()`. `QueryFetchPolicy` is exported by `firebase/data-connect`.
- `getOldestMovie` stands for a query that selects `movies(orderBy: [{releaseYear: ASC}], limit: 1) { originalAspectRatio }`.
- Changing the cache settings needs a new SDK generation.
- Operations live on the server. An app version that is already installed keeps calling the old ones, so deploy compatible changes.
- Use the TanStack bindings or the built-in real-time support, not both.
- `@tanstack-query-firebase/react` 2.1.1 accepts `firebase` `^11.3.0 || ^12.0.0`, not the pinned 13.5.1. `npm` reports a peer conflict. Use `firebase` 12 with these bindings until a release supports 13.
- Web and admin SDKs generate functions with the same names. Check the import path.
- Source: https://www.npmjs.com/package/firebase/v/13.5.1 (type definitions, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/@tanstack-query-firebase/react (peer dependencies, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/web-sdk (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Real-time updates](./realtime.md)
- [Configuration files](./configuration-reference.md)
- [Local emulator](./data-connect-emulator-suite.md)
