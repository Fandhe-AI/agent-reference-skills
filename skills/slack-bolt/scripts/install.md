---
source:
  - https://docs.slack.dev/tools/bolt-js/creating-an-app
  - https://docs.slack.dev/tools/bolt-python/creating-an-app
  - https://docs.slack.dev/tools/bolt-python/tutorial/order-confirmation
  - https://docs.slack.dev/tools/node-slack-sdk
  - https://docs.slack.dev/tools/node-slack-sdk/web-api
  - https://docs.slack.dev/tools/node-slack-sdk/webhook
  - https://docs.slack.dev/tools/python-slack-sdk/installation
  - https://docs.slack.dev/tools/python-slack-sdk/v3-migration
  - https://docs.slack.dev/tools/java-slack-sdk/guides/getting-started-with-bolt
  - https://docs.slack.dev/tools/java-slack-sdk/guides/web-api-client-setup
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/installing-deno
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/getting-started
  - https://docs.slack.dev/tools/deno-slack-sdk/guides/using-environment-variables
  - https://docs.slack.dev/tools/slack-cli/guides/installing-the-slack-cli-for-mac-and-linux
---

# install

SDK installation and token setup for Node.js, Python, Java and Deno. Slack CLI installation is covered in [install and uninstall](../references/cli/install.md).

## Set up a Bolt for JavaScript project with npm

Create the project (https://docs.slack.dev/tools/bolt-js/creating-an-app):

```sh
mkdir first-bolt-app
cd first-bolt-app
npm init
npm pkg set type=module
```

Install Bolt (same page):

```sh
npm install @slack/bolt
```

## Install Node Slack SDK packages

Web API client (https://docs.slack.dev/tools/node-slack-sdk/web-api):

```sh
npm install @slack/web-api
```

Web API client with OAuth support (https://docs.slack.dev/tools/node-slack-sdk):

```sh
npm install @slack/web-api @slack/oauth
```

Incoming webhooks (https://docs.slack.dev/tools/node-slack-sdk/webhook):

```sh
npm install @slack/webhook
```

## Install Bolt for Python with pip

Create and activate a virtual environment (excerpt: the `pip install -r requirements.txt` line is omitted; https://docs.slack.dev/tools/bolt-python/creating-an-app):

```sh
python3 -m venv .venv
source .venv/bin/activate
```

Install the package (same page):

```sh
pip install slack_bolt
```

The guide asks for Python 3.7 or later.

## Install the Python Slack SDK

```sh
pip install slack-sdk
```

The async clients need `aiohttp`, an optional dependency that you install separately with pip.

## Add Bolt for Java with Maven (Socket Mode)

```xml
<dependency>
  <groupId>com.slack.api</groupId>
  <artifactId>bolt</artifactId>
  <version>1.61.0</version>
</dependency>
<dependency>
  <groupId>com.slack.api</groupId>
  <artifactId>bolt-socket-mode</artifactId>
  <version>1.61.0</version>
</dependency>
<dependency>
  <groupId>javax.websocket</groupId>
  <artifactId>javax.websocket-api</artifactId>
  <version>1.1</version>
</dependency>
<dependency>
  <groupId>org.glassfish.tyrus.bundles</groupId>
  <artifactId>tyrus-standalone-client</artifactId>
  <version>1.20</version>
</dependency>
<dependency>
  <groupId>org.slf4j</groupId>
  <artifactId>slf4j-simple</artifactId>
  <version>1.7.36</version>
</dependency>
```

For an HTTP app, the guide uses `bolt`, `bolt-servlet` and `slf4j-simple`. Set the compiler source and target to 1.8 or higher.

## Add Bolt for Java with Gradle

```groovy
dependencies {
  implementation("com.slack.api:bolt-socket-mode:1.61.0")
  implementation("javax.websocket:javax.websocket-api:1.1")
  implementation("org.glassfish.tyrus.bundles:tyrus-standalone-client:1.20")
  implementation("org.slf4j:slf4j-simple:1.7.36")
}
```

For the Web API client alone, depend on `com.slack.api:slack-api-client:1.61.0`.

## Run a Java app

Excerpt: the preceding `export` lines are omitted (https://docs.slack.dev/tools/java-slack-sdk/guides/getting-started-with-bolt).

```sh
# run the main function
# gradle users should run:
gradle run
# maven users should run:
mvn compile exec:java -Dexec.mainClass="hello.MyApp"
```

## Check Deno for the Deno Slack SDK

Excerpt: the sample output is omitted.

```sh
deno --version
```

The minimum version is 1.37.0.

## Create a Deno app with the SDK preconfigured

```sh
slack create my-app --template https://github.com/slack-samples/deno-starter-template
```

Review the source of third-party templates before running `slack create` or `slack deploy`. After adding a new module, you may need to refresh the Deno dependency cache with `deno cache manifest.ts`.

## Set environment variables (macOS and Linux)

Replace the angle-bracket placeholders before running. Bot token (https://docs.slack.dev/tools/bolt-python/creating-an-app):

Adapted (not in the official docs): the placeholder is quoted so that the shell does not read `<` and `>` as redirections.

```sh
export SLACK_BOT_TOKEN="xoxb-<your-bot-token>"
```

App-level token, for Socket Mode (same page):

Adapted (not in the official docs): the placeholder is quoted so that the shell does not read `<` and `>` as redirections.

```sh
export SLACK_APP_TOKEN="<your-app-level-token>"
```

Signing secret, for HTTP (https://docs.slack.dev/tools/bolt-js/creating-an-app):

Adapted (not in the official docs): the placeholder is quoted so that the shell does not read `<` and `>` as redirections.

```sh
export SLACK_SIGNING_SECRET="<your-signing-secret>"
```

Keep real values out of version control.

## Set environment variables (Windows)

Windows Command Prompt (https://docs.slack.dev/tools/bolt-python/tutorial/order-confirmation):

Adapted (not in the official docs): the angle brackets are removed, since Command Prompt reads them as redirections.

```bat
set SLACK_APP_TOKEN=YOUR-APP-TOKEN-HERE
set SLACK_BOT_TOKEN=YOUR-BOT-TOKEN-HERE
```

Windows PowerShell (same page):

```powershell
$env:SLACK_APP_TOKEN="YOUR-APP-TOKEN-HERE"
$env:SLACK_BOT_TOKEN="YOUR-BOT-TOKEN-HERE"
```

## Verify the Slack CLI

Excerpt: the sample output is omitted.

```sh
slack version
```
