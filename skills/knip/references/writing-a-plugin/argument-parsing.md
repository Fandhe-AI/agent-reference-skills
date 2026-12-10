# Argument Parsing

Source: https://knip.dev/writing-a-plugin/argument-parsing

## Overview

Customize how CLI arguments are processed for tool executables. Uses minimist-compatible options.

```ts
const args = {
  args: (args) => args, // modify/filter the array of raw args
  config: true, // shorthand to add `--config [config file]` (and shortcut `-c`) as a `config` file
  fromArgs: ['exec'], // re-parse what's behind `exec` as a new script
};

export default {
  title: 'my-plugin',
  args,
};
```

## Configuration Options

### alias

Argument aliases: `{ require: ['r'] }` → `-r` as shorthand for `--require`.

### args

Modify/filter arguments before parsing. Accepts function `(args: string[]) => string[]`.

### binaries

Executable names for the dependency. Default: plugin name.

```javascript
{ binaries: ['tsc'] }
```

### boolean

Mark arguments as boolean type. By default, arguments are expected to have string values. Set to `true` to have only `string` arguments take a value, like Node.js does.

### config

Arguments containing config file paths. Shorthand `true` sets alias, string, and config.

```javascript
{ config: ['p'] }  // handles -p tsconfig.lib.json
```

### fromArgs

Parse return value as new script. Can be an array of strings, or a function that returns an array of strings, parsed separately. A function can also return a string to have it parsed as shell script text, for tools that run the command in a shell (e.g. `env-cmd --use-shell`):

```javascript
{ fromArgs: ['exec'] }  // nodemon --exec "node index.js"
```

### nodeImportArgs

Shorthand for Node import aliases:

```javascript
{ import: ['r', 'experimental-loader', 'require', 'loader'] }
```

### passToConfig

Set to `true` to receive invocations from package scripts in `options.configArgs`. Each invocation contains the parsed `args` and the working directory (`cwd`). The Vite plugin uses these to match `--mode` to the config file the command selects. Knip omits invocations after a shell directory change when it cannot determine their working directory.

### positional

`true` to use first positional argument as entry point, or a function that returns the positional arguments to use as entry points.

### resolve

List of arguments to resolve to dependency or entry file:

```javascript
{ resolve: ['plugin'] }
```

### resolveInputs

Function returning inputs from parsed arguments:

```javascript
(parsed: ParsedArgs) => parsed['flag'] ? [toDependency('package')] : []
```

### stopEarly

Set to `true` to stop parsing options at the first positional argument, like Node.js does with `node [options] script.js [arguments]`. The arguments after it belong to the script.

### string

Mark arguments as strings (prevents number conversion by minimist).

## Notes

- Source: https://knip.dev/writing-a-plugin/argument-parsing (knip@6.55.0 docs, retrieved 2026-12-10)
