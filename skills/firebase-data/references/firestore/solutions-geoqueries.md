---
source: https://firebase.google.com/docs/firestore/solutions/geoqueries
---

# Geo queries with geohashes

Geohashes encode latitude and longitude as a Base32 string, so nearby places can be queried with one indexed field.

## Signature / Usage

```bash
npm install --save geofire-common
```

Store a geohash with each document:

```js
import { doc, updateDoc } from 'firebase/firestore';

// Compute the GeoHash for a lat/lng point
const lat = 51.5074;
const lng = 0.1278;
const hash = geofire.geohashForLocation([lat, lng]);

// Add the hash and the lat/lng to the document. We will use the hash
// for queries and the lat/lng for distance comparisons.
const londonRef = doc(db, 'cities', 'LON');
await updateDoc(londonRef, {
  geohash: hash,
  lat: lat,
  lng: lng
});
```

Query the bounding ranges and filter false positives:

```js
import { collection, query, orderBy, startAt, endAt, getDocs } from 'firebase/firestore';

// Find cities within 50km of London
const center = [51.5074, 0.1278];
const radiusInM = 50 * 1000;

// Each item in 'bounds' represents a startAt/endAt pair. We have to issue
// a separate query for each pair. There can be up to 9 pairs of bounds
// depending on overlap, but in most cases there are 4.
// @ts-ignore
const bounds = geofire.geohashQueryBounds(center, radiusInM);
const promises = [];
for (const b of bounds) {
  const q = query(
    collection(db, 'cities'),
    orderBy('geohash'),
    startAt(b[0]),
    endAt(b[1]));

  promises.push(getDocs(q));
}

// Collect all the query results together into a single list
const snapshots = await Promise.all(promises);

const matchingDocs = [];
for (const snap of snapshots) {
  for (const doc of snap.docs) {
    const lat = doc.get('lat');
    const lng = doc.get('lng');

    // We have to filter out a few false positives due to GeoHash
    // accuracy, but most will match
    // @ts-ignore
    const distanceInKm = geofire.distanceBetween([lat, lng], center);
    const distanceInM = distanceInKm * 1000;
    if (distanceInM <= radiusInM) {
      matchingDocs.push(doc);
    }
  }
}
```

## Options / Props

| Function | Purpose |
| --- | --- |
| `geohashForLocation([lat, lng])` | Geohash for a point |
| `geohashQueryBounds(center, radiusInM)` | `startAt` / `endAt` pairs covering a circle |
| `distanceBetween(a, b)` | Distance in kilometers |

## Notes

- The examples use a `geofire` namespace without importing it: add `import * as geofire from 'geofire-common'` (version 6.0.0 at retrieval).
- Each pair of bounds needs its own query: usually 4, at most 9.
- Results include false positives that cost extra reads; filter by distance on the client.
- Accuracy drops near the poles, giving more false positives.
- A long shared prefix means two points are close, but close points can have very different hashes.
- Source: https://firebase.google.com/docs/firestore/solutions/geoqueries (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Queries](./query-data-queries.md)
- [Query cursors](./query-data-query-cursors.md)
