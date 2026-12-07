---
source: https://docs.grok.com/build/agents-window/guides/java
---

# Java

Configuring Grok Build for Java: JDK, extensions, Maven and Gradle, running and debugging, and Java-specific workflows.

## Signature / Usage

Check the installation:

```bash
java -version
javac -version
```

If the JDK is not detected, configure it in settings.json and restart:

```json
{
  "java.jdt.ls.java.home": "/path/to/jdk",
  "java.configuration.runtimes": [
    {
      "name": "JavaSE-17",
      "path": "/path/to/jdk-17",
      "default": true
    }
  ]
}
```

## Notes

- Grok Build does not ship a Java compiler. Windows: install a JDK, set JAVA_HOME and add JAVA_HOME\bin to PATH. macOS: `brew install openjdk` or an installer, with JAVA_HOME pointing to the JDK. Linux: package manager (`sudo apt install openjdk-17-jdk` or equivalent) or SDKMAN.
- Extensions to install manually (VS Code extensions are supported): Extension Pack for Java, Gradle for Java, Spring Boot Extension Pack, Kotlin.
- Build tools: Maven (`mvn -version`; set MAVEN_HOME, add its bin to PATH) and Gradle (`gradle -version`; set GRADLE_HOME, or use the Gradle Wrapper).
- Run: click Run above a main method; Debug: Run and Debug sidebar; Terminal: Maven or Gradle commands; Spring Boot: Spring Boot Dashboard extension.
- Workflows: Tab completion for boilerplate, Agent mode for refactoring (anonymous classes to lambdas, design patterns), Chat/Ask for exceptions, @ mentions for framework docs.
- Prefer IntelliJ or another JetBrains IDE: use ACP to connect the Grok Build agent to the editor.
- Distinct from Claude Code, OpenAI Codex, and OpenCode; this page describes Grok Build only.
- Source: https://docs.grok.com/build/agents-window/guides/java (retrieved 2026-12-07)

## Related

- [JetBrains integration](../integrations/jetbrains.md)
- [C#](./csharp.md)
