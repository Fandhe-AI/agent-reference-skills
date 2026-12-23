---
source: https://firebase.google.com/docs/sql-connect/data-seeding-bulk-operations
---

# Seed and bulk data

Mutations for test data in the emulator, and the Admin SDK for bulk writes in production.

## Signature / Usage

### Seed related tables

Adapted (not in the official docs): the image fields are left out, and the join table rows, which the official example promises but does not contain, are added.

```graphql
mutation @transaction {
  movie_insertMany(data: [
    {
      id: "550e8400-e29b-41d4-a716-446655440000",
      title: "Inception",
      genre: "sci-fi",
    },
    {
      id: "550e8400-e29b-41d4-a716-446655440001",
      title: "The Matrix",
      genre: "action",
    }
  ])

  actor_insertMany(data: [
    {
      id: "123e4567-e89b-12d3-a456-426614174000",
      name: "Leonardo DiCaprio"
    },
    {
      id: "123e4567-e89b-12d3-a456-426614174001",
      name: "Keanu Reeves"
    }
  ])

  movieActor_insertMany(data: [
    {
      movieId: "550e8400-e29b-41d4-a716-446655440000",
      actorId: "123e4567-e89b-12d3-a456-426614174000",
      role: "main"
    },
    {
      movieId: "550e8400-e29b-41d4-a716-446655440001",
      actorId: "123e4567-e89b-12d3-a456-426614174001",
      role: "main"
    }
  ])
}
```

### Parent and children in one insert

Adapted (not in the official docs): the image field and the review IDs are left out. In the example schema, the key of a review is the movie and the user.

```graphql
# Nested insert for Movie and Review (one-to-many)
# 1 movie and 2 reviews shown
mutation {
  movie_insert(data: {
    id: "550e8400-e29b-41d4-a716-446655440000",
    title: "Inception",
    genre: "sci-fi",
    reviews_on_movie: [
      {
        rating: 5,
        reviewText: "Amazing concept!",
        user: { id: "user-uuid-123" }
      },
      {
        rating: 4,
        reviewText: "A bit confusing, but great.",
        user: { id: "user-uuid-456" }
      }
    ]
  })
}
```

### Reset to the initial values

Adapted (not in the official docs): the image field is left out.

```graphql
mutation {
  # Execute an upsertMany operation to update the Movie table
  movie_upsertMany(data: [
    {
      id: "550e8400-e29b-41d4-a716-446655440000",
      title: "Inception",
      genre: "sci-fi",
    },
    {
      id: "550e8400-e29b-41d4-a716-446655440001",
      title: "The Matrix",
      genre: "action",
    }
  ])
}
```

### Bulk writes from a server

Adapted (not in the official docs): one call is shown, and the image field is left out.

```js
import { initializeApp } from 'firebase-admin/app';
import { getDataConnect } from 'firebase-admin/data-connect';

const app = initializeApp();

const dc = getDataConnect({ location: "us-west2", serviceId: "my-service" });

const data = [
  {
    id: "550e8400-e29b-41d4-a716-446655440000",
    title: "Inception",
    genre: "sci-fi",
    // Nested reviews can be inserted atomically along with the movie
    reviews_on_movie: [
      {
        rating: 5,
        reviewText: "Amazing concept!",
        user: { id: "user-123" } // Link to existing user
      }
    ]
  }
];

const resp = await dc.insertMany("movie" /*table name*/, data);
```

## Options / Props

| Situation | Use |
| --- | --- |
| Local prototype | Mutations run from VS Code, or `dataconnect:execute` with a `.gql` file |
| Production data | Admin SDK: `insert`, `insertMany`, `upsert`, `upsertMany` |
| Large imports into a stable schema | SQL tools of Cloud SQL; change only data, not the schema |

## Notes

- `dataconnect:execute` runs against production unless `FIREBASE_DATA_CONNECT_EMULATOR_HOST` is set. See [Firebase CLI](./cli-reference.md).
- The Admin SDK writes to production too, unless `DATA_CONNECT_EMULATOR_HOST` is set. See [Admin SDK](./admin-sdk.md).
- These mutations have no name and no `@auth`. Run them as an administrator, and do not put them in a connector.
- The users in the nested examples must exist first.
- Leave out the foreign key of the parent (`movieId`) in nested rows; it is filled in.
- `upsertMany` restores changed rows but does not remove added ones. To remove added test rows, name them: `movie_deleteMany(where: { id: { in: ["..."] } })`. The official page also names a variant that deletes every row. To start from an empty database, reset the emulator data instead. See [Local emulator](./data-connect-emulator-suite.md).
- If the schema has required fields such as `imageUrl`, add them to the data.
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/mutation (`_insertMany` and `_deleteMany`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/reference/sql-connect/gql/input_object (fields of a join table, retrieved 2026-12-23)
- Source: https://github.com/firebase/firebase-tools/blob/v16.0.1/src/commands/dataconnect-execute.ts (`dataconnect:execute`, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/data-seeding-bulk-operations (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Admin SDK](./admin-sdk.md)
- [Local emulator](./data-connect-emulator-suite.md)
- [Mutations](./mutations-guide.md)
