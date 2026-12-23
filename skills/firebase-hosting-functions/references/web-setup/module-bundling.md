---
source: https://firebase.google.com/docs/web/module-bundling
---

# Use module bundlers

Bundle the modular SDK with webpack, Rollup, or esbuild, so that unused code is removed (*tree shaking*). None of them needs a configuration that is specific to Firebase.

## Signature / Usage

### Entry point for all three

```bash
npm i firebase
```

```javascript
// src/index.js
import { initializeApp } from 'firebase/app';
import { getFirestore, doc, getDoc } from 'firebase/firestore/lite';

const firebaseApp = initializeApp({ /* config */ });
const db = getFirestore(firebaseApp);

async function loadCity(name) {
  const cityDoc = doc(db, `cities/${name}`);
  const snapshot = await getDoc(cityDoc);
  return {
    id: snapshot.id,
    ...snapshot.data(),
  };
}
```

The function returns only the `id` if the document does not exist. Check `snapshot.exists()` if this matters. If `name` comes from a user, reject values with `/`.

### webpack

```bash
npm i webpack webpack-cli -D
```

Create `webpack.config.js`:

```javascript
const path = require('path');

module.exports = {
  // The entry point file described above
  entry: './src/index.js',
  // The location of the build folder described above
  output: {
    path: path.resolve(__dirname, 'dist'),
    filename: 'bundle.js'
  },
  // Optional and for development only. This provides the ability to
  // map the built code back to the original source format when debugging.
  devtool: 'eval-source-map',
};
```

### Rollup

```bash
npm i rollup @rollup/plugin-node-resolve -D
```

Adapted (not in the official docs): the file is named `rollup.config.mjs` instead of `rollup.config.js`, because it uses `import` and the `package.json` of the guide does not set `"type": "module"`.

```javascript
// rollup.config.mjs
import { nodeResolve } from '@rollup/plugin-node-resolve';

export default {
  // the entry point file described above
  input: 'src/index.js',
  // the output for the build folder described above
  output: {
    file: 'dist/bundle.js',
    // Optional and for development only. This provides the ability to
    // map the built code back to the original source format when debugging.
    sourcemap: 'inline',
    // Configure Rollup to convert your module code to a scoped function
    // that "immediate invokes". See the Rollup documentation for more
    // information: https://rollupjs.org/guide/en/#outputformat
    format: 'iife'
  },
  // Add the plugin to map import paths to dependencies
  // installed with npm
  plugins: [nodeResolve()]
};
```

### esbuild

```bash
npm i esbuild -D
```

Create `esbuild.config.js`:

```javascript
require('esbuild').build({
  // the entry point file described above
  entryPoints: ['src/index.js'],
  // the build folder location described above
  outfile: 'dist/bundle.js',
  bundle: true,
  // Replace with the browser versions you need to target
  target: ['chrome60', 'firefox60', 'safari11', 'edge20'],
  // Optional and for development only. This provides the ability to
  // map the built code back to the original source format when debugging.
  sourcemap: 'inline',
}).catch(() => process.exit(1))
```

## Options / Props

| Bundler | `build` script in `package.json` |
| --- | --- |
| webpack | `webpack --mode=development` |
| Rollup | `rollup -c rollup.config.mjs` |
| esbuild | `node ./esbuild.config.js` |

## Notes

- Run `npm run build`. The result is `dist/bundle.js`. Do not commit `dist`.
- For production, use `--mode=production` in webpack, turn on minification, and remove the inline source map. It contains your source code.
- Only the functions that you import are bundled. For example, `getRedirectResult` is not in the bundle if you do not use it.
- `firebase/firestore/lite` is smaller than `firebase/firestore`, but it has no realtime listeners and no offline cache.
- Bundle [service workers](./best-practices.md) separately.
- Source: https://firebase.google.com/docs/web/module-bundling (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related

- [Setup](./setup.md)
- [Upgrade to the modular API](./modular-upgrade.md)
