---
source: https://firebase.google.com/docs/sql-connect/queries-guide
---

# Queries: aggregation and enums

Aggregate fields are generated for each field of a table. Selecting them next to normal fields groups the rows.

## Signature / Usage

```graphql
  type Product @table {
    name: String!
    manufacturer: String!
    quantityInStock: Int!
    price: Float!
    expirationDate: Date
  }
```

### Whole table

```graphql
query CountProducts {
  products {
    _count
  }
}
```

```json
{
  "products": [
    {
    "_count": 5
    }
  ]
}
```

```graphql
query NumericAggregates {
  products {
  quantityInStock_max
  price_min
  price_avg
  quantityInStock_sum
  }
}
```

### Distinct values

```graphql
query ListDistinctManufacturers {
  products(distinct: true) {
    manufacturer
  }
}
```

```graphql
query CountDistinctManufacturers {
  products {
    manufacturer_count(distinct: true)
  }
}
```

### Groups

```graphql
query MostExpensiveProductByManufacturer {
  products {
  manufacturer
  price_max
  }
}
```

```json
{
  "products": [
    { "manufacturer": "Acme", "price_max": 2.99 },
    { "manufacturer": "Beta", "price_max": 5.99 }
  ]
}
```

Filter the groups:

```graphql
query FilteredMostExpensiveProductByManufacturer {
  products(having: {price_max: {ge: 2.99}}) {
  manufacturer
  price_max
  }
}
```

### Across tables

```graphql
  type Product @table {
    name: String!
    manufacturer: Manufacturer!
    quantityInStock: Int!
    price: Float!
    expirationDate: Date
  }

  type Manufacturer @table {
    name: String!
    headquartersCountry: String!
  }
```

Adapted (not in the official docs): the unused `$id` variable is removed.

```graphql
query GetProductCount {
  manufacturers {
    name
    products_on_manufacturer {
      _count
    }
  }
}
```

### Enums

```graphql
query ListMoviesByAspectRatio($aspectRatio: AspectRatio!) @auth(level: PUBLIC) {
  movies(where:
    {originalAspectRatio: {eq: $aspectRatio}}
) {
    id
    title
    imageUrl
    releaseYear
    genre
    rating
    tags
    description
    otherAspectRatios
  }
}
```

```graphql
query MovieCountByOriginalAspectRatio @auth(level: PUBLIC) {
  movies {
    _count
    originalAspectRatio
  }
}
```

## Options / Props

| Field | Available for |
| --- | --- |
| `_count` | The rows |
| `<field>_count` | All fields; counts non-null values |
| `<field>_min`, `<field>_max` | Numbers, `Date`, `Timestamp` |
| `<field>_sum`, `<field>_avg` | Numbers |

| Argument | Effect |
| --- | --- |
| `where` | Filters rows before grouping |
| `having` | Filters groups by their aggregates |
| `distinct: true` | Unique rows, or unique values in an aggregate |

| Enum filter | Example |
| --- | --- |
| Order | `movies(where: {originalAspectRatio: {lt: $aspectRatio}})`; earlier enum values are smaller |
| List field | `movies(where: {otherAspectRatios: {includesAll: [ACADEMY, WIDESCREEN]}})` |

## Notes

- Aggregation runs on the server, so clients can see a total without access to the rows. This only holds if no other operation exposes the rows.
- The enum examples use the `Movie` table of the enum section in [Schemas](./schemas-guide.md).
- The product examples have no `@auth`, so only the Admin SDK and the console can run them.
- Enums support only the `_count` aggregate.
- Source: https://firebase.google.com/docs/sql-connect/queries-guide (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Filters and relations](./queries-guide-1.md)
- [Native SQL](./native-sql.md)
- [Full-text search](./solutions-full-text-search.md)
