---
source: https://firebase.google.com/docs/analytics/measure-ecommerce
---

# Measure ecommerce

Log product, cart, checkout, purchase, refund, and promotion events with an `items` array. Ad revenue follows the same `currency` and `value` rules.

## Signature / Usage

### Items

```javascript
// A pair of jeggings
const item_jeggings = {
  item_id: 'SKU_123',
  item_name: 'jeggings',
  item_category: 'pants',
  item_variant: 'black',
  item_brand: 'Google',
  price: 9.99
};
```

### Lists and carts

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

// Prepare ecommerce event params
const params2 = {
  item_list_id: 'L001',
  item_list_name: 'Related products',
  items: [item_jeggings]
};

// Log event
const analytics = getAnalytics();
logEvent(analytics, 'select_item', params2);
```

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

// Specify order quantity
const item_jeggings_quantity = {
  ...item_jeggings,
  quantity: 2
};

// Prepare ecommerce bundle
const params4 = {
  currency: 'USD',
  value: 19.98,
  items: [item_jeggings_quantity]
};

// Log event when a product is added to a wishlist
const analytics = getAnalytics();
logEvent(analytics, 'add_to_wishlist', params4);

// Log event when a product is added to the cart
logEvent(analytics, 'add_to_cart', params4);
```

### Purchase

Adapted (not in the official docs): `value` is `9.99` instead of `14.98`, so that it equals the price of the items.

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

// Prepare ecommerce bundle
const params10 = {
  transaction_id: 'T12345',
  affiliation: 'Google Store',
  currency: 'USD',
  value: 9.99, // Total Revenue
  tax: 2.85,
  shipping: 5.34,
  coupon: 'SUMMER_FUN',
  items: [item_jeggings]
};

// Log event
const analytics = getAnalytics();
logEvent(analytics, 'purchase', params10);
```

### Refund

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

// Prepare ecommerce params
const params11 = {
  transaction_id: 'T12345', // Required
  affiliation: 'Google Store',
  currency: 'USD',
  value: 9.99,
  items: []
};

// (Optional) For partial refunds, define the item_id and quantity of refunded items
const refundedProduct = {
  item_id: 'SKU_123', // Required
  quantity: 1 // Required
};
params11.items.push(refundedProduct);

// Log event
const analytics = getAnalytics();
logEvent(analytics, 'refund', params11);
```

### Promotion

```javascript
import { getAnalytics, logEvent } from "firebase/analytics";

// Prepare ecommerce params
const params12 = {
  promotion_id: 'ABC123',
  promotion_name: 'Summer Sale',
  creative_name: 'summer2020_promo.jpg',
  creative_slot: 'featured_app_1',
  location_id: 'HERO_BANNER',
  items: [item_jeggings]
};

// Log event when a promotion is displayed
const analytics = getAnalytics();
logEvent(analytics, 'view_promotion', params12);

// Log event when a promotion is selected
logEvent(analytics, 'select_promotion', params12);
```

## Options / Props

| Step | Event | Parameters besides `items` |
| --- | --- | --- |
| Product list shown | `view_item_list` | `item_list_id`, `item_list_name` |
| Product selected | `select_item` | `item_list_id`, `item_list_name` |
| Details viewed | `view_item` | `currency`, `value` |
| Wishlist, cart | `add_to_wishlist`, `add_to_cart`, `view_cart`, `remove_from_cart` | `currency`, `value` |
| Checkout started | `begin_checkout` | `currency`, `value`, `coupon` |
| Shipping | `add_shipping_info` | also `shipping_tier` |
| Payment | `add_payment_info` | also `payment_type` |
| Purchase, refund | `purchase`, `refund` | `transaction_id`, `affiliation`, `currency`, `value`, `tax`, `shipping`, `coupon` |
| Promotion | `view_promotion`, `select_promotion` | `promotion_id`, `promotion_name`, `creative_name`, `creative_slot`, `location_id` |

| Limit | Value |
| --- | --- |
| Items per event | 200; further items are dropped |
| Item-scoped custom parameters | 27 per item, for example `item_color` |
| Item-scoped custom dimensions | 10 (standard), 25 (Analytics 360) |

## Notes

- Official example corrections: `value` should be the sum of price times quantity without tax and shipping ([event reference](https://developers.google.com/analytics/devguides/collection/ga4/reference/events)). The official `begin_checkout`, `add_shipping_info`, `add_payment_info`, and `purchase` examples use `14.98`, and `remove_from_cart` uses `24.99`, for one item that costs `9.99`.
- Log a purchase once, with a unique `transaction_id`.
- `currency` is a three-letter ISO 4217 code. `value` is a number with a dot as decimal separator, not a localized string.
- Ad revenue (`ad_impression`) is a mobile feature. AdMob logs it automatically when linked; for other ad platforms, the app logs the event with `currency` and `value` from the platform callback. See the [official guide](https://firebase.google.com/docs/analytics/measure-ad-revenue) for the Swift, Kotlin, and Unity code.
- Source: https://firebase.google.com/docs/analytics/measure-ecommerce (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)
- Source: https://firebase.google.com/docs/analytics/measure-ad-revenue (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Log events](./web-events.md)
- [Extend with Cloud Functions](./extend-with-functions.md)
