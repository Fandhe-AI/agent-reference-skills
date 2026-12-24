# @commitlint/lint

Lint a commit message against rules.

> https://commitlint.js.org/api/lint

## Install

```sh
npm install --save @commitlint/lint
```

## Types

Adapted (not in the official docs): `parser` / `Parser` are added from `@commitlint/types`.

```typescript
type RuleLevel = 0 | 1 | 2;

type RuleCondition = 'always' | 'never';

type RuleOption = any;

type PrimitiveRule = [RuleLevel, RuleCondition, RuleOption?];

type AsyncRule = Promise<PrimitiveRule>;

type FunctionRule = () => PrimitiveRule;

type AsyncFunctionRule = () => Promise<PrimitiveRule>;

type Rule = PrimitiveRule | FunctionRule | AsyncFunctionRule;

type Problem = {
  level: number;
  valid: boolean;
  name: string;
  message: string;
};

type Report = {
  valid: boolean;
  errors: Problem[];
  warnings: Problem[];
};

type Parser = (message: string, options: ParserOptions) => Omit<Commit, "raw">;

type RuleOutcome = [boolean, string?];
type RuleImplementation = (parsed: any, when?: RuleCondition, value?: any) => RuleOutcome | Promise<RuleOutcome>;

type Options = {
  parserOpts?: any;
  plugins?: {[pluginName: string]: {rules: {[ruleName: string]: RuleImplementation}}};
  ignores?: ((commit: string) => boolean)[];
  defaultIgnores?: boolean;
  /** A custom parser function, used instead of the default conventional-commits-parser */
  parser?: Parser;
};
```

## Function signature

```typescript
lint(message: string, rules: {[ruleName: string]: Rule}, opts?: Options) => Promise<Report>;
```

## Import

```javascript
import lint from "@commitlint/lint";
```

## Examples

### Basic call

```javascript
const report = await lint("foo: bar");
console.log(report);
// => { valid: true, errors: [], warnings: [] }
```

### Rule check (valid)

```javascript
const report = await lint("foo: bar", { "type-enum": [1, "always", ["foo"]] });
console.log(report);
// => { valid: true, errors: [], warnings: [] }
```

### Rule check (invalid)

Adapted (not in the official docs): the result shows `valid: true` as the implementation returns it, and the message is filled in.

```javascript
const report = await lint("foo: bar", { "type-enum": [1, "always", ["bar"]] });
console.log(report);
// => { valid: true, errors: [], warnings: [{ level: 1, valid: false, name: 'type-enum', message: 'type must be one of [bar]' }] }
```

### Custom parser options

```javascript
const opts = {
  parserOpts: {
    headerPattern: /^(\w*)-(\w*)/,
    headerCorrespondence: ["type", "scope"],
  },
};

const report = await lint(
  "foo-bar",
  { "type-enum": [2, "always", ["foo"]] },
  opts,
);
```

### Using with config loading

`lint` knows only the built-in rules. Pass the loaded `plugins` too, or `lint` throws `Found rules without implementation` for rules that come from plugins. Pass `ignores` and `defaultIgnores` so ignored commits (merges, reverts, your own matchers) are skipped, like the CLI does.

```javascript
import load from "@commitlint/load";
import lint from "@commitlint/lint";

const CONFIG = {
  extends: ["@commitlint/config-conventional"],
};

const config = await load(CONFIG);
const report = await lint("foo: bar", config.rules, {
  parserOpts: config.parserPreset?.parserOpts,
  plugins: config.plugins,
  ignores: config.ignores,
  defaultIgnores: config.defaultIgnores,
});
```

### Linting Git history

```javascript
import lint from "@commitlint/lint";
import read from "@commitlint/read";

const RULES = {
  "type-enum": [2, "always", ["foo"]],
};

const commits = await read({ to: "HEAD", from: "HEAD~2" });
console.info(await Promise.all(commits.map((commit) => lint(commit, RULES))));
```

### Checking the latest commit

```javascript
import load from "@commitlint/load";
import read from "@commitlint/read";
import lint from "@commitlint/lint";

const config = await load();
const [commit] = await read({ from: "HEAD~1" });

const report = await lint(commit, config.rules, {
  parserOpts: config.parserPreset?.parserOpts,
  plugins: config.plugins,
  ignores: config.ignores,
  defaultIgnores: config.defaultIgnores,
});

console.log(JSON.stringify(report.valid));
```

## Notes

- The `parser` option was added in v21.1.0 (`feat(lint): allow for custom commit parser function`, #4829). It is not in docs/api/lint.md at v21.3.0 either; sources are `@commitlint/types/src/lint.ts` and `parse.ts` at the same tag
- `Commit` / `ParserOptions` are types from `conventional-commits-parser`
- Source: https://commitlint.js.org/api/lint (docs of v21.3.0, retrieved 2026-12-24)
- Source inconsistency: the docs `Options` block types `plugins` with an inline `RuleImplementation`; `@commitlint/types/src/lint.ts` at v21.3.0 declares `LintOptions.plugins?: PluginRecords` (`Record<string, { rules: Record<string, Rule | AsyncRule | SyncRule> }>`) and also `helpUrl?: string`. `RuleImplementation` is a docs-only alias (the package types are `Rule` / `SyncRule` / `AsyncRule`); `RuleOutcome` and `RuleCondition` are defined in this page's type block.
- Source inconsistency: `docs/api/lint.md` shows `valid: false` for a report that has only warnings, but `@commitlint/lint/src/lint.ts` computes `valid` as `errors.length === 0`, so it is `true`.
