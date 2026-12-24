---
source: https://firebase.google.com/docs/sql-connect/ai-assistance
---

# AI assistance

Generate schemas and operations from a description: with Gemini in the console and VS Code, or with a coding agent through the Firebase MCP server and agent skills.

## Signature / Usage

Skills for a coding agent. List them, read the ones you need in the repository, then install them by name:

Adapted (not in the official docs): the official command installs every skill without a confirmation (`--skill "*" -y`). Here you choose one skill and confirm it.

```bash
npx skills add firebase/agent-skills --list
npx skills add firebase/agent-skills --skill SKILL_NAME
```

A generated query, for "Return the top five movies of 2022, in descending order by rating":

```graphql
query TopMovies2022 {
  movies(where: {releaseYear: {eq: 2022}}, orderBy: [{rating: DESC}], limit: 5) {
    id
    title
    rating
    releaseYear
  }
}
```

A generated query with variables:

Adapted (not in the official docs): `id` is not selected from `reviews`, because a `Review` table with `key: ["movie", "user"]` has no such field.

```graphql
query ListReviewsByGenreAndRating($genre: String, $minRating: Int, $maxRating: Int) @auth(level: PUBLIC) {
  reviews(where: {
    movie: {
      genre: {eq: $genre}
    },
    rating: {ge: $minRating, le: $maxRating}
  }) {
    user {
      username
    }
    movie {
      title
      genre
    }
    rating
    reviewText
    reviewDate
  }
}
```

```json
{"genre":"sci-fi", "minRating":4, "maxRating":9}
```

## Options / Props

| Tool | What it does |
| --- | --- |
| Firebase console, **Help me write GraphQL** | Generates and runs operations |
| `firebase init dataconnect` | Schema, operations and sample data from an app idea |
| VS Code extension | Turns a `#` comment in a `.gql` file into an operation |
| Firebase MCP server | Lets an agent create files, fix compile errors and run operations |

| Role | Needed to |
| --- | --- |
| `roles/firebasedataconnect.viewer` | Generate |
| `roles/firebasedataconnect.dataAdmin` | Run generated operations in the console |

## Notes

- Review generated operations before you deploy. Look at `@auth` first, and at the filters of operations with `PUBLIC` or `USER`.
- Running a mutation in the console changes real data. An agent with the MCP server can do that too, so develop against the emulator.
- Do not enter personal data or user data in a prompt.
- Skills are instructions that your agent follows. Read them before you install them.
- The queries assume the tables of the [Quickstart](./quickstart.md), with the fields `rating` and `releaseYear` added to `Movie`.
- The official variables example writes `"releaseYear":"1999"`. For an `Int` variable, pass a number.
- Source: https://firebase.google.com/docs/sql-connect/quickstart-ai (agent skills, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/ai-assistance (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Authorization and security](./authorization-and-security.md)
- [Quickstart](./quickstart.md)
- [Local emulator](./data-connect-emulator-suite.md)
