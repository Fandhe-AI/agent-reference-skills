---
source: https://firebase.google.com/docs/functions/organize-functions
---

# Organize multiple functions

Organize many functions with codebases, multiple files, and function groups.

## Signature / Usage
### Codebases
You can use the `codebase` property of the functions configuration object in `firebase.json` to manage a large collection of functions across multiple repositories or sub-packages within a single repository monorepo setup:
```json
# firebase.json
"functions": {
  "codebase": "my-codebase"
  # NOTE: Codebase must be less than 63 characters and can contain only
  # lowercase letters, numeric characters, underscores, and dashes.
}
```
The `codebase` property is supported in Firebase CLI v10.7.1 and above.
#### Multiple repositories
The `codebase` property can help simplify the management of multiple repositories. Let's examine a case where you have two different repositories that deploy functions to the same Firebase project.

Without codebase annotations, the Firebase CLI would have prompted you to delete functions defined in the other repository at the time of deploy.

You can avoid this problem by adding a unique codebase annotation in the functions configuration section of the `firebase.json` in each project repository:
```json
# repoA/firebase.json
"functions": {
  "codebase": "repo-a"
}

# repoB/firebase.json
"functions": {
  "codebase": "repo-b"
}
```
With codebase annotation, the Firebase CLI no longer prompts you to delete functions defined outside of your immediate repository.
#### Monorepo source packages
The `codebase` property can help simplify the management of multiple source packages in a single repository. Let's examine a case where you have a firebase project directory with function definitions spread across several sub-packages:
```text
$  tree .
├── firebase.json
├── teamA
│   ├── index.js
│   └── package.json
└── teamB
    ├── index.js
    └── package.json
```
To support monrepo setup like this, define multiple functions configurations in `firebase.json`:
```json
"functions": [
  {
    "source": "teamA",
    "codebase": "team-a"
  },
  {
    "source": "teamB",
    "codebase": "team-b"
  },
]
```
With this configuration, the Firebase CLI deploys functions from all packages in a single deploy command:
```bash
$ firebase deploy --only functions
```
You can also deploy a specific codebase:
```bash
$ firebase deploy --only functions:team-b
```
### Multiple files
This can become hard to manage with more than a few functions. Instead, you can put all of your logic for each function in its own file and use your source file as a list of exports:

**index.js**
```javascript
const foo = require('./foo');
const bar = require('./bar');
exports.foo = foo.foo;
exports.bar = bar.bar;
```
### Group functions
In many projects, functions can be separated into logical groups that should be deployed and maintained together. For example, you might have a group of functions used for reporting metrics:

**metrics.js**
```

const functions = require('firebase-functions/v1');
exports.usageStats = functions.https.onRequest((request, response) => {
  // ...
});
exports.nightlyReport = functions.https.onRequest((request, response) => {
  // ...
});
```
You can put these functions into a group when exporting them in your `index.js` file:

**index.js**
```

// Export both functions from metrics.js in the "metrics" group:
//  - metrics-usageStats
//  - metrics-nightlyReport
exports.metrics = require('./metrics');
```
When deployed, functions will be prefixed with the name of their group, so in this example the functions would be named `metrics-usageStats` and `metrics-nightlyReport`.

When deploying functions you can limit the action to a single group:
```

firebase deploy --only functions:metrics
```

## Options / Props
### When to split codebases
This setup fits the following use cases:

- You have a *monorepo* setup and have different teams manage their own function definitions in an isolated package.
- You have a function with a heavy external dependency and a long-running initialization, and want to isolate that function from other, latency-sensitive functions.
### Cold starts
> [!NOTE]
> **Note:** While [organizing functions in codebases](#codebases) lets you benefit by skipping unmodified functions during deploy, writing functions in multiple files will still affect the node module for your functions and you won't benefit from skipped deploys. Splitting functions across files or groups is for code organization only. At cold start, `index.js` or `main.py` still loads every imported file's dependencies. To isolate heavy dependencies from latency-sensitive functions, use [codebase isolation](#codebases) or [lazy-load dependencies](https://firebase.google.com/docs/functions/tips#lazy-load-dependencies).

## Notes
- `codebase` requires Firebase CLI 10.7.1 or later.
- Without distinct codebases, deploying one repository prompts you to delete the functions of the other.
- The JSON fragments of `firebase.json` are shown as in the source (without the outer braces and, in places, with comments or a trailing comma); add braces and remove comments and trailing commas in a real file.
- The multiple-file samples use the 1st gen `firebase-functions/v1` API.
- Omitted: the repository directory tree and the CLI output listings for multiple repositories.
- Source: https://firebase.google.com/docs/functions/organize-functions (retrieved 2026-12-23; CC BY 4.0, code samples Apache 2.0)

## Related
- [Manage functions](./manage-functions.md)
- [Handling dependencies](./handle-dependencies.md)
