---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.DownloadingAndRunning.html
---

# Deploying DynamoDB locally on your computer

## Signature / Usage

> [!NOTE]
> DynamoDB local is available in three versions: v3.x (Current), v2.x (Legacy), and v1.x (Deprecated).
> DynamoDB v3.x is recommended for your local testing and development use.
> Migration from DynamoDB local V2.x to V3.x requires updating import statements from `com.amazonaws.services.dynamodbv2` to `software.amazon.dynamodb` and updating Maven dependencies for Maven users.
> If you're migrating an application that uses the SDK for Java v1.x to the SDK for Java 2.x, follow the steps for [AWS SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/migration.html).

### Download DynamoDB local

Follow these steps to set up and run DynamoDB on your computer.

**To set up DynamoDB on your computer**

1. Download DynamoDB local for free from one of the following locations.

<table>
<thead>
  <tr><th>Download Links</th><th>Checksums</th></tr>
</thead>
<tbody>
  <tr><td> <a href="https://d1ni2b6xgvw0s0.cloudfront.net/v2.x/dynamodb_local_latest.tar.gz">.tar.gz</a> | <a href="https://d1ni2b6xgvw0s0.cloudfront.net/v2.x/dynamodb_local_latest.zip">.zip</a> </td><td> <a href="https://d1ni2b6xgvw0s0.cloudfront.net/v2.x/dynamodb_local_latest.tar.gz.sha256">.tar.gz.sha256</a> | <a href="https://d1ni2b6xgvw0s0.cloudfront.net/v2.x/dynamodb_local_latest.zip.sha256">.zip.sha256</a> </td></tr>
</tbody>
</table>

> [!IMPORTANT]
> To run DynamoDB v2.6.0 or greater on your computer, you must have the Java Runtime Environment (JRE) version 17.x or newer. The application doesn't run on earlier JRE versions.

1. After you download the archive, extract the contents and copy the extracted directory to a location of your choice. 

1. To start DynamoDB on your computer, open a command prompt window, navigate to the directory where you extracted `DynamoDBLocal.jar`, and enter the following command. 

   ```
   java -Djava.library.path=./DynamoDBLocal_lib -jar DynamoDBLocal.jar -sharedDb
   ```

   > [!NOTE]
   > If you're using Windows PowerShell, be sure to enclose the parameter name or the entire name and value like this:  
   > ` java "-Djava.library.path=./DynamoDBLocal_lib" -jar DynamoDBLocal.jar `  
   > DynamoDB processes incoming requests until you stop it. To stop DynamoDB, press Ctrl\+C at the command prompt.  
   > DynamoDB uses port 8000 by default. If port 8000 is unavailable, this command throws an exception. For a complete list of DynamoDB runtime options, including `-port`, enter this command.  
   > ` java -Djava.library.path=./DynamoDBLocal_lib -jar DynamoDBLocal.jar -help `

1. Before you can access DynamoDB programmatically or through the AWS Command Line Interface (AWS CLI), you must configure your credentials to enable authorization for your applications. Downloadable DynamoDB requires any credentials to work, as shown in the following example. 

   ```
   AWS Access Key ID: "fakeMyKeyId" 
   AWS Secret Access Key: "fakeSecretAccessKey"
   Default Region Name: "fakeRegion"
   ```

    You can use the `aws configure` command of the AWS CLI to set up credentials. For more information, see [Using the AWS CLI](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/AccessingDynamoDB.html#Tools.CLI). 

1. Start writing applications. To access DynamoDB running locally with the AWS CLI, use the `--endpoint-url ` parameter. For example, use the following command to list DynamoDB tables. 

   ```
   aws dynamodb list-tables --endpoint-url http://localhost:8000
   ```

### Run DynamoDB local as Docker image

 The downloadable version of Amazon DynamoDB is available as a Docker image. For more information, see [dynamodb-local](https://hub.docker.com/r/amazon/dynamodb-local). To see your current DynamoDB local version, enter the following command:

```
java -Djava.library.path=./DynamoDBLocal_lib -jar DynamoDBLocal.jar -version
```

 For an example of using DynamoDB local as part of a REST application built on the AWS Serverless Application Model (AWS SAM), see [SAM DynamoDB application for managing orders](https://github.com/aws-samples/aws-sam-java-rest). This sample application demonstrates how to use DynamoDB local for testing. 

 If you want to run a multi-container application that also uses the DynamoDB local container, use Docker Compose to define and run all the services in your application, including DynamoDB local. 

**To install and run DynamoDB local with Docker compose:**

1. Download and install [Docker desktop](https://www.docker.com/products/docker-desktop). 

1. Copy the following code to a file and save it as `docker-compose.yml`. 

   Adapted (not in the official docs): the DynamoDB local port mapping is bound to `127.0.0.1` instead of the source's `8000:8000` so the unauthenticated endpoint is not published on every network interface.

   ```yaml
   services:
    dynamodb-local:
      command: "-jar DynamoDBLocal.jar -sharedDb -dbPath ./data"
      image: "amazon/dynamodb-local:latest"
      container_name: dynamodb-local
      ports:
        - "127.0.0.1:8000:8000"
      volumes:
        - "./docker/dynamodb:/home/dynamodblocal/data"
      working_dir: /home/dynamodblocal
   ```

    If you want your application and DynamoDB local to be in separate containers, use the following yaml file. 

   Adapted (not in the official docs): the DynamoDB local port mapping is bound to `127.0.0.1` instead of the source's `8000:8000` so the unauthenticated endpoint is not published on every network interface.

   ```yaml
   services:
    dynamodb-local:
      command: "-jar DynamoDBLocal.jar -sharedDb -dbPath ./data"
      image: "amazon/dynamodb-local:latest"
      container_name: dynamodb-local
      ports:
        - "127.0.0.1:8000:8000"
      volumes:
        - "./docker/dynamodb:/home/dynamodblocal/data"
      working_dir: /home/dynamodblocal
    app-node:
      depends_on:
        - dynamodb-local
      image: amazon/aws-cli
      container_name: app-node
      ports:
       - "8080:8080"
      environment:
        AWS_ACCESS_KEY_ID: 'DUMMYIDEXAMPLE'
        AWS_SECRET_ACCESS_KEY: 'DUMMYEXAMPLEKEY'
      command:
        dynamodb describe-limits --endpoint-url http://dynamodb-local:8000 --region us-west-2
   ```

    This docker-compose.yml script creates an `app-node` container and a `dynamodb-local` container. The script runs a command in the `app-node` container that uses the AWS CLI to connect to the `dynamodb-local` container and describes the account and table limits. 

    To use with your own application image, replace the `image` value in the example below with that of your application. 

   Adapted (not in the official docs): the DynamoDB local port mapping is bound to `127.0.0.1` instead of the source's `8000:8000` so the unauthenticated endpoint is not published on every network interface.

   ```yaml
   services:
    dynamodb-local:
      command: "-jar DynamoDBLocal.jar -sharedDb -dbPath ./data"
      image: "amazon/dynamodb-local:latest"
      container_name: dynamodb-local
      ports:
        - "127.0.0.1:8000:8000"
      volumes:
        - "./docker/dynamodb:/home/dynamodblocal/data"
      working_dir: /home/dynamodblocal
    app-node:
      image: {{location-of-your-dynamodb-demo-app:latest}}
      container_name: app-node
      ports:
        - "8080:8080"
      depends_on:
        - "dynamodb-local"
      links:
        - "dynamodb-local"
      environment:
        AWS_ACCESS_KEY_ID: 'DUMMYIDEXAMPLE'
        AWS_SECRET_ACCESS_KEY: 'DUMMYEXAMPLEKEY'
        REGION: 'eu-west-1'
   ```

   > [!NOTE]
   > The YAML scripts require that you specify an AWS access key and an AWS secret key, but they are not required to be valid AWS keys for you to access DynamoDB local.

1. Run the following command-line command: 

   ```
   docker-compose up
   ```

### Run DynamoDB local as an Apache Maven dependency

> [!NOTE]
> If you're migrating an application that uses the SDK for Java v1.x to the SDK for Java 2.x, follow the steps for [AWS SDK for Java 2.x](https://docs.aws.amazon.com/sdk-for-java/latest/developer-guide/migration.html).

 Follow these steps to use Amazon DynamoDB in your application as a dependency. 

**To deploy DynamoDB as an Apache Maven repository**

1. Download and install Apache Maven. For more information, see [Downloading Apache Maven](https://maven.apache.org/download.cgi) and [Installing Apache Maven](https://maven.apache.org/install.html). 

1. Add the DynamoDB Maven repository to your application's Project Object Model (POM) file. 

   ```
   <!--Dependency:-->
   <dependencies>
      <dependency>
         <groupId>software.amazon.dynamodb</groupId>
         <artifactId>DynamoDBLocal</artifactId>
         <version>3.3.2</version>
      </dependency>
   </dependencies>
   ```

    Example template for use with Spring Boot 3 and/or Spring Framework 6: 

   ```xml
   <?xml version="1.0" encoding="UTF-8"?>
   <project xmlns="http://maven.apache.org/POM/4.0.0"
           xmlns:xsi="http://www.w3.org/2001/XMLSchema-instance"
           xsi:schemaLocation="http://maven.apache.org/POM/4.0.0 http://maven.apache.org/xsd/maven-4.0.0.xsd">
   <modelVersion>4.0.0</modelVersion>
   
   <groupId>org.example</groupId>
   <artifactId>SpringMavenDynamoDB</artifactId>
   <version>1.0-SNAPSHOT</version>
   
   <properties>
      <spring-boot.version>3.0.1</spring-boot.version>
      <maven.compiler.source>17</maven.compiler.source>
      <maven.compiler.target>17</maven.compiler.target>
      <project.build.sourceEncoding>UTF-8</project.build.sourceEncoding>
   </properties>
   
      <parent>
          <groupId>org.springframework.boot</groupId>
          <artifactId>spring-boot-starter-parent</artifactId>
          <version>3.1.0</version>
      </parent>
   
   <dependencies>
      <dependency>
          <groupId>software.amazon.dynamodb</groupId>
          <artifactId>DynamoDBLocal</artifactId>
          <version>3.3.2</version>
      </dependency>
      <!-- Spring Boot -->
      <dependency>
          <groupId>org.springframework.boot</groupId>
          <artifactId>spring-boot-starter</artifactId>
          <version>${spring-boot.version}</version>
      </dependency>
      <!-- Spring Web -->
      <dependency>
          <groupId>org.springframework.boot</groupId>
          <artifactId>spring-boot-starter-web</artifactId>
          <version>${spring-boot.version}</version>
      </dependency>
      <!-- Spring Data JPA -->
      <dependency>
          <groupId>org.springframework.boot</groupId>
          <artifactId>spring-boot-starter-data-jpa</artifactId>
          <version>${spring-boot.version}</version>
      </dependency>
      <!-- Other Spring dependencies -->
      <!-- Replace the version numbers with the desired version -->
      <dependency>
          <groupId>org.springframework</groupId>
          <artifactId>spring-context</artifactId>
          <version>6.0.0</version>
      </dependency>
      <dependency>
          <groupId>org.springframework</groupId>
          <artifactId>spring-core</artifactId>
          <version>6.0.0</version>
      </dependency>
      <!-- Add other Spring dependencies as needed -->
      <!-- Add any other dependencies your project requires -->
   </dependencies>
   </project>
   ```

   > [!NOTE]
   > You can also use the [Maven central repository](https://mvnrepository.com/artifact/com.amazonaws/DynamoDBLocal?repo=dynamodb-local-release) URL.

### Run DynamoDB local in AWS CloudShell

AWS CloudShell is a browser-based, pre-authenticated shell that you can launch directly from the AWS Management Console. You can navigate to AWS CloudShell from the AWS Management Console a few different ways. For more information, see [Getting started with AWS CloudShell](https://docs.aws.amazon.com/cloudshell/latest/userguide/getting-started.html).

Follow these steps to run DynamoDB local in your AWS CloudShell anywhere in the AWS Management Console. 

**To run DynamoDB local in your AWS CloudShell in the AWS Management Console**

1. Launch AWS CloudShell from the console interface, choose an available AWS Region, and switch to your preferred shell, such as Bash, PowerShell, or Z shell.

1. To choose an AWS Region, go to the **Select a Region** menu and select a [supported AWS Region](https://docs.aws.amazon.com/cloudshell/latest/userguide/supported-aws-regions.html). (Available Regions are highlighted.)

1. From the AWS Management Console, launch AWS CloudShell by choosing one of the following options:

   1. On the navigation bar, choose the **AWS CloudShell** icon.

   1. In the **Search** box, enter the word CloudShell, and then choose **CloudShell**.

   1. In the **Recently visited** widget, choose **CloudShell**.

   1. From the console toolbar, choose **CloudShell**.

1. To run DynamoDB local in AWS CloudShell you can use the `dynamodb-local` alias. You can specify additional command line options for changing DynamoDB local settings. See [DynamoDB local usage notes](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.UsageNotes.html) for available options.

   > [!NOTE]
   > To run DynamoDB local in the background, run DynamoDB local in AWS CloudShell using: `dynamodb-local &`.

1. To access DynamoDB running locally in AWS CloudShell with the AWS CLI, use the `--endpoint-url` parameter. For example, use the following command to list DynamoDB tables:

   `aws dynamodb list-tables --endpoint-url http://localhost:8000`

For an example of a sample project that showcases multiple approaches to set up and use DynamoDB local, including downloading JAR files, running it as a Docker image, and using it as a Maven dependency, see [DynamoDB Local Sample Java Project](https://github.com/awslabs/amazon-dynamodb-local-samples/tree/main).

### Setting up DynamoDB local (downloadable version)

**For new local development and testing, we recommend ExtendDB**  
ExtendDB is an open-source adapter compatible with the Amazon DynamoDB API, released by AWS under the Apache License 2.0. It runs as a single container, needs no Java runtime, and verifies every request with AWS Signature Version 4 (SigV4), like the DynamoDB web service. For more information, see [Setting up ExtendDB](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.html).

 With the downloadable version of Amazon DynamoDB, you can develop and test applications without accessing the DynamoDB web service. Instead, the database is self-contained on your computer. When you're ready to deploy your application in production, you remove the local endpoint in the code, and then it points to the DynamoDB web service. 

 Having this local version helps you save on throughput, data storage, and data transfer fees. In addition, you don't need an internet connection while you develop your application. 

If you prefer to use the Amazon DynamoDB web service instead, see [Setting up DynamoDB (web service)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.DownloadingAndRunning.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.DownloadingAndRunning.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/DynamoDBLocal.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Setting up DynamoDB local (downloadable version)" (decision 2026-12-02).
- Source inconsistency: the source says "DynamoDB v3.x is recommended for your local testing and development use."; the download links on the same page (retrieved 2026-12-02) point to the `v2.x/dynamodb_local_latest.tar.gz` and `v2.x/dynamodb_local_latest.zip` paths while its Maven examples use version `3.3.2`. This skill does not verify which version those archives contain.
- Adapted: the DynamoDB local port mapping is bound to `127.0.0.1:8000:8000` (the source has `8000:8000`). Caution: the Docker Compose examples publish `8080:8080` without a host address (the Starting extenddb-dev page of this skill explains that a bare `-p` publishes the port on every network interface of the host), and DynamoDB local accepts any credentials (the Signing requests page of this skill says the downloadable version of DynamoDB does not verify SigV4), so run these examples only on a trusted local machine; the examples are kept as in the source.
- Caution: `amazon/dynamodb-local:latest` is a mutable image tag, and `fakeMyKeyId`, `fakeSecretAccessKey`, `fakeRegion`, `DUMMYIDEXAMPLE` and `DUMMYEXAMPLEKEY` are dummy values for DynamoDB local; do not put real AWS credentials in these files.
- Omitted: the sentence "DynamoDB local is available as a download (requires JRE), as an Apache Maven dependency, or as a Docker image." of the merged section, because its three links point to sections of this page.
- Docker and Docker Compose themselves are covered by the docker skill; this skill covers DynamoDB local and ExtendDB only.

## Related

- [getting-started-with-dynamodb](./README.md)
- [dynamodblocal-usagenotes](./dynamodblocal-usagenotes.md)
- [dynamodblocaltelemetry](./dynamodblocaltelemetry.md)
- [extenddb-starting](./extenddb-starting.md)
- [accessingdynamodb](./accessingdynamodb.md)
