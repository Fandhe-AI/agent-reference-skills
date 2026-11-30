---
source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/buildpacks-getting-started
---

# Get started with buildpacks in Kf

Starter examples for the buildpacks Kf supports (Kf 2.11 documentation): Java, Python and Staticfile, with V2 and V3 variants. Kf must be running on a cluster and your space must be targeted with `kf target -s SPACE_NAME`.

## Signature / Usage

### Java (v2) buildpack

Use spring initializr (https://start.spring.io/) to create a Java 8 maven project with a spring web dependency and JAR packaging, and set the artifact name to `helloworld` (the JAR path below, `target/helloworld-0.0.1-SNAPSHOT.jar`, assumes it). Download it, extract it, and generate a JAR:

```bash
./mvnw package
```

Push the JAR to Kf with the Java v2 buildpack:

```bash
kf push java-v2 --path target/helloworld-0.0.1-SNAPSHOT.jar
```

### Java (v3) buildpack

Create the same Java 8 maven project, extract it, and push to Kf with the cloud native buildpack:

```bash
kf push java-v3 --stack org.cloudfoundry.stacks.cflinuxfs3
```

### Python (v2) buildpack

Create a directory with the following structure:

```text
.
├── Procfile
├── requirements.txt
└── server.py
```

```text
web: python server.py
```

```text
Flask
```

```python
from flask import Flask
import os
app = Flask(__name__)
@app.route('/')
def hello_world():
    return 'Hello, World!'
if __name__ == "__main__":
  port = int(os.getenv("PORT", 8080))
  app.run(host='0.0.0.0', port=port)
```

Adapted (not in the official docs): removed the Markdown backslash escape in `python\_buildpack` so the buildpack name is `python_buildpack`, the name used in the Kf buildpack list.

```bash
kf push python --buildpack python_buildpack
```

### Python (v3) buildpack

Use the same files, then push with cloud native buildpacks:

```bash
kf push pythonv3 --stack org.cloudfoundry.stacks.cflinuxfs3
```

### Staticfile (v2) buildpack

Create a directory that holds your source code and add an `index.html` file:

```html
<!DOCTYPE html>

<html lang="en">

<head><title>Hello, world!</title></head>

<body><h1>Hello, world!</h1></body>

</html>
```

Adapted (not in the official docs): removed the Markdown backslash escape in `staticfile\_buildpack` so the buildpack name is `staticfile_buildpack`.

```bash
kf push staticsite --buildpack staticfile_buildpack
```

## Notes

- Corrected from the official docs: the source shows `kf push python --buildpack python\_buildpack` and `kf push staticsite --buildpack staticfile\_buildpack`; the backslashes are Markdown escapes, and buildpack names elsewhere in the Kf docs are `python_buildpack` and `staticfile_buildpack`.
- The source shows the three Python files as `cat` listings (`cat Procfile`, `cat requirements.txt`, `cat server.py`) with their contents; the contents are given here without the `cat` lines.
- Adapted from the official docs: the source pushes `target/helloworld-0.0.1-SNAPSHOT.jar` without naming the project's artifact; the text says to set the artifact name to `helloworld`, or adjust the JAR path to the name `./mvnw package` writes under `target/`.
- Source: https://docs.cloud.google.com/migrate/kf/docs/2.11/how-to/buildpacks-getting-started (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)

## Related

- [v2-vs-v3-buildpacks.md](./v2-vs-v3-buildpacks.md)
- [customizing-buildpacks.md](./customizing-buildpacks.md)
