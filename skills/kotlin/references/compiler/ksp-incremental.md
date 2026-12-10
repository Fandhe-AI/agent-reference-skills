---
source: https://kotlinlang.org/docs/ksp-incremental.html
---

# Incremental processing

KSP reprocesses a file only when one or more of its dependencies change. Enabled by default.

## Signature / Usage

Disable (troubleshooting, forcing a full rebuild) in `gradle.properties`:

```properties
ksp.incremental=false
```

Declare dependencies when generating output with `Dependencies`:

```kotlin
// A.kt
@Interesting
class A : B()

// B.kt
open class B

// Example1Processor.kt
class Example1Processor(private val codeGenerator: CodeGenerator) : SymbolProcessor {
    override fun process(resolver: Resolver): List<KSAnnotated> {
        val declA = resolver.getSymbolsWithAnnotation("Interesting")
            .firstOrNull() as? KSClassDeclaration
            // Returns early in later rounds, when no new annotated symbols are found
            ?: return emptyList()
        val declB = declA.superTypes.first().resolve().declaration
        // B.kt isn't required, because it can be deduced as a dependency by KSP
        val dependencies = Dependencies(aggregating = true, declA.containingFile!!)
        // outputForA.kt
        val outputName = "outputFor${declA.simpleName.asString()}"
        // outputForA depends on A.kt and B.kt
        val output = codeGenerator.createNewFile(dependencies, "com.example", outputName, "kt")
        output.write("// $declA : $declB\n".toByteArray())
        output.close()
        return emptyList()
    }
    // ...
}
```

Debug logging:

```properties
ksp.incremental.log=true
ksp.incremental.log.graph.origin=<fully-qualified-name>
```

CLI equivalent:

```bash
-incremental-log=true -incremental-log-graph-origin=<fully-qualified-name>
```

## Notes

- Source: https://kotlinlang.org/docs/ksp-incremental.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). Changed versus the previous pin 2f28ab9 / 2026-11-14: the official example now passes `codeGenerator`, returns `emptyList()` and uses `firstOrNull()` itself; aggregating outputs are affected by file removals too; the CLI option is `-incremental-log-graph-origin`; the DOT file name is documented.

- Dirty file: directly modified, or indirectly affected by other dirty files. Processors associate generated outputs with input sources (`CodeGenerator`); KSP uses this to find sources to reprocess.
- Root sources are files whose symbols come directly from `Resolver.getAllFiles()`, `Resolver.getSymbolsWithAnnotation()`, `Resolver.getClassDeclarationByName()`, or `Resolver.getDeclarationsFromPackage()`. Other symbols resolved from a root source are tracked automatically.
- Outputs are classified per output (not per processor): aggregating (can be affected by any source file change; any input change, including a file removal, rebuilds all aggregating outputs, e.g. collecting all symbols with an annotation) and isolating (depend only on specified sources, e.g. a class generated to implement a specific interface).
- Dirtiness propagates by resolution tracing (processors can only move between files by resolving types, explicit or implicit) and by shared outputs (files contributing to the same output form an equivalence class); KSP applies both rules repeatedly until no new dirty files appear.
- Rules: a changed input is always reprocessed; if it is associated with an output, all other inputs of that output are reprocessed (repeatedly until no new dirty file); an unchanged input not associated with any aggregating output isn't reprocessed. Example: when `sourceA` changes, aggregating `outputB` reprocesses both `sourceA` and `sourceB`, isolating `outputB` only `sourceA`; if `sourceA` is removed, an aggregating `outputB` reprocesses `sourceB`, an isolating one needs no reprocessing; removing `sourceB` needs no reprocessing in either case.
- Reporting bugs: enable `ksp.incremental.log=true`, run a clean successful build, copy `build/kspCaches/<source set>/logs/kspDirtySet.log` and `kspSourceToOutputs.log`, modify a source to trigger the issue, rebuild, and attach both sets of logs to a GitHub issue. To visualize the symbol dependency graph, set `ksp.incremental.log.graph.origin` to a fully qualified name; KSP writes the Graphviz DOT file `kspLookupGraphOrigin.dot` to the same `logs` directory.

## Related

- [ksp-multi-round](./ksp-multi-round.md)
- [ksp-overview](./ksp-overview.md)
