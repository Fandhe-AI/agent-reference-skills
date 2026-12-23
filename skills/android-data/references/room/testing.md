# Testing Room Databases

Room databases are tested with JUnit tests running on an Android device, typically against an in-memory database instance.

## Signature / Usage

```kotlin
import kotlinx.coroutines.test.runTest

@RunWith(AndroidJUnit4::class)
class SimpleEntityReadWriteTest {
    private lateinit var userDao: UserDao
    private lateinit var db: TestDatabase

    @Before
    fun createDb() {
        val context = ApplicationProvider.getApplicationContext<Context>()
        db = Room.inMemoryDatabaseBuilder<TestDatabase>(context)
                .setDriver(BundledSQLiteDriver())
                .build()
        userDao = db.userDao()
    }

    @After
    fun closeDb() {
        db.close()
    }

    @Test
    fun writeUserAndReadInList() = runTest {
        val user = User(3, "george")
        userDao.insert(user)
        val byName = userDao.findUsersByName("george")
        assertEquals(byName.single(), user)
    }
}
```

Migration test (Room 3.0, `androidx.room3.testing.MigrationTestHelper`):

```kotlin
@RunWith(AndroidJUnit4::class)
class MigrationTest {
    private val TEST_DB = "migration-test"

    private val instrumentation = InstrumentationRegistry.getInstrumentation()

    @get:Rule
    val helper = MigrationTestHelper(
        instrumentation = instrumentation,
        databaseClass = MigrationDb::class,
        driver = AndroidSQLiteDriver(),
        file = instrumentation.targetContext.getDatabasePath(TEST_DB),
    )

    @Test
    fun migrate1To2() = runTest {
        val connection = helper.createDatabase(1)
        // Database has schema version 1. Insert some data using SQL queries.
        // You can't use DAO classes because they expect the latest schema.
        connection.execSQL("INSERT INTO User (id, name) VALUES (1, 'John Doe')")
        connection.close()

        // Re-open the database with version 2 and provide MIGRATION_1_2
        val migratedConnection = helper.runMigrationsAndValidate(2, listOf(MIGRATION_1_2))

        // MigrationTestHelper automatically verifies the schema changes,
        // but you need to validate that the data was migrated properly.
        val hasData = migratedConnection.prepare("SELECT COUNT(*) FROM User").use {
          it.step()
          it.getLong(0) > 0
        }
        assertTrue("Expected data was not migrated", hasData)
        migratedConnection.close()
    }
}
```

## Notes

- Distinct from the same-named page in the `android-background-work` skill's `workmanager` category, which covers testing `Worker`/`ListenableWorker` business logic, not Room database testing.
- This is the Android Room persistence library (Kotlin, `androidx.room3`, Room 3.0+) — distinct from the same-named concept in other skills.
- Room 3.0 changed `MigrationTestHelper` to a `SQLiteConnection`-based API (`androidx.room3:room3-testing`, package `androidx.room3.testing`): `createDatabase()` / `runMigrationsAndValidate()` return `SQLiteConnection` instances (rather than the Room 2.x `SupportSQLiteDatabase`), and the helper takes a `driver: SQLiteDriver` and `file: File` instead of an `OpenHelperFactory`. All `Migration`/DAO calls in tests run inside `suspend` functions (`runTest { ... }`). See the [Room 2.x → 3.0 migration guide](https://developer.android.com/training/data-storage/room/migration-2-to-3).
- Room 3.0 also added `SQLiteDriver`-based, `Context`-free overloads of `Room.databaseBuilder` / `Room.inMemoryDatabaseBuilder`, enabling JVM host-machine tests (via `BundledSQLiteDriver`) without an emulator; on-device `AndroidJUnit4` tests remain the default recommendation since SQLite versions may still differ between platforms when not using `BundledSQLiteDriver`.
- `Room.inMemoryDatabaseBuilder` gives more hermetic tests; in-memory databases don't support `createFromAsset()`/`createFromFile()` prepopulation.
- Migration tests use `MigrationTestHelper` combined with exported schema JSON files (`room3 { schemaDirectory(...) }` via the Room Gradle plugin).
- DAOs can be mocked directly in unit tests without instantiating a full database.
- Android Studio's Database Inspector (4.1+) supports live querying/editing of a running app's Room database.
- Source: https://developer.android.com/training/data-storage/room/testing-db (retrieved 2026-12-23)
- Source: https://developer.android.com/training/data-storage/room/migrating-db-versions (retrieved 2026-12-23)

## Related

- [Room.databaseBuilder / RoomDatabase.Builder](./room-database-builder.md)
- [Migration](./migration.md)
- [Migrating to Room 3.0 (androidx.room3)](./room3-migration.md)
