---
source: https://kotlinlang.org/docs/maven-set-dependencies.html
---

# Set repositories and dependencies in a Maven project

Configure extra repositories beyond Maven Central and declare Kotlin standard library, test, and kotlinx dependencies, optionally managed by the Kotlin BOM.

## Signature / Usage

Declare a custom repository:

```xml
<repositories>
    <repository>
        <id>spring-repo</id>
        <url>https://repo.spring.io/release</url>
    </repository>
</repositories>
```

Add a dependency:

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-serialization-json</artifactId>
        <version>1.13.0</version>
    </dependency>
</dependencies>
```

### Standard library

Add it manually or let the `<extensions>` option add `kotlin-stdlib` automatically if missing (an already declared `kotlin-stdlib` is not overwritten).

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-stdlib</artifactId>
        <!-- Uses kotlin.version specified in <properties/>: -->
        <version>${kotlin.version}</version>
    </dependency>
</dependencies>
```

Opt out of the automatic addition (this also disables registration of source root paths; other `<extensions>` features are unaffected):

```xml
<project>
    <properties>
        <kotlin.smart.defaults.enabled>false</kotlin.smart.defaults.enabled>
    </properties>
</project>
```

Older targets: for JDK 7 or 8 with Kotlin older than 1.8 use `kotlin-stdlib-jdk7` / `kotlin-stdlib-jdk8`; older than 1.2 use `kotlin-stdlib-jre7` / `kotlin-stdlib-jre8`.

### Test libraries and reflection

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-reflect</artifactId>
        <version>${kotlin.version}</version>
    </dependency>
    <dependency>
        <groupId>org.jetbrains.kotlin</groupId>
        <artifactId>kotlin-test-junit5</artifactId>
        <version>${kotlin.version}</version>
        <scope>test</scope>
    </dependency>
</dependencies>
```

### kotlinx libraries

Use the base artifact name or the name with a `-jvm` suffix (check the library README on klibs.io):

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-coroutines-core</artifactId>
        <version>1.11.0</version>
    </dependency>
</dependencies>
```

```xml
<dependencies>
    <dependency>
        <groupId>org.jetbrains.kotlinx</groupId>
        <artifactId>kotlinx-datetime-jvm</artifactId>
        <version>0.9.0</version>
    </dependency>
</dependencies>
```

### Manage dependencies with a BOM

`kotlin-bom` specifies the versions of Kotlin libraries (`kotlin-stdlib`, `kotlin-reflect`, `kotlin-test`) for one Kotlin release, so transitive Kotlin artifacts resolve to the same version.

```xml
<dependencyManagement>
    <dependencies>
        <dependency>
            <groupId>org.jetbrains.kotlin</groupId>
            <artifactId>kotlin-bom</artifactId>
            <version>2.5.0</version>
            <type>pom</type>
            <scope>import</scope>
        </dependency>
    </dependencies>
</dependencyManagement>
```

- After importing, declare Kotlin dependencies without `<version>`.
- Importing a BOM adds no dependencies by itself; it only controls versions of declared and transitive dependencies.
- An explicit `<version>` overrides the BOM version.

## Notes

- The official page (kotlin-web-site 0b10373) omits `<version>` for `kotlin-test-junit5`; without `dependencyManagement` (for example the `kotlin-bom` import below) Maven rejects a dependency with no version, so this page adds `${kotlin.version}`.
- `mavenLocal()` in a Gradle project can cause problems when switching between Gradle and Maven; see [gradle-configure-project.md](./gradle-configure-project.md) (Declare repositories).
- Source: https://kotlinlang.org/docs/maven-set-dependencies.html (`JetBrains/kotlin-web-site` commit `a0c743f34a7408bb00adfbd40f390d728e17ba93`, retrieved 2026-12-23). The page source is unchanged since `d37bdfc`; the rendered version values were re-checked against `docs/v.list` (Kotlin 2.5.0, serialization 1.13.0, coroutines 1.11.0, kotlinx-datetime 0.9.0).

## Related

- [Maven](./maven.md)
- [Configure a Maven project](./maven-configure-project.md)
- [Configure Kotlin compiler for Maven](./maven-kotlin-compiler.md)
