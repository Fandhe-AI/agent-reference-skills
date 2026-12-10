---
source: https://kotlinlang.org/docs/ksp-command-line.html
---

# KSP

Commands and related options for running Kotlin Symbol Processing (KSP 2.3.15) from the command line. KSP is normally used through the Gradle plugin; the CLI is for other build-system integrations, processor development, testing, and debugging.

## Basic invocation

```sh
java -cp <classpath> <mainclass> <options> <processor>
```

`<classpath>` is the KSP runtime JARs and dependencies, `<mainclass>` is the platform-specific entry point, and `<processor>` is the path to the processor JAR.

## Specify the entry point (JVM / Android)

```sh
java -cp <classpath> com.google.devtools.ksp.cmdline.KSPJvmMain <options> <processor>
```

Entry points: `KSPJvmMain` (Kotlin/JVM and Android), `KSPJsMain` (Kotlin/JS), `KSPNativeMain` (Kotlin/Native), `KSPCommonMain` (common compilation for Multiplatform). Specify the fully qualified name.

## JVM target example

```sh
java -cp \
symbol-processing-aa-2.3.15.jar:\
symbol-processing-common-deps-2.3.15.jar:\
symbol-processing-api-2.3.15.jar:\
kotlin-stdlib-2.5.0.jar:\
kotlinx-coroutines-core-jvm-1.11.0.jar \
com.google.devtools.ksp.cmdline.KSPJvmMain \
-language-version=2.5 \
-api-version=2.5 \
-jvm-target=11 \
-module-name=main \
-source-roots=project_dir/src/kotlin/main \
-project-base-dir=project_dir/ \
-output-base-dir=project_dir/build/ \
-caches-dir=project_dir/build/caches/ \
-class-output-dir=project_dir/build/out/main/classes \
-kotlin-output-dir=project_dir/build/out/main/kotlin/ \
-java-output-dir=project_dir/build/out/main/java/ \
-resource-output-dir=project_dir/build/out/main/res/ \
path/to/processor.jar
```

The example is verbatim from the official page with the version macros expanded (kspVersion 2.3.15, kotlinVersion 2.5.0, coroutinesVersion 1.11.0, languageVersion / apiVersion 2.5), consistent with the dependency list on the same page. Get `artifacts.zip` from https://github.com/google/ksp/releases/tag/2.3.15. Source: https://kotlinlang.org/docs/ksp-command-line.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10).

## Show available options

```sh
java -cp <classpath> <mainclass> -h
```

## Set the log level

```sh
java -Dksp.logging=debug -cp <classpath> <mainclass> <options> <processor>
```

`-Dksp.logging` is a JVM system property. Values: `error`, `warn` (`warning`), `info`, `debug`; the default is `warn`. Passing the system property on the `java` command line is a form assembled from the official page's wording ("`-Dksp.logging` JVM system property").

## Check KSP Gradle dependency configuration names (Multiplatform)

```sh
./gradlew :<your-module-name>:dependencies | grep ksp
```

KSP configuration names are derived from the Kotlin Multiplatform source sets. Source: https://kotlinlang.org/docs/ksp-multiplatform.html

## Graph output of the incremental processing log (CLI)

```sh
-incremental-log=true -incremental-log-graph-origin=<fully-qualified-name>
```

Option fragment to add when using KSP from the CLI. KSP writes the graph to `kspLookupGraphOrigin.dot` in the `logs` directory. The official page (kotlin-web-site `d37bdfc`) now also writes `-incremental-log-graph-origin`; the previous pin used `-incremental-log.graph.origin`, which the KSP 2.3.10 CLI parser (`incrementalLogGraphOrigin` to `camelToOptionName` in KSPConfig.kt) does not accept. In Gradle, use `ksp.incremental.log=true` and `ksp.incremental.log.graph.origin=<fully-qualified-name>`. Source: https://kotlinlang.org/docs/ksp-incremental.html
