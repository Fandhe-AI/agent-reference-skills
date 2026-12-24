---
source: https://docs.cloud.google.com/spanner/docs/user-defined-functions
---

# User-defined SQL functions (SQL UDFs)

A SQL UDF is a schema object that wraps a SQL expression in a custom scalar function, created with `CREATE FUNCTION` in both the GoogleSQL and PostgreSQL dialects. It accepts zero or more parameters and returns one value; Spanner supports only scalar UDFs. For functions written in other languages see [remote-functions.md](./remote-functions.md).

## Signature / Usage

### Syntax (GoogleSQL)

```googlesql
CREATE [OR REPLACE] FUNCTION function_name ( [ function_parameter [, ...] ] )
  [ RETURNS data_type ]
  [ SQL SECURITY INVOKER ]
  AS ( function_body )

function_parameter:
  parameter_name data_type [ DEFAULT default_value ]
```

### Syntax (PostgreSQL)

```sql
CREATE [OR REPLACE] FUNCTION function_name ( [ function_parameter [, ...] ] )
  RETURNS data_type
  [ { IMMUTABLE | STABLE | VOLATILE } ]
  [ SECURITY INVOKER ]
  RETURN function_body

function_parameter:
  [parameter_name] data_type [ DEFAULT default_value ]
```

### Create and call a UDF

GoogleSQL:

```googlesql
CREATE FUNCTION hr.calculate_bonus(salary INT64, bonus_percent FLOAT64) RETURNS INT64 AS (
  CAST(salary * bonus_percent / 100 AS INT64)
);
```

```googlesql
SELECT hr.calculate_bonus(base_salary, 10.0) FROM Employees WHERE department = 'Sales';
```

PostgreSQL:

Corrected from the official docs: `AS` before `RETURN` is removed.

```sql
CREATE FUNCTION hr.calculate_bonus(salary BIGINT, bonus_percent DECIMAL) RETURNS BIGINT RETURN (
  SELECT (salary * bonus_percent / 100::BIGINT)::BIGINT
);
```

```sql
SELECT hr.calculate_bonus(e.base_salary, 10.0) FROM Employees e WHERE e.department = 'Sales';
```

### Drop a UDF

```sql
DROP FUNCTION [IF EXISTS] function_name
```

## Options / Props

### Clauses

| Clause | Dialect | Behavior |
|--------|---------|----------|
| `OR REPLACE` | Both | Replaces a function with the same name if it exists |
| `DEFAULT default_value` | Both | Used when the caller omits the argument; all following parameters need defaults too. GoogleSQL: a literal or `NULL`. PostgreSQL: a constant expression |
| `RETURNS data_type` | GoogleSQL: optional (inferred from the body). PostgreSQL: required | Return type |
| `IMMUTABLE` \| `STABLE` \| `VOLATILE` | PostgreSQL | Determinism of the function |
| `SQL SECURITY INVOKER` / `SECURITY INVOKER` | GoogleSQL / PostgreSQL | Only invoker rights are supported (the default); no definer rights |

### Changing a UDF that has dependents

| Dependent | What you can change |
|-----------|---------------------|
| Logical generated columns, `STORED VOLATILE` generated columns | The UDF, if dependent columns stay valid: same return type and parameter signature, and it can't become volatile |
| `STORED` generated columns | Not the logic (values are stored). Replacing it with an identical definition is allowed, so re-running `CREATE OR REPLACE FUNCTION` doesn't fail |
| Check constraints | Nothing |
| Default values | Only the body, with the same signature and properties |
| Views, other SQL UDFs | The UDF |

You can't drop a UDF that another UDF, view, column expression or task depends on, and there is no cascading delete. A change stream can't reference a UDF, and a UDF can't reference a change stream.

### Limitations

| Area | Not supported |
|------|---------------|
| Both dialects | Overloading; recursion; languages other than SQL; aggregate functions; `TABLE` / `ANY TABLE` parameters; multi-statement bodies; DDL or DML in the body; dependencies on tables and views (see Notes); UDFs in the default (unnamed) schema |
| GoogleSQL | `TEMPORARY`, `TEMP`, `PRIVATE`, `PUBLIC`; `ANY TYPE` parameters; `PENDING_COMMIT_TIMESTAMP()` in the body or as an argument |
| PostgreSQL | `ANY TYPE` parameters; calling a UDF without its schema-qualified name |

## Notes

- Create UDFs in a named schema and call them by the qualified name (`hr.calculate_bonus`).
- UDFs can be used in generated columns, check constraints and default values when the body has no scans or subqueries, the return type isn't `TOKENLIST`, and the function's properties fit the column type (`STORED` generated columns and check constraints need a deterministic value). Spanner supports vectorized execution of SQL UDFs.
- Spanner uses strict name resolution for `CREATE FUNCTION`: qualify schema object names in the body so that each identifies a single object.
- PostgreSQL: metadata is in `information_schema.routines` / `parameters`, including `ROUTINES.SPANNER_DETERMINISM`.
- Source inconsistency: for PostgreSQL volatility, the guide says that if you don't specify it "Spanner determines it internally" (https://docs.cloud.google.com/spanner/docs/create-manage-user-defined-functions); the DDL reference says it "defaults to `VOLATILE`" and to declare the function `IMMUTABLE` for use in a `STORED` generated column or a check constraint (https://docs.cloud.google.com/spanner/docs/reference/postgresql/data-definition-language#create_function). Declaring `IMMUTABLE` explicitly satisfies both.
- Source inconsistency: the overview says UDFs don't support dependencies on tables and views (https://docs.cloud.google.com/spanner/docs/user-defined-functions); the GoogleSQL DDL reference says `SQL SECURITY INVOKER` is "Required for SQL functions whose body reads from tables or views" (https://docs.cloud.google.com/spanner/docs/reference/standard-sql/data-definition-language#create_function), and the guide allows a select statement as a PostgreSQL body.
- Source inconsistency: the PostgreSQL syntax block marks `parameter_name` as optional, while the same guide says "Spanner requires this parameter for consistency with GoogleSQL, unlike standard PostgreSQL, which allows positional arguments for unnamed parameters". Always name the parameters.
- Source inconsistency: for PostgreSQL `DEFAULT` values, the guide requires "a constant expression", while the DDL reference (https://docs.cloud.google.com/spanner/docs/reference/postgresql/data-definition-language#create_function) says the value "Must be a literal, optionally with a single cast".
- Corrected from the official docs: the guide's PostgreSQL example (https://docs.cloud.google.com/spanner/docs/create-manage-user-defined-functions) writes `AS RETURN (...)`. Its own syntax block has only `RETURN function_body`, and the PostgreSQL DDL reference says "You must define the body using `RETURN function_body`; `AS` isn't supported for SQL functions", so `AS` is removed here. The example was not run.
- SQL UDF support for both dialects is in the December 09, 2026 release note (https://docs.cloud.google.com/spanner/docs/release-notes).
- Source: https://docs.cloud.google.com/spanner/docs/user-defined-functions (rendered HTML, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/spanner/docs/create-manage-user-defined-functions (rendered HTML, retrieved 2026-12-24; CC BY 4.0, code samples Apache 2.0)
- Source: https://docs.cloud.google.com/spanner/docs/reference/standard-sql/data-definition-language#create_function (retrieved 2026-12-24; `SQL SECURITY INVOKER`)
- Source: https://docs.cloud.google.com/spanner/docs/reference/postgresql/data-definition-language#create_function (retrieved 2026-12-24; volatility, `DEFAULT` and `AS`)

## Related

- [remote-functions.md](./remote-functions.md)
- [schema-updates.md](./schema-updates.md)
