# @ColumnTypeConverter / @ColumnTypeConverters

`@ColumnTypeConverter` marks a function that converts a custom type to/from a type Room can persist; `@ColumnTypeConverters` registers converter classes with Room.

## Signature / Usage

```kotlin
object Converters {
    @ColumnTypeConverter
    fun fromTimestamp(value: Long?): Date? {
        return value?.let { Date(it) }
    }

    @ColumnTypeConverter
    fun dateToTimestamp(date: Date?): Long? {
        return date?.time
    }
}
```

```kotlin
@Database(entities = [User::class], version = 1)
@ColumnTypeConverters(Converters::class)
abstract class AppDatabase : RoomDatabase() {
    abstract fun userDao(): UserDao
}
```

Converter that needs app-provided initialization:

```kotlin
@ProvidedColumnTypeConverter
class ExampleConverter {
    @ColumnTypeConverter
    fun stringToExample(string: String?): ExampleType? {
        return string?.let { ExampleType() }
    }

    @ColumnTypeConverter
    fun exampleToString(example: ExampleType?): String? {
        return example?.toString()
    }
}
```

```kotlin
val db = Room.databaseBuilder<MyDatabase>(applicationContext, "database-name")
    .addColumnTypeConverter(exampleConverterInstance)
    .build()
```

## Options / Props

| Name | Type | Default | Description |
|------|------|---------|-------------|
| `@ColumnTypeConverters` value | `KClass[]` | — | Converter classes to register; on `@Database` the converters apply everywhere; on `@Entity` or `@Dao` they are scoped. |

## Notes

- Room doesn't allow direct object references between entities; type converters let a custom type be stored in a single column instead.
- Room 2.3+ ships a default converter for enums; a custom converter takes precedence if defined.
- For converters needing constructor injection, annotate the class `@ProvidedColumnTypeConverter`, declare it in `@ColumnTypeConverters`, and pass an instance with `RoomDatabase.Builder.addColumnTypeConverter(instance)`.
- Renamed in Room 3.0: `@TypeConverter` → `@ColumnTypeConverter`, `@TypeConverters` → `@ColumnTypeConverters`, `@ProvidedTypeConverter` → `@ProvidedColumnTypeConverter`, `addTypeConverter()` → `addColumnTypeConverter()`.
- Source: https://developer.android.com/training/data-storage/room/referencing-data (retrieved 2026-12-23)
- Source: https://developer.android.com/training/data-storage/room/migration-2-to-3 (retrieved 2026-12-23)

## Related

- [Database](./database.md)
- [Room.databaseBuilder / RoomDatabase.Builder](./room-database-builder.md)
