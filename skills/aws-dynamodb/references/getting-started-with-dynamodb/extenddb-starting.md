---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Starting.html
---

# Starting extenddb-dev

## Signature / Usage

Running `extenddb-dev` requires Docker, or another container runtime that can run images from Docker Hub.

Run the following command to start `extenddb-dev` with a file-backed database. Data persists across container restarts.

```
docker run -d -p 127.0.0.1:18080:18080 -v extenddb:/var/lib/extenddb extenddb/extenddb-dev
```

In the preceding command:

`-p 127.0.0.1:18080:18080`  
Publishes container port 18080 on the host loopback address.

`-v extenddb:/var/lib/extenddb`  
Uses `extenddb`, the named Docker volume that holds the database.

`extenddb/extenddb-dev`  
The image that the container runs.

With `extenddb-dev`, you connect over plain HTTP on port 18080. Publish the port on the loopback address, as shown in the preceding command.

> [!IMPORTANT]
> If you publish the port with a bare `-p 18080:18080`, you publish it on every network interface of the host. Then anyone who can reach the host can read, change, and delete every table, because `extenddb-dev` enforces no access control.

For a database that disappears when the container stops, use the in-memory mode. This option suits test suites that need a clean database on each run.

```
docker run -d -p 127.0.0.1:18080:18080 -e EXTENDDB__STORAGE__SQLITE__PATH=:memory: extenddb/extenddb-dev
```

The `extenddb-dev` image includes a Docker health check. In Docker Compose, a test service can wait for it with `depends_on` and `condition: service_healthy`.

### Setting up ExtendDB

[ExtendDB](https://extenddb.org/) is an open-source adapter that is compatible with the Amazon DynamoDB API. ExtendDB serves the DynamoDB API from a storage backend such as SQLite or PostgreSQL, and you can run it on your computer for local development and testing. It is an independent project managed by AWS. ExtendDB is not DynamoDB and contains no DynamoDB source code.

ExtendDB speaks the DynamoDB wire protocol. AWS SDKs, the AWS Command Line Interface (AWS CLI), and other tools that work with DynamoDB also work with ExtendDB. You change only the endpoint URL and the credentials that you use to sign requests.

For local development and testing, use the `extenddb/extenddb-dev` image. This single-container image needs no external database and no Java runtime. The image serves plain HTTP and verifies every request with AWS Signature Version 4 (SigV4). Use it for local development and continuous integration only, not for production or shared networks.

If you prefer to use the Amazon DynamoDB web service, see [Setting up DynamoDB (web service)](https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/SettingUp.DynamoWebService.html).

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Starting.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.Starting.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/ExtendDB.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20): merged as "Setting up ExtendDB" (decision 2026-12-02).
- Docker and Docker Compose themselves are covered by the docker skill; this skill covers DynamoDB local and ExtendDB only.

## Related

- [getting-started-with-dynamodb](./README.md)
- [extenddb-credentials](./extenddb-credentials.md)
- [extenddb-endpoint](./extenddb-endpoint.md)
- [dynamodblocal-downloadingandrunning](./dynamodblocal-downloadingandrunning.md)
