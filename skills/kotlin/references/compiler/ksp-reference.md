---
source: https://kotlinlang.org/docs/ksp-reference.html
---

# Java annotation processing to KSP reference

Mapping of Java annotation processing API elements (`javax.lang.model`) to the closest KSP facilities.

## Signature / Usage

```kotlin
// TypeElement.getInterfaces: resolves each supertype to check whether it's an interface
ksClassDeclaration.superTypes
    .map { it.resolve() }
    .filter { (it.declaration as? KSClassDeclaration)?.classKind == ClassKind.INTERFACE }

// TypeElement.getSuperclass: resolves each supertype to find the superclass
ksClassDeclaration.superTypes
    .map { it.resolve() }
    .firstOrNull { (it.declaration as? KSClassDeclaration)?.classKind == ClassKind.CLASS }

// Elements.isDeprecated
ksDeclaration.annotations.any {
    it.annotationType.resolve().declaration.qualifiedName?.asString() == Deprecated::class.qualifiedName
}
```

## Options / Props

Program elements:

| Java | Closest facility in KSP | Notes |
| --- | --- | --- |
| `AnnotationMirror` | `KSAnnotation` | |
| `AnnotationValue` | `KSValueArgument` | |
| `Element` | `KSDeclaration` / `KSDeclarationContainer` | |
| `ExecutableElement` | `KSFunctionDeclaration` | |
| `PackageElement` | `KSFile` | KSP doesn't model packages as program elements |
| `Parameterizable` | `KSDeclaration` | |
| `QualifiedNameable` | `KSDeclaration` | |
| `TypeElement` | `KSClassDeclaration` | |
| `TypeParameterElement` | `KSTypeParameter` | |
| `VariableElement` | `KSValueParameter` / `KSPropertyDeclaration` | |

Types (KSP represents unresolved types as `KSTypeReference` and requires explicit type resolution; call `KSTypeReference.resolve()` when you need the underlying `KSType`, for example to inspect its declaration or nullability, see ksp-kotlin-model):

| Java | Closest facility in KSP | Notes |
| --- | --- | --- |
| `ArrayType` | `KSBuiltIns.arrayType` | Covers only `Array<T>`. Primitive arrays map to dedicated classes, for example, `int[]` maps to `IntArray` |
| `DeclaredType` | `KSType` / `KSClassifierReference` | |
| `ErrorType` | `KSType.isError` | |
| `ExecutableType` | `KSType` / `KSCallableReference` | |
| `IntersectionType` | `KSType` / `KSTypeParameter` | |
| `NoType` | `KSBuiltIns.unitType` | Kotlin uses `Unit` instead of `void`. Other `NoType` kinds have no equivalent in KSP |
| `NullType` | | N/A in KSP |
| `PrimitiveType` | `KSBuiltIns` | Kotlin built-in types can be boxed on the JVM |
| `ReferenceType` | `KSTypeReference` | |
| `TypeMirror` | `KSType` | |
| `TypeVariable` | `KSTypeParameter` | |
| `UnionType` | N/A | Kotlin has only one type per catch block. `UnionType` isn't observable even by Java annotation processors |
| `WildcardType` | `KSType` / `KSTypeArgument` | |

Miscellaneous (also unmapped, no KSP equivalent: `AnnotationValueVisitor`, `TypeVisitor`, `SimpleTypeVisitor`, `TypeKindVisitor`):

| Java | Closest facility in KSP | Notes |
| --- | --- | --- |
| `Name` | `KSName` | |
| `ElementKind` | `ClassKind` / `FunctionKind` | |
| `Modifier` | `Modifier` | |
| `NestingKind` | `ClassKind` / `FunctionKind` | |
| `ElementVisitor` | `KSVisitor` | |
| `AnnotatedConstruct` | `KSAnnotated` | |
| `TypeKind` | `KSBuiltIns` | Use `KSBuiltIns` for built-in types. For declared types, inspect the `KSClassDeclaration` |
| `ElementFilter` | `Collection.filterIsInstance()` | |
| `ElementKindVisitor` | `KSVisitor` | |
| `ElementScanner` | `KSTopDownVisitor` | |
| `SimpleAnnotationValueVisitor` | | Not needed in KSP |
| `SimpleElementVisitor` | `KSVisitor` | |
| `Types` | `Resolver` / `utils` | Some of the `utils` are also integrated into symbol interfaces |
| `Elements` | `Resolver` / `utils` | |

Details (Java member to KSP equivalent). Some listed KSP functions (`getAnnotationsByType()`, `getJvmCheckedException()`, `mapToJvmSignature()`, `getDeclarationsFromPackage()`) are experimental and need `@OptIn(KspExperimental::class)`:

| Java | KSP equivalent |
| --- | --- |
| `AnnotationMirror.getAnnotationType` / `getElementValues` | `ksAnnotation.annotationType` / `ksAnnotation.arguments` |
| `AnnotationValue.getValue` | `ksValueArgument.value` |
| `Element.asType` | `ksClassDeclaration.asType(...)` for `KSClassDeclaration` only; type arguments need to be supplied |
| `Element.getAnnotation` | `ksAnnotated.getAnnotationsByType(Foo::class)` / `ksAnnotated.isAnnotationPresent(Foo::class)` (`@KspExperimental`) |
| `Element.getAnnotationMirrors` | `ksDeclaration.annotations` |
| `Element.getEnclosedElements` | `ksDeclarationContainer.declarations` |
| `Element.getEnclosingElement` | `ksDeclaration.parentDeclaration` |
| `Element.getKind` | Type check and cast following `ClassKind` or `FunctionKind` |
| `Element.getModifiers` / `getSimpleName` | `ksDeclaration.modifiers` / `ksDeclaration.simpleName` |
| `ExecutableElement.getDefaultValue` | Approximation: for annotation members, read `ksAnnotation.defaultArguments` (the default values of the annotation members, as `KSValueArgument`s); there is no per-function accessor |
| `ExecutableElement.getSimpleName` | `ksFunctionDeclaration.simpleName` |
| `ExecutableElement.getParameters` | `ksFunctionDeclaration.parameters` |
| `ExecutableElement.getReceiverType` | `ksFunctionDeclaration.extensionReceiver` (Kotlin extension receiver; null if none). Java instance methods: containing `KSClassDeclaration` = `ksFunctionDeclaration.parentDeclaration as? KSClassDeclaration`; null for top-level / static |
| `ExecutableElement.getReturnType` | `ksFunctionDeclaration.returnType` |
| `ExecutableElement.getThrownTypes` | `resolver.getJvmCheckedException(ksFunctionDeclaration)` (`@KspExperimental`; Java `throws` / Kotlin `@Throws`) |
| `ExecutableElement.getTypeParameters` | `ksFunctionDeclaration.typeParameters` |
| `ExecutableElement.isDefault` | `Modifier.JAVA_DEFAULT in ksFunctionDeclaration.modifiers` (Java sources); for Kotlin interfaces, a source-level approximation: `!ksFunctionDeclaration.isAbstract && Modifier.PRIVATE !in ksFunctionDeclaration.modifiers && (ksFunctionDeclaration.parentDeclaration as? KSClassDeclaration)?.classKind == ClassKind.INTERFACE` |
| `ExecutableElement.isVarArgs` | `ksFunctionDeclaration.parameters.any { it.isVararg }` |
| `QualifiedNameable.getQualifiedName` | `ksDeclaration.qualifiedName` |
| `TypeElement.getEnclosedElements` / `getEnclosingElement` | `ksClassDeclaration.declarations` / `ksClassDeclaration.parentDeclaration` |
| `TypeElement.getNestingKind` | Approximation: check `KSClassDeclaration.parentDeclaration` and `inner` modifier (local / anonymous classes are not captured) |
| `TypeElement.getTypeParameters` | `ksClassDeclaration.typeParameters` |
| `TypeParameterElement.getBounds` | `ksTypeParameter.bounds` |
| `TypeParameterElement.getEnclosingElement` / `getGenericElement` | `ksTypeParameter.parentDeclaration` |
| `VariableElement.getConstantValue` | Not supported. KSP doesn't provide access to property initializers |
| `VariableElement.getEnclosingElement` / `getSimpleName` | `ksValueParameter.parent` (a `KSNode?`; cast to `KSFunctionDeclaration` when the declaration is needed) / `ksValueParameter.name?.asString()` (`name` is a nullable `KSName?`) |
| `ArrayType.getComponentType` | `ksType.arguments.first().type` for `Array<T>` only (`arguments` holds `KSTypeArgument`s; `type` is a `KSTypeReference?`). Primitive arrays (`IntArray`, `ByteArray`, ... — Java `int[]` etc.) have no type arguments; branch on `ksType.declaration.qualifiedName?.asString()` (`kotlin.IntArray` → `resolver.builtIns.intType`, `kotlin.ByteArray` → `byteType`, etc.) |
| `DeclaredType.asElement` | `ksType.declaration` |
| `DeclaredType.getEnclosingType` | No direct equivalent. `ksType.declaration.parentDeclaration` gives the enclosing declaration only: type arguments of the enclosing type (such as `Outer<String>`) are not recovered, and it is non-null for nested non-`inner` classes where javax returns `NoType`. For `inner` classes, rebuild the outer type manually, e.g. via `(parentDeclaration as KSClassDeclaration).asType(...)` |
| `DeclaredType.getTypeArguments` | `ksType.arguments` |
| `ExecutableType.getParameterTypes` | `ksFunctionDeclaration.parameters.map { it.type }` (resolved function type: `ksType.arguments.dropLast(1).map { it.type }`) |
| `ExecutableType.getReceiverType` | `ksFunctionDeclaration.extensionReceiver?.resolve()`, or `(ksFunctionDeclaration.parentDeclaration as? KSClassDeclaration)?.asType(typeArguments)` for member functions (no receiver for top-level / `Modifier.JAVA_STATIC`) |
| `ExecutableType.getReturnType` | `ksFunctionDeclaration.returnType` (resolved function type: `ksType.arguments.last().type`) |
| `ExecutableType.getTypeVariables` | `ksFunctionDeclaration.typeParameters` |
| `TypeMirror.getKind` | Compare with types in `KSBuiltIns` for primitive types, `Unit` type, otherwise declared types |
| `TypeVariable.asElement` / `getUpperBound` | `ksType.declaration` / `ksTypeParameter.bounds` |
| `TypeVariable.getLowerBound` | Not supported. Kotlin type parameters can't declare lower bounds, and KSP doesn't support capture conversion |
| `WildcardType.getExtendsBound` | `if (ksTypeArgument.variance == Variance.COVARIANT) ksTypeArgument.type else null` |
| `WildcardType.getSuperBound` | `if (ksTypeArgument.variance == Variance.CONTRAVARIANT) ksTypeArgument.type else null` |
| `Elements.getAllAnnotationMirrors` | `KSDeclaration.annotations` |
| `Elements.getAllMembers` | `ksClassDeclaration.getAllFunctions()` / `ksClassDeclaration.getAllProperties()` (declared and inherited members; requires type resolution) |
| `Elements.getBinaryName` | No direct equivalent. `resolver.mapToJvmSignature()` returns the JVM descriptor of a class, such as `Lcom/example/Outer$Inner;`, which contains its binary name (https://docs.oracle.com/javase/specs/jls/se13/html/jls-13.html#jls-13.1) |
| `Elements.hides` | Not supported |
| `Elements.getElementValuesWithDefaults` | `ksAnnotation.arguments`, which includes the default values of omitted arguments |
| `Elements.getDocComment` | `ksDeclaration.docString` |
| `Elements.getConstantExpression` | KSP provides constant values, not expressions |
| `Elements.getName` | `resolver.getKSNameFromString()` |
| `Elements.getPackageElement` | Not supported. To get the declarations in a package, use `resolver.getDeclarationsFromPackage()` |
| `Elements.getPackageOf` | `ksDeclaration.packageName` |
| `Elements.getTypeElement` | `Resolver.getClassDeclarationByName()` |
| `Elements.overrides` | `resolver.overrides(overrider, overridee)` |
| `Elements.printElements` | KSP has a basic `toString()` implementation on most classes |
| `Types.asElement` | `ksType.declaration` |
| `Types.asMemberOf` | `ksFunctionDeclaration.asMemberOf(containing)` / `ksPropertyDeclaration.asMemberOf(containing)` |
| `Types.boxedClass` / `unboxedType` / `getPrimitiveType` | Not needed (check `KSBuiltIns`) |
| `Types.capture` | Not supported |
| `Types.isAssignable(t1, t2)` | `t2.isAssignableFrom(t1)` (the receiver is the target type). KSP maps Java `int` and `Integer` to `kotlin.Int`, so Java boxing / unboxing conversions are not modeled separately |
| `Types.isSubtype(t1, t2)` | No exact equivalent; `t2.isAssignableFrom(t1)` is an assign-compatibility check, used as an approximation (a JLS subtype check, e.g. `int` vs `Integer`, is not reproduced) |
| `Types.contains(t1, t2)` | No direct equivalent (type-argument containment); compare `KSTypeArgument.variance` and the bound types (`ksTypeArgument.type?.resolve()`) manually |
| `Types.directSupertypes` | Approximation: `(ksType.declaration as? KSClassDeclaration)?.superTypes` lists the declared supertypes in terms of the declaration's own type parameters (for `Child<String>` with `Child<T> : Parent<T>` it yields `Parent<T>`, not `Parent<String>`); substitute `ksType.arguments` for the declaration's `typeParameters` yourself (e.g. via `replace(...)`) to get concrete supertypes |
| `Types.erasure` | No direct equivalent / Approximation: `ksType.starProjection()` replaces type arguments with `*` (close to a raw type). For a type parameter, use its first bound (`(ksType.declaration as KSTypeParameter).bounds.first().resolve()`, then erase recursively); for `Array<T>`, erase the component type |
| `Types.getArrayType` | `ksBuiltIns.arrayType.replace(...)` |
| `Types.getDeclaredType` | Approximation: `ksClassDeclaration.asType(typeArguments)` (takes a list of `KSTypeArgument`) |
| `Types.getNoType` | No direct equivalent. `ksBuiltIns.nothingType` is Kotlin's bottom type, not javax `NoType` (`TypeKind.VOID` / `TypeKind.NONE`); for `TypeKind.NONE` (absence of a type, e.g. no superclass) use `null` |
| `Types.getNullType` | Depending on context, `KSType.makeNullable()` could be useful |
| `Types.getWildcardType` | Use `Variance` in places expecting `KSTypeArgument` |
| `Types.isSameType` | Approximation: `ksType.equals` (nullability and flexible Java types may make results differ from javax) |
| `Types.isSubsignature` | No direct equivalent; compare `simpleName`, type-parameter count/bounds and parameter types (`parameters.map { it.type.resolve() }`, erased as in the `Types.erasure` row) individually per JLS 8.4.2 (the return type is not part of the signature). For override checks use `resolver.overrides(overrider, overridee)` |

## Notes

- Source: https://kotlinlang.org/docs/ksp-reference.html (`JetBrains/kotlin-web-site` commit `d37bdfc24c84752337ad01c57d18f3df7ee0e2e0`, retrieved 2026-12-10). Changed versus the previous pin 2f28ab9 / 2026-11-14: the official page now fills in former "to be implemented / to be decided" rows (docString, defaultArguments, getAllFunctions / getAllProperties, mapToJvmSignature for getBinaryName, packageName, getDeclarationsFromPackage, "Not supported" for getConstantValue / getLowerBound / hides / capture), corrects `KSValueArgument`, `isVararg`, `KSDeclaration.annotations`, `resolver.overrides()` and the `FunctionN<T1, ..., TN, R>` order, adds unitType for `NoType`, notes the `@OptIn(KspExperimental::class)` requirement, and fixes the `getSuperclass` / `isDeprecated` snippets.

- A `KSType` for a function is just a signature represented by the `FunctionN<P1, ..., PN, R>` family.
- The official table maps parameter/return types to ksType.declaration.typeParameters and writes FunctionN<R, T1, ..., TN>; this page uses the resolved type arguments / declaration members and Kotlin's FunctionN<P1, ..., PN, R> order.
- The official table maps asMemberOf to `ksPropertyDeclaration.asMemberOf()` / `ksFunctionDeclaration.asMemberOf()`; in google/ksp 2.3.10 these are `KSFunctionDeclaration`/`KSPropertyDeclaration.asMemberOf(containing: KSType)`, and overrides is `Resolver.overrides(overrider, overridee)` (`KSType.starProjection()` does exist).
- The official table (kotlin-web-site d37bdfc) maps getReceiverType to ksFunctionDeclaration.parentDeclaration / parentDeclaration.asType(...); parentDeclaration is a nullable KSDeclaration without asType(), so this page casts to KSClassDeclaration and distinguishes extensionReceiver (google/ksp 2.3.10 api).
- The official table maps isDefault to checking whether the parent declaration is an interface; that also matches abstract / static / private interface methods, so this page checks Modifier.JAVA_DEFAULT (Java) or, for Kotlin, a non-abstract, non-private interface member. The Kotlin condition is only a source-level approximation: whether a Kotlin interface member is compiled to a JVM default method depends on the -jvm-default (formerly -Xjvm-default) setting.
- The official table maps ArrayType.getComponentType to ksType.arguments.first(), which only holds for Array<T>; primitive arrays such as IntArray have empty arguments (first() would throw NoSuchElementException), so this page adds a branch on the declaration's qualified name mapped to the KSBuiltIns properties (intType, byteType, etc., checked against google/ksp api KSBuiltIns).
- The official table writes `ksValueParameter.parentDeclaration` / `ksValueParameter.simpleName`; in google/ksp 2.3.10 KSValueParameter is not a KSDeclaration and exposes parent (from KSNode) and name: KSName? (nullable), which this page uses.
- In google/ksp 2.3.10, KSType.arguments is List<KSTypeArgument> (each with a nullable type: KSTypeReference?), so the ArrayType.getComponentType row and the resolved-function-type forms of getParameterTypes / getReturnType read .type from the type arguments.
- The official table (kotlin-web-site d37bdfc) maps Types.contains / isAssignable / isSubtype all to KSType.isAssignableFrom and writes Types.directSuperTypes as declaration.superTypes; these javax operations differ (containment, assignability, subtyping) and isAssignableFrom takes the target type as receiver, while the javax method is directSupertypes and declaration.superTypes are unsubstituted, so this page splits the rows and states the approximations.
- The official table (kotlin-web-site d37bdfc) maps DeclaredType.getEnclosingType to parentDeclaration; this is not equivalent (no enclosing type arguments; non-null for nested non-inner classes where javax returns NoType).
- The official table maps Types.erasure to starProjection(); this is only an approximation (type parameters, arrays and nested types need separate handling).
- The official table maps Types.getNoType to nothingType / null; Nothing is the bottom type and is not equivalent to javax NoType.
- The official table maps Types.isSubsignature to FunctionN equality; this is not equivalent (it drops the method name and includes the return type).
- Rows marked "Approximation" (getNestingKind, getDeclaredType, isSameType) are only close to the javax semantics; the official table's wording is kept except for the stated qualifications.

## Related

- [ksp-kotlin-model](./ksp-kotlin-model.md)
- [ksp-overview](./ksp-overview.md)
