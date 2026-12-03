---
source: https://docs.aws.amazon.com/cli/latest/reference/emr/add-steps.html
---

# add-steps

## Signature / Usage

### Description

Add a list of steps to a cluster.

### Synopsis

```
  add-steps
--cluster-id <value>
--steps <value> [<value>...]
[--execution-role-arn <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Examples

#### NOTE
To use the following examples, you must have the AWS CLI installed and configured. See the [Getting started guide](https://docs.aws.amazon.com/cli/latest/userguide/cli-chap-getting-started.html) in the *AWS CLI User Guide* for more information.

Unless otherwise stated, all examples have unix-like quotation rules. These examples will need to be adapted to your terminal’s quoting rules. See [Using quotation marks with strings](https://docs.aws.amazon.com/cli/latest/userguide/cli-usage-parameters-quoting-strings.html) in the *AWS CLI User Guide* .

**Example 1: To add Custom JAR steps to a cluster**

The following `add-steps` example adds two Custom JAR steps to the specified cluster.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps Type=CUSTOM_JAR,Name=CustomJAR,ActionOnFailure=CONTINUE,Jar=s3://amzn-s3-demo-bucket/mytest.jar,Args=arg1,arg2,arg3 Type=CUSTOM_JAR,Name=CustomJAR,ActionOnFailure=CONTINUE,Jar=s3://amzn-s3-demo-bucket/mytest.jar,MainClass=mymainclass,Args=arg1,arg2,arg3
```

- Required parameters:
  ```
  Jar
  ```
- Optional parameters:
  ```
  Type, Name, ActionOnFailure, Args
  ```

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```

**Example 2: To add Streaming steps to a cluster**

The following `add-steps` example adds a Streaming step to the specified cluster.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps Type=STREAMING,Name='Streaming Program',ActionOnFailure=CONTINUE,Args=[-files,s3://elasticmapreduce/samples/wordcount/wordSplitter.py,-mapper,wordSplitter.py,-reducer,aggregate,-input,s3://elasticmapreduce/samples/wordcount/input,-output,s3://amzn-s3-demo-bucket/wordcount/output]
```

- Required parameters:
  ```
  Type, Args
  ```
- Optional parameters:
  ```
  Name, ActionOnFailure
  ```

The following `add-steps` example adds the Streaming step that is defined in the `step.json` file.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps file://./step.json
```

Contents of `step.json`:

```json
[
    {
        "Name": "JSON Streaming Step",
        "Args": ["-files","s3://elasticmapreduce/samples/wordcount/wordSplitter.py","-mapper","wordSplitter.py","-reducer","aggregate","-input","s3://elasticmapreduce/samples/wordcount/input","-output","s3://amzn-s3-demo-bucket/wordcount/output"],
        "ActionOnFailure": "CONTINUE",
        "Type": "STREAMING"
    }
]
```

NOTE: JSON arguments must include options and values as their own items in the list.

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```

**Example 3: To add a Streaming step with multiple files to a cluster (JSON only)**

The following `add-steps` example adds a Streaming step with multiple files to the specified cluster. The step is defined in the `multiplefiles.json` file.

The following command adds the step that is defined in the `multiplefiles.json` file.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps file://./multiplefiles.json
```

Contents of `multiplefiles.json`:

```json
[
    {
        "Name": "JSON Streaming Step",
        "Type": "STREAMING",
        "ActionOnFailure": "CONTINUE",
        "Args": [
            "-files",
            "s3://amzn-s3-demo-bucket/mapper.py,s3://amzn-s3-demo-bucket/reducer.py",
            "-mapper",
            "mapper.py",
            "-reducer",
            "reducer.py",
            "-input",
            "s3://amzn-s3-demo-bucket/input",
            "-output",
            "s3://amzn-s3-demo-bucket/output"
        ]
    }
]
```

- Required parameters:
  ```
  Type, Args
  ```
- Optional parameters:
  ```
  Name, ActionOnFailure
  ```

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX"
    ]
}
```

**Example 4: To add Hive steps to a cluster**

The following `add-steps` example adds two Hive steps to the specified cluster.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps Type=HIVE,Name='Hive program',ActionOnFailure=CONTINUE,Args=[-f,s3://amzn-s3-demo-bucket/myhivescript.q,-d,INPUT=s3://amzn-s3-demo-bucket/myhiveinput,-d,OUTPUT=s3://amzn-s3-demo-bucket/myhiveoutput,arg1,arg2] Type=HIVE,Name='Hive steps',ActionOnFailure=TERMINATE_CLUSTER,Args=[-f,s3://elasticmapreduce/samples/hive-ads/libs/model-build.q,-d,INPUT=s3://elasticmapreduce/samples/hive-ads/tables,-d,OUTPUT=s3://amzn-s3-demo-bucket/hive-ads/output/2014-04-18/11-07-32,-d,LIBS=s3://elasticmapreduce/samples/hive-ads/libs]
```

- Required parameters:
  ```
  Type, Args
  ```
- Optional parameters:
  ```
  Name, ActionOnFailure
  ```

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```

**Example 5: To add Pig steps to a cluster**

The following `add-steps` example adds two Pig steps to the specified cluster.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps Type=PIG,Name='Pig program',ActionOnFailure=CONTINUE,Args=[-f,s3://amzn-s3-demo-bucket/mypigscript.pig,-p,INPUT=s3://amzn-s3-demo-bucket/mypiginput,-p,OUTPUT=s3://amzn-s3-demo-bucket/mypigoutput,arg1,arg2] Type=PIG,Name='Pig program',Args=[-f,s3://elasticmapreduce/samples/pig-apache/do-reports2.pig,-p,INPUT=s3://elasticmapreduce/samples/pig-apache/input,-p,OUTPUT=s3://amzn-s3-demo-bucket/pig-apache/output,arg1,arg2]
```

- Required parameters:
  ```
  Type, Args
  ```
- Optional parameters:
  ```
  Name, ActionOnFailure
  ```

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```

**Example 6: To add Impala steps to a cluster**

The following `add-steps` example adds an Impala step to the specified cluster.

```bash
aws emr add-steps \
    --cluster-id j-XXXXXXXX \
    --steps Type=IMPALA,Name='Impala program',ActionOnFailure=CONTINUE,Args=--impala-script,s3://amzn-s3-demo-bucket/input,--console-output-path,s3://amzn-s3-demo-bucket/output
```

- Required parameters:
  ```
  Type, Args
  ```
- Optional parameters:
  ```
  Name, ActionOnFailure
  ```

Output:

```json
{
    "StepIds":[
        "s-XXXXXXXX",
        "s-YYYYYYYY"
    ]
}
```

For more information, see [Submit work to an Amazon EMR cluster](https://docs.aws.amazon.com/emr/latest/ManagementGuide/emr-work-with-steps.html) in the *Amazon EMR Management Guide*.

## Options / Props

| Option | Type | Required | Description |
| --- | --- | --- | --- |
| `--cluster-id` | string | yes | A unique string that identifies a cluster. The `create-cluster` command returns this identifier. You can use the `list-clusters` command to get cluster IDs. |
| `--steps` | list | yes | Specifies a list of steps to be executed by the cluster. Steps run only on the master node after applications are installed and are used to submit work to a cluster. A step can be specified using the shorthand syntax, by referencing a JSON file or by specifying an inline JSON structure. `Args` supplied with steps should be a comma-separated list of values (`Args=arg1,arg2,arg3` ) or a bracket-enclosed list of values and key-value pairs (`Args=[arg1,arg2=value,arg4` ). |
| `--execution-role-arn` | string | no | You must grant the execution role the permissions needed to access the same IAM resources that the step can access. The execution role can be a cross-account IAM Role. |

### `--steps`

> (structure)

> > Type -> (string)

> > > The type of a step to be added to the cluster.

> > > Possible values:

> > > - `CUSTOM_JAR`
> > > - `STREAMING`
> > > - `HIVE`
> > > - `PIG`
> > > - `IMPALA`

> > Name -> (string)

> > > The name of the step.

> > ActionOnFailure -> (string)

> > > The action to take if the cluster step fails.

> > > Possible values:

> > > - `TERMINATE_CLUSTER`
> > > - `CANCEL_AND_WAIT`
> > > - `CONTINUE`

> > Jar -> (string)

> > > A path to a JAR file run during the step.

> > Args -> (list)

> > > A list of command line arguments to pass to the step.

> > > (string)

> > MainClass -> (string)

> > > The name of the main class in the specified Java file. If not specified, the JAR file should specify a Main-Class in its manifest file.

> > Properties -> (string)

> > > A list of Java properties that are set when the step runs. You can use these properties to pass key value pairs to your main function.

> > LogUri -> (string)

> > > The Amazon S3 destination URI for log publishing. If not specified, the cluster logging location is used.

> > EncryptionKeyArn -> (string)

> > > The KMS key ARN to encrypt the logs published to the given Amazon S3 destination. If not specified, the cluster KMS key is used.

Shorthand Syntax:

```
Type=string,Name=string,ActionOnFailure=string,Jar=string,Args=string,string,MainClass=string,Properties=string,LogUri=string,EncryptionKeyArn=string ...
```

JSON Syntax:

```json
[
  {
    "Type": "CUSTOM_JAR"|"STREAMING"|"HIVE"|"PIG"|"IMPALA",
    "Name": "string",
    "ActionOnFailure": "TERMINATE_CLUSTER"|"CANCEL_AND_WAIT"|"CONTINUE",
    "Jar": "string",
    "Args": ["string", ...],
    "MainClass": "string",
    "Properties": "string",
    "LogUri": "string",
    "EncryptionKeyArn": "string"
  }
  ...
]
```

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/emr/add-steps.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/emr/add-steps.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section are omitted because they are the same on every command page.
- The command's own options are in the Options / Props table (one row per option, first paragraph of the description); the remaining paragraphs, lists and code of an option are kept verbatim under a `###` heading named after the option.

## Related

- [cli-service-customizations](./README.md)
- [emr-create-default-roles](./emr-create-default-roles.md)
- [emr-create-cluster-part-1](./emr-create-cluster-part-1.md)
