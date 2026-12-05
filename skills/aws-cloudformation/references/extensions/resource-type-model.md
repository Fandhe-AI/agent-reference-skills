---
source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-model.html
---

# Modeling resource types to use with CloudFormation

## Signature / Usage

The first step in creating a resource type is *modeling* that resource, which involves crafting a schema that defines the resource, its properties, and their attributes. When you initially create your resource type project using the CloudFormation CLI `init` command, one of the files created is an example resource schema. Use this schema file as a starting point for defining the shape and semantics of your resource type.

> [!NOTE]
> When naming your extension, we recommend that you don't use the following namespaces: `aws`, `amzn`, `alexa`, `amazon`, `awsquickstart`. CloudFormation doesn't block private registration using `cfn submit` for types whose names include these namespaces, but you won't be able to publish these types.

In order to be considered valid, your resource type's schema must adhere to the [Resource type definition schema](https://github.com/aws-cloudformation/aws-cloudformation-rpdk/blob/master/src/rpdk/core/data/schema/provider.definition.schema.v1.json). This meta-schema provides a means of validating your resource specification during resource development.

The Resource Type Definition Schema is a *meta-schema* that extends [draft-07](https://json-schema.org/draft-07) of the [JSON Schema](https://json-schema.org/). To simplify authoring resource specifications, the Resource Type Definition Schema constrains the scope of the full JSON Schema standard in terms of how certain validations can be expressed, and encourages consistent modeling for all resource schemas. (For full details on how the Resource Type Definition Schema differs from the full JSON schema, see [Divergence From JSON Schema](https://github.com/aws-cloudformation/cloudformation-resource-schema/blob/master/README.md#divergence-from-json-schema).)

Once you have defined your resource schema, you can use the CloudFormation CLI ` validate` command to verify that the resource schema is valid.

In terms of testing, the resource schema also determines:
- What unit test stubs are generated in your resource package, and what contract tests are appropriate to run for the resource. When you run the CloudFormation CLI ` generate` command, the CloudFormation CLI generates empty unit tests based on the properties of the resource and their attributes.
- Which contract tests are appropriate for CloudFormation CLI to run for your resources. When you run the ` test` command, the CloudFormation CLI runs the appropriate contract tests, based on which handlers are included in your resource schema.

> [!NOTE]
> Make sure your Lambda runtimes are up-to-date to avoid using a deprecated version. For more information, see [Updating Lambda runtimes for resource types and hooks](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/runtime-update.html).

### Defining property attributes

Certain properties of a resource may have special meaning when used in different contexts. For example, a given resource property may be read-only when read back for state changes, but can be specified when used as the target of a $ref from a related resource. Because of this semantic difference in how this property metadata should be interpreted, certain property attributes are defined at the resource level, rather than at a property level.

These attributes include:
- `primaryIdentifier`
- `additionalIdentifiers`
- `createOnlyProperties`
- `readOnlyProperties`
- `writeOnlyProperties`

For reference information on resource schema elements, see [Resource type schema](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html).

### How to define a minimal resource

The example below displays a minimal resource type definition. In this case, the resource consists of a single optional property, `Name`, which is also specified as its primary (and only) identifier.

Note that this resource schema would require a `handlers` section with the create, read, and delete handlers specified in order for the resource to actually be provisioned within a CloudFormation account.

Adapted (not in the official docs): the source example uses the undefined `identifiers` element and has no `description`; `primaryIdentifier` and a top-level `description` are used instead.

```json
{
    "typeName": "myORG::myService::myResource",
    "description": "An example resource with a single optional property.",
    "properties": {
        "Name": {
            "description": "The name of the resource.",
            "type": "string",
            "pattern": "^[a-zA-Z0-9_-]{0,64}$",
            "maxLength": 64
        }
    },
    "createOnlyProperties": [
        "/properties/Name"
    ],
    "primaryIdentifier": [
        "/properties/Name"
    ],
    "additionalProperties": false
}
```

### Defining the account-level configuration of an extension

There might be cases where your extension includes properties that the user must specify for all instances of the extension in a given account and Region. In such cases, you can define those properties in a *configuration definition* that the user then sets at the Region level. For example, if your extension needs to access a third-party web service, you can include a configuration for the user to specify their credentials for that service.

When the user sets the configuration, CloudFormation validates it against the configuration definition, and then saves this information at the Region level. From then on, CloudFormation can access that configuration during operations involving any instances of that extension in the Region. Configurations are available to CloudFormation during all resource operations, including `read` and `list` events that don't explicitly involve a stack template.

> [!NOTE]
> Configuration definitions aren't compatible with [module](https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/modules.html) extensions.

Your configuration definition must validate against the [provider configuration definition meta-schema](https://github.com/aws-cloudformation/cloudformation-cli/blob/master/src/rpdk/core/data/schema/provider.configuration.definition.schema.v1.json).

The `CloudFormation` property name is reserved, and can't be used to define any properties in your configuration definition.

Use the `typeConfiguration` element of the [provider definition meta-schema](https://github.com/aws-cloudformation/cloudformation-cli/blob/master/src/rpdk/core/data/schema/provider.definition.schema.v1.json) to include the configuration definition as part of your extension's schema.

> [!IMPORTANT]
> It's strongly recommended that you use dynamic references to restrict sensitive configuration definitions, such as third-party credentials, as in the example below. For more details on dynamic references, see [Using dynamic references to specify template values](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references.html) in the *AWS CloudFormation User Guide*.

#### Example: Defining a configuration definition to specify third-party credentials

The following example illustrates how you might model third-party credentials in an extension. The schema below for the `MyOrg::MyService::Resource` resource type includes a `typeConfiguration` section. The configuration definition includes a required property, `ServiceCredentials`, of type `Credentials`. As defined in the `definitions` section, the `Credentials` type includes two properties for the user to specify their credentials for a third-party service: `ApiKey` and `ApplicationKey`.

In this example, both properties must be dynamic references, as represented by the regex pattern for each property. By using dynamic references here, CloudFormation never stores the actual credential values, but instead retrieves them from AWS Secrets Manager or Systems Manager Parameter Store only when necessary. For more information about dynamic references, including how CloudFormation distinguishes which service to retrieve values from, see [Using dynamic references to specify template values](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/dynamic-references.html) in the *AWS CloudFormation User Guide*.

To see how users set configuration data for their extensions, see [Configuring extensions at the account level](https://docs.aws.amazon.com/AWSCloudFormation/latest/UserGuide/registry-private.html#registry-set-configuration) in the *AWS CloudFormation User Guide*.

```json
{
    "typeName": "MyOrg::MyService::Resource",
    "description": "Example resource type that requires third-party credentials",
    "additionalProperties": false,
    "typeConfiguration": {
        "properties": {
            "ServiceCredentials": {
                "$ref": "#/definitions/Credentials"
            }
        },
        "additionalProperties": false,
        "required": [
            "ServiceCredentials"
        ]
    },
    "definitions": {
        "Credentials": {
            "type": "object",
            "properties": {
                "ApiKey": {
                    "description": "Third-party API key",
                    "type": "string",
                    "pattern": "{{resolve:.*:[a-zA-Z0-9_.-/]+}}"
                },
                "ApplicationKey": {
                    "description": "Third-party application key",
                    "type": "string",
                    "pattern": "{{resolve:.*:[a-zA-Z0-9_.-/]+}}"
                }
            },
            "additionalProperties": false
        }
    },
    "properties": {
        "Id": {
            "type": "string"
        },
        "Name": {
            "type": "string"
        }
    },
    "primaryIdentifier": [
        "/properties/Id"
    ],
    "additionalIdentifiers": [
        ["/properties/Name"]
    ],
    "handlers": {
    }
}
```

## Notes

- Source: https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-model.html (Markdown twin https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-model.md; retrieved 2026-12-02; guide Document history latest entry 2023-12-08)
- Corrected from the official docs: the source says "create, read, and update handlers"; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html (retrieved 2026-12-02) shows that without `create`, `read`, and `delete` handlers "CloudFormation can't actually provision the resource" (without `update`, the resource is replaced on update), so the prose names the create, read, and delete handlers.
- Adapted (not in the official docs): the source minimal example uses `identifiers`, which is not an element of the resource type schema, and has no top-level `description`; https://docs.aws.amazon.com/cloudformation-cli/latest/userguide/resource-type-schema.html (retrieved 2026-12-02) lists `primaryIdentifier` and `description` as required, so the example uses them.
- Caution: the `pattern` values `{{resolve:.*:[a-zA-Z0-9_.-/]+}}` in the credentials example are shown as in the source and do not enforce "both properties must be dynamic references" on their own. JSON Schema draft-07 (https://json-schema.org/draft-07/draft-handrews-json-schema-validation-01.html, section 6.3.3, retrieved 2026-12-06) says "Recall: regular expressions are not implicitly anchored", so a value that only contains a dynamic reference somewhere (for example `plaintext{{resolve:ssm:/valid}}`) also matches. In `[a-zA-Z0-9_.-/]`, `.-/` is a character range (`.` to `/`) that does not include `-`, so a parameter name with a hyphen after the last `:` (for example `{{resolve:ssm-secure:/prod/api-key}}`) does not match. No page of this guide gives a corrected pattern; review the pattern (anchoring and the allowed characters) before you rely on it to reject plaintext credentials.
- `{{resolve:...}}` in the `pattern` values of the credentials example is a CloudFormation dynamic reference syntax and is kept as written; it is not a placeholder to replace. `{{SubnetExport}}` in `resource-type-test.md` is a stack export reference that the CloudFormation CLI resolves when it runs the tests, so it is kept as written too. Only markers such as `{{n}}` (an integer in file names) are placeholders to replace.

## Related

- [extensions](./README.md)
- [Creating resource types](./resource-types.md)
- [Resource type schema](./resource-type-schema.md)
