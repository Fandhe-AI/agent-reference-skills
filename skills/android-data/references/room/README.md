# room

| Name | Description | Path |
|------|-------------|------|
| Async DAO Queries (Flow / suspend / LiveData) | Room disallows database access on the main thread; DAO methods return asynchronous types depending on the query kind and framework. | [async-queries.md](./async-queries.md) |
| RoomDatabase.Callback / setDriver(SQLiteDriver) | `RoomDatabase.Callback` hooks into database creation/open/destructive-migration lifecycle events; `RoomDatabase.Builder.setDriver()` configures the `SQLiteDriver` (e.g. `BundledSQLiteDriver`, `AndroidSQLiteDriver`) that Room uses to access SQLite. In Room 3.0, `setDriver()` is optional on Android (the default is `AndroidSQLiteDriver`) and required on other targets. | [callback-driver.md](./callback-driver.md) |
| @ColumnInfo | Customizes the column name and other column-specific settings for a field within an `@Entity`. | [column-info.md](./column-info.md) |
| @Dao | Marks an interface or abstract class as a Data Access Object, providing methods to query, insert, update, and delete data. | [dao.md](./dao.md) |
| @Database | Marks an abstract class extending `RoomDatabase` as the main access point to the persisted database, holding the entities and exposing DAOs. | [database.md](./database.md) |
| @Delete | Defines a DAO method that deletes rows matching the given entities. | [delete.md](./delete.md) |
| @Embedded | Decomposes the fields of another class directly into the columns of the enclosing table, without creating a relationship. | [embedded.md](./embedded.md) |
| @Entity | Marks a class as a Room entity, representing a table in the database. | [entity.md](./entity.md) |
| @ForeignKey | Declares a foreign key constraint from an `@Entity` to another `@Entity`, via the `foreignKeys` parameter of `@Entity`. SQLite enforces the relationship at write time, unlike `@Relation` which only resolves reads. | [foreign-key.md](./foreign-key.md) |
| @Fts4 / @Fts5 / @DatabaseView | `@Fts3`, `@Fts4`, or `@Fts5` backs an entity with a SQLite full-text-search virtual table; `@DatabaseView` backs a class with a read-only SQL view. | [fts-database-view.md](./fts-database-view.md) |
| @Ignore | Excludes a specific field (or, via `@Entity(ignoredColumns = [...])`, an inherited field) from being persisted. | [ignore.md](./ignore.md) |
| @Insert | Defines a DAO method that inserts its parameters into the database. | [insert.md](./insert.md) |
| Migration / Automated Migration Annotations | Handles Room database schema changes across versions, either manually with a `Migration` object or automatically via `@AutoMigration`. | [migration.md](./migration.md) |
| @PrimaryKey | Designates a field as the primary key that uniquely identifies each row of an `@Entity`. | [primary-key.md](./primary-key.md) |
| Prepopulate a Room database (createFromAsset / createFromFile) | Prepopulate a Room database at initialization from a prepackaged database file, either from the app's `assets/` directory (`createFromAsset`) or from the device file system (`createFromFile`). | [prepopulate.md](./prepopulate.md) |
| @Query | Writes a custom SQL statement and exposes it as a DAO method. The SQL is validated at compile time. | [query.md](./query.md) |
| @Relation | Defines a one-to-one, one-to-many, or (combined with `@Junction`) many-to-many relationship, resolved by Room through separate queries rather than object references. | [relation.md](./relation.md) |
| Room.databaseBuilder / RoomDatabase.Builder | Creates the singleton instance of a `@Database`-annotated class, configured via a chain of `RoomDatabase.Builder` calls. | [room-database-builder.md](./room-database-builder.md) |
| Migrating to Room 3.0 (androidx.room3) | Room 3.0 moves to a new `androidx.room3` package/artifact group, mandates KSP, and replaces the `SupportSQLiteDatabase` migration/callback APIs with `SQLiteConnection`-based ones; `room3-sqlite-wrapper` bridges old call sites during the transition. | [room3-migration.md](./room3-migration.md) |
| Testing Room Databases | Room databases are tested with JUnit tests running on an Android device, typically against an in-memory database instance. | [testing.md](./testing.md) |
| @Transaction | Ensures a DAO method that requires Room to run multiple queries executes atomically. | [transaction.md](./transaction.md) |
| @ColumnTypeConverter / @ColumnTypeConverters | `@ColumnTypeConverter` marks a function that converts a custom type to/from a type Room can persist; `@ColumnTypeConverters` registers converter classes with Room. | [type-converter.md](./type-converter.md) |
| @Update | Defines a DAO method that updates rows matching the given entities. | [update.md](./update.md) |
| @Upsert | Shortcut annotation that inserts an entity when there is no matching row, or updates it if a row already exists with the same primary key. | [upsert.md](./upsert.md) |
