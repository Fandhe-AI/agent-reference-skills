---
source: https://firebase.google.com/docs/sql-connect/quickstart
---

# Quickstart

From an empty directory to a React app that reads data from Cloud SQL.

## Signature / Usage

### 1. Set up the project

Adapted (not in the official docs): the CLI version is pinned.

```bash
npm install -g firebase-tools@16.0.1
firebase init dataconnect
```

`firebase init` creates or links a project and a Cloud SQL instance, writes example `.gql` files, and can add a React template. It can also be told not to generate a schema with Gemini.

### 2. Schema

Adapted (not in the official docs): the `User` table of the schema guide is added, because the reviews refer to it.

```graphql
type User @table {
  id: String! @default(expr: "auth.uid")
  username: String! @col(dataType: "varchar(50)")
}

type Movie @table {
  # Every table has an implicit primary key field that looks something like:
  #  id: UUID! @default(expr: "uuidV4()")
  title: String!
  imageUrl: String!
  genre: String
}

type Review @table(key: ["movie", "user"]) {
  user: User!
  movie: Movie!
  rating: Int
  reviewText: String
  reviewDate: Date! @default(expr: "request.time")
}
```

### 3. Operations

Adapted (not in the official docs): the query also selects `id`, which the React app below reads.

```graphql
query ListMovies @auth(level: PUBLIC, insecureReason: "Anyone can list all movies and their reviews.") {
  movies {
    id title imageUrl genre
    reviews_on_movie {
      rating reviewDate
      user { username }
    }
  }
}
```

```graphql
mutation AddReview($movieId: UUID!, $rating: Int!, $reviewText: String!) @auth(level: USER) {
  review_upsert(
    data: {
      userId_expr: "auth.uid"
      movieId: $movieId
      rating: $rating
      reviewText: $reviewText
    }
  )
}
```

### 4. Run locally, then deploy

```bash
firebase emulators:start
```

While the emulator runs, add sample data to it from a second terminal:

Adapted (not in the official docs): the emulator host is set, so that the data does not go to production, and the CLI version is pinned instead of `@latest`.

```bash
FIREBASE_DATA_CONNECT_EMULATOR_HOST="127.0.0.1:9399" npx -y firebase-tools@16.0.1 \
  dataconnect:execute dataconnect/seed_data.gql
```

Deploy the schema and the operations:

```bash
firebase deploy --only dataconnect
```

Generate the SDK:

Adapted (not in the official docs): the CLI version is pinned instead of `@latest`.

```bash
npx -y firebase-tools@16.0.1 dataconnect:sdk:generate
```

### 5. React app

Adapted (not in the official docs): `firebase` is limited to version 12, and the CLI version is pinned instead of `@latest`. See Notes.

```bash
npx -y firebase-tools@16.0.1 \
  apps:create web react-example
npx -y firebase-tools@16.0.1 \
  apps:sdkconfig web \
  -o web-app/src/firebase-config.json
cd web-app
npm i firebase@12 \
  @tanstack/react-query \
  @tanstack-query-firebase/react
```

```jsx
import { initializeApp } from 'firebase/app';
import firebaseConfig from './firebase-config.json';
import { QueryClient, QueryClientProvider } from '@tanstack/react-query';
import { useListMovies } from '@dataconnect/generated/react';
import './App.css';

const app = initializeApp(firebaseConfig);
const queryClient = new QueryClient();

function App() {
  return (
    <QueryClientProvider client={queryClient}>
      <Movies />
    </QueryClientProvider>
  );
}

function Movies() {
  const { isLoading, data } = useListMovies();
  if (isLoading) {
    return <h1>...</h1>
  }
  return (
    <>
      {data?.movies.map(
        movie => <h1 key={movie.id}>{movie.title}</h1>
      )}
    </>
  );
}

export default App;
```

```bash
npm run dev
```

## Options / Props

| Path | Contents |
| --- | --- |
| `dataconnect/schema/schema.gql` | Tables |
| `dataconnect/example/*.gql` | Queries and mutations of the connector |
| `dataconnect/seed_data.gql` | Sample data |
| `dataconnect/dataconnect.yaml` | Region, instance and database name |

## Notes

- A review refers to a user row. Insert the user (`user_insert` or `user_upsert`) before the first `AddReview`, or the foreign key constraint rejects it.
- `npm i firebase` installs version 13, which `@tanstack-query-firebase/react` 2.1.1 does not accept (`^11.3.0 || ^12.0.0`), so `npm` stops with a peer conflict. Use version 12 until a release supports 13.
- `dataconnect:execute` runs against production unless `FIREBASE_DATA_CONNECT_EMULATOR_HOST` is set, as in the command above. It runs arbitrary GraphQL with administrator rights. The deployed database stays empty until you add data on purpose.
- Creating a Cloud SQL instance can take up to 15 minutes, and it is billed after the trial.
- `firebase-tools` 16.0.1 needs Node.js 22 or later.
- In VS Code, the SQL Connect extension runs the emulator and single operations with a click.
- Omitted: the installer that pipes a downloaded script into `bash`. It installs the Firebase CLI and the SQL Connect VS Code extension, then runs `firebase init dataconnect`. The commands in step 1 do this without the extension, which you install separately.
- Omitted: the plain React example of the quickstart page. It calls `listMovies.then(...)` without calling the function, and stores the whole response object where the list of movies is expected.
- Source: https://firebase.google.com/docs/sql-connect/quickstart/react (React app and commands, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/cli-reference (instance creation time, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/commands/dataconnect-execute.ts (execution target, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/package.json (Node.js version, retrieved 2026-12-23)
- Source: https://www.npmjs.com/package/@tanstack-query-firebase/react (peer dependencies, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/quickstart (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Schemas](./schemas-guide.md)
- [Web SDK](./web-sdk.md)
- [Pricing](./pricing.md)
