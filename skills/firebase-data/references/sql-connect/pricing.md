---
source: https://firebase.google.com/docs/sql-connect/pricing
---

# Pricing

You pay for SQL Connect operations and egress, for the Cloud SQL instance, and for Vertex AI if you use it.

## Signature / Usage

One operation can read or change many rows and tables, and counts once:

Snippet taken from https://firebase.google.com/docs/sql-connect/quickstart

```graphql
query ListMovies @auth(level: PUBLIC, insecureReason: "Anyone can list all movies and their reviews.") {
  movies {
    title imageUrl genre
    reviews_on_movie {
      rating reviewDate
      user { username }
    }
  }
}
```

## Options / Props

| Item | Price in USD on the retrieval date |
| --- | --- |
| Operations from clients | 250,000 per month free, then 0.90 per million (Blaze) |
| Egress | 10 GiB per month free, then Google Cloud Premium Tier rates |
| Cloud SQL | From 9.37 per month, by region and size |
| Embeddings | Vertex AI prices |

| No-cost trial | On the Spark plan | On the Blaze plan |
| --- | --- | --- |
| Length | 90 days, then archived; deleted after 90 more days | 3 months, then billed |
| Instances | 1 per project, ever | 1 per project, 5 per billing account |
| Daily limits | 8,200 operations, 330 MiB egress | None given on the page |
| Machine | Fixed | `db-f1-micro`, 10 GB |

## Notes

- The example uses the tables of the [Quickstart](./quickstart.md).
- There is no price per row. An expensive query costs database load, not operations.
- After a Blaze trial, the instance is **billed automatically**. Delete it if you do not need it.
- On Blaze, a change of the instance (more resources, private IP, backups) ends the trial at once.
- A budget sends alerts. It does not stop usage.
- Check the current prices on the official page before you plan.
- Source: https://firebase.google.com/docs/sql-connect/quickstart (example, retrieved 2026-12-23)
- Source: https://firebase.google.com/docs/sql-connect/pricing (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Services and databases](./manage-services-and-databases.md)
- [Vector similarity search](./solutions-vector-similarity-search.md)
- [Quickstart](./quickstart.md)
