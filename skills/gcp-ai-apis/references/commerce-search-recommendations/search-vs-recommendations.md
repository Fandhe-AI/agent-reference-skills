---
source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/search-vs-recommendations
---

# Search and browse in AI Commerce Search

AI Commerce Search exposes one unified API for text search and browse. For search, the service owns relevance and revenue-optimized ranking. For browse, you own which products belong to a category (through filters) and the service owns the revenue-optimized ranking. This page lists the user event fields and request shapes each mode needs.

## Signature / Usage

### Search request

User events for search carry `eventType = "search"` plus a text query, optional filters and the standard mandatory user event fields.

The source says these examples represent request structures as they would pass to configuration dictionary methods using the Python client libraries.

```text
  # Construct the search request
  search_request = {
      "query": "red running shoes", # User's search query
      "filter": "brand:ANY('Nike')", # Optional filter
      "page_size": 10 # Number of results per page
  }

# Send the request to the VAIS:Commerce API
  search_response = client.search(search_request)

# Process the search results
  for product in search_response.results:
      print(product.title, product.price)
```

### Browse requests

The source shows four alternative browse request shapes ("Just choose one format"). The last request in the block sets the browse category and the filter to the same value.

```text
  # a browse request with a custom category attribute
  browse_request = {
      "page_categories": ["Men's > Clothing > Shirts"], # Represents full taxonomy Path on the site
      "filter": "category:ANY('Shirts') AND gender: ANY('Male')", # Compulsory filter on custom attribute
      "page_size": 10
  }
  # a browse request showing category ID (Men's shirts custom id)
  browse_request = {
      "page_categories": ["Men's > Clothing > Shirts"],
      "filter": "categoryid:ANY(1234)", # Another custom attribute for categories
      "page_size": 10
  }
  # another example showing category ID's (Men's shirts custom id)
  browse_request = {
      "page_categories": ["1234"],  # Also ok to use unique category id's here
      "filter": "categoryid:ANY(1234)",
      "page_size": 10
  }
  # browse and filter set with the same value
  browse_request = {
      "page_category": ["Men's > Clothing > Shirts"], # Browse category
      "filter": "attributes.pageCategories:ANY('Men's > Clothing > Shirts')", # Compulsory filter
      "page_size": 10 # Number of results per page
  }
  # Send the request to the API
  browse_response = client.search(browse_request)
  # Process the browse results
  for product in browse_response.results:
      print(product.title, product.price)
```

## Notes

- Search vs browse: search is driven by user intent (a shopper's query, such as *red running shoes*) and AI Commerce Search is responsible for the relevance of products and their ranking (revenue optimized). Browse is guided by predefined categories (brand, category or promotions, such as **Shirts** in **Men's Clothing**); you are responsible for the relevance of the products listed (through filters) and AI Commerce Search for their ranking (revenue optimized). User events for both use `eventType = "search"`.
- Search user event fields: text query (the core of a search request; captures the search intent); filters (optional; facets like brand, price range or color); ranking and personalization are applied automatically from relevance, potential revenue and individual user behavior.
- Browse user event fields: `page_categories` (the category or banner under which products appear; physical client libraries or older APIs might still show the singular `page_category`; it can optionally be the same as `categories[]` in the catalog but must represent the category that the filter represents); a compulsory filter (the criteria for products included in the browse results); the browse user event must contain the same `page_categories` and filter values as the API request. To set `pageCategories` (browse) and `attributes.pageCategories` (filter) with the same value, create a non-searchable `attributes.pageCategories` object listing every page the product should appear in.
- The two Python blocks are shown as `text`, not `python`: the source writes them with module-level indentation (they do not parse as Python), uses `client` without defining it, and the last filter `'Men's > Clothing > Shirts'` has an unbalanced single quote. They illustrate request dictionaries only.
- The source's note on the catalog `categories[]` field says: "The catalog's `categories[]` field is designed to provide the overall taxonomy. It's normally a read-only attribute meant for model training (e.g., structure for VAIS:Commerce models) and *is not for filtering* in browse requests. While the `categories[]` field can hold multiple values, it avoids holding purely flat, unrelated values. It's meant to represent valid hierarchies." It continues: "For browse filters, fields like `category` or `categoryid`, as shown in these examples, are typically custom attributes that you provide."
- Source inconsistency: other sources set `categories` on products and filter on it. In the Retail API Discovery documents (`retail.v2.json`, `retail.v2beta.json`, `retail.v2alpha.json`, schema `Product`), `categories` has no `readOnly` flag; its description starts "Optional. Product categories." and says "Must be set for Type.PRIMARY Product otherwise an INVALID_ARGUMENT error is returned." The manage catalog source creates a product with `"categories": "CATEGORY"` in the `products.create` body. The filter and order source lists `"categories"` among the supported textual filter fields ("The Product.categories."), and the search-basic source restricts a browse request with `categories: ANY("Home & Garden")` in the filter (see `search-basic.md`). The browse examples on this page filter on custom attributes instead (`category`, `categoryid`, `attributes.pageCategories`).
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/manage-catalog (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/filter-and-order (retrieved 2026-11-28)
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/search-basic (retrieved 2026-11-28)
- Source inconsistency: the first browse example and the last one use different field names (`page_categories` and `page_category`); the source says the singular form may still appear in physical client libraries or older APIs. The filter strings use single quotes as the source writes them. See the `search-basic.md` page for a client-library example that sets `placement` and `visitor_id`.
- Names: AI Commerce Search was formerly Vertex AI Search for commerce / Retail Search; the API stays `retail.googleapis.com`. The source comments say "VAIS:Commerce API"; that name is kept as written.
- Distance line: Agent Search (Discovery Engine) and Agent Search for Industry are covered by the `gcp-agent-search` skill, not here.
- Source: https://docs.cloud.google.com/gemini-enterprise-cx/ai-commerce-search/search-vs-recommendations (retrieved 2026-11-28; CC BY 4.0, code samples Apache 2.0)

## Related

- [search-basic.md](./search-basic.md)
- [predict.md](./predict.md)
- [models.md](./models.md)
