---
source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html
---

# Bundle applications with webpack

## Signature / Usage

The use of code modules by web applications in browser scripts or Node.js creates dependencies. These code modules can have dependencies of their own, resulting in a collection of interconnected modules that your application requires to function. To manage dependencies, you can use a module bundler like `webpack`.

The `webpack` module bundler parses your application code, searching for `import` or `require` statements, to create bundles that contain all the assets your application needs. This is so that the assets can be easily served through a webpage. The SDK for JavaScript can be included in `webpack` as one of the dependencies to include in the output bundle.

For more information about `webpack`, see the [webpack module bundler](https://webpack.github.io/) on GitHub.

### Install webpack

To install the `webpack` module bundler, you must first have npm, the Node.js package manager, installed. Type the following command to install the `webpack` CLI and JavaScript module.

Adapted (not in the official docs): `webpack-cli` is added because `npm run build` runs the `webpack` command, which needs the CLI package.

```javascript
npm install --save-dev webpack webpack-cli
```

To use the `path` module for working with file and directory paths, which is installed automatically with webpack, you might need to install the Node.js `path-browserify` package.

```javascript
npm install --save-dev path-browserify
```

### Configure webpack

By default, Webpack searches for a JavaScript file named `webpack.config.js` in your project's root directory. This file specifies your configuration options. The following is an example of a `webpack.config.js` configuration file for WebPack version 5.0.0 and later.

> [!NOTE]
> Webpack configuration requirements vary depending on the version of Webpack you install. For more information, see the [Webpack documentation](https://webpack.js.org/configuration/).

```javascript
// Import path for resolving file paths
var path = require("path");
module.exports = {
  // Specify the entry point for our app.
  entry: [path.join(__dirname, "browser.js")],
  // Specify the output file containing our bundled code.
  output: {
    path: __dirname,
    filename: 'bundle.js'
  },
   // Enable WebPack to use the 'path' package.
   resolve:{
  fallback: { path: require.resolve("path-browserify")}
  }
  /**
  * In Webpack version v2.0.0 and earlier, you must tell
  * webpack how to use "json-loader" to load 'json' files.
  * To do this Enter 'npm --save-dev install json-loader' at the
  * command line to install the "json-loader' package, and include the
  * following entry in your webpack.config.js.
  * module: {
    rules: [{test: /\.json$/, use: use: "json-loader"}]
  }
  **/
};
```

In this example, `browser.js` is specified as the *entry point*. The *entry point* is the file `webpack` uses to begin searching for imported modules. The file name of the output is specified as `bundle.js`. This output file will contain all the JavaScript the application needs to run. If the code specified in the entry point imports or requires other modules, such as the SDK for JavaScript, that code is bundled without needing to specify it in the configuration.

### Run webpack

To build an application to use `webpack`, add the following to the `scripts` object in your `package.json` file.

```javascript
"build": "webpack"
```

The following is an example `package.json` file that demonstrates adding `webpack`.

Adapted (not in the official docs): `webpack-cli` is added to `devDependencies` because `npm run build` needs the CLI package.

```javascript
{
  "name": "aws-webpack",
  "version": "1.0.0",
  "description": "",
  "main": "index.js",
  "scripts": {
    "test": "echo \"Error: no test specified\" && exit 1",
    "build": "webpack"
  },
  "author": "",
  "license": "ISC",
  "dependencies": {
    "@aws-sdk/client-iam": "^3.32.0",
    "@aws-sdk/client-s3": "^3.32.0"
  },
  "devDependencies": {
    "webpack": "^5.0.0",
    "webpack-cli": "^5.0.0"
  }
}
```

To build your application, enter the following command.

```javascript
npm run build
```

The `webpack` module bundler then generates the JavaScript file you specified in your project's root directory.

### Use the webpack bundle

To use the bundle in a browser script, you can incorporate the bundle using a `<script>` tag, as shown in the following example.

```javascript
<!DOCTYPE html>
<html>
    <head>
        <title>Amazon SDK with webpack</title>
    </head>
    <body>
        <div id="list"></div>
        <script src="bundle.js"></script>
    </body>
</html>
```

### Bundle for Node.js

You can use `webpack` to generate bundles that run in Node.js by specifying `node` as a target in the configuration.

```javascript
target: "node"
```

This is useful when running a Node.js application in an environment where disk space is limited. Here is an example `webpack.config.js` configuration with Node.js specified as the output target.

Adapted (not in the official docs): the missing closing brace of `resolve` is added.

```javascript
// Import path for resolving file paths
var path = require("path");
module.exports = {
  // Specify the entry point for our app.
  entry: [path.join(__dirname, "browser.js")],
  // Specify the output file containing our bundled code.
  output: {
    path: __dirname,
    filename: 'bundle.js'
  },
  // Let webpack know to generate a Node.js bundle.
  target: "node",
   // Enable WebPack to use the 'path' package.
   resolve:{
  fallback: { path: require.resolve("path-browserify")}
  },
   /**
   * In Webpack version v2.0.0 and earlier, you must tell
   * webpack how to use "json-loader" to load 'json' files.
   * To do this Enter 'npm --save-dev install json-loader' at the
   * command line to install the "json-loader' package, and include the
   * following entry in your webpack.config.js.
   module: {
    rules: [{test: /\.json$/, use: use: "json-loader"}]
  }
  **/
};
```

### Build the SDK for Browsers

Unlike SDK for JavaScript version 2 (V2), V3 is not provided as a JavaScript file with support included for a default set of services. Instead V3 enables you to bundle and include in the browser only the SDK for JavaScript files you require, reducing overhead. We recommend using Webpack to bundle the required SDK for JavaScript files, and any additional third-party packages your require, into a single `Javascript` file, and load it into browser scripts using a `<script>` tag. For more information about Webpack, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

If you work with the SDK outside of an environment that enforces CORS in your browser and if you want access to all services provided by the SDK for JavaScript, you can build a custom copy of the SDK locally by cloning the repository and running the same build tools that build the default hosted version of the SDK. The following sections describe the steps to build the SDK with extra services and API versions.

#### Use the SDK Builder to build the SDK for JavaScript

> [!NOTE]
> Amazon Web Services version 3 (V3) no longer supports Browser Builder. To minimize bandwidth usage of browser applications, we recommend you import named modules, and bundle them to reduce size. For more information about bundling, see [Bundle applications with webpack](https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html).

## Notes

- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/webpack.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10)
- Source: https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/building-sdk-for-browsers.html (Markdown twin https://docs.aws.amazon.com/sdk-for-javascript/v3/developer-guide/building-sdk-for-browsers.md; retrieved 2026-12-02; guide Document history latest entry 2025-04-10): merged as "Build the SDK for Browsers" (decision 2026-12-02).
- Corrected from the official docs: the Node.js `webpack.config.js` example left `resolve` unclosed (closing brace added), and `webpack-cli` was added to the install command and `devDependencies` of the `package.json` example (the `webpack` command used by `npm run build` is provided by it).

## Related

- [configure-the-sdk-for-javascript](./README.md)
- [Cross-origin resource sharing (CORS)](./cors.md)
