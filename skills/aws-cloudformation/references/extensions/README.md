# extensions

| Name | Description | Path |
| --- | --- | --- |
| What is the CloudFormation Command Line Interface (CFN-CLI)? | The *CloudFormation Command Line Interface (CFN-CLI)* is an open-source tool that enables you to develop and test AWS and third-party extensions, such as resource types or modules, and register them for use in CloudFormation. | [what-is-cloudformation-cli.md](./what-is-cloudformation-cli.md) |
| Updating Lambda runtimes for resource types and hooks | AWS CloudFormation resource types and hooks are developed using CloudFormation CLI language plug-ins available for Go, Java, Python, and TypeScript. | [runtime-update.md](./runtime-update.md) |
| Registering extensions | Once you've completed developing your extension, you'll need to *register* it with CloudFormation to make it available for use in the CloudFormation registry. | [resource-type-register.md](./resource-type-register.md) |
| Creating resource types | If you use third-party resources in your infrastructure and applications, you can now model and automate those resources by developing them as *resource types* for use within CloudFormation. | [resource-types.md](./resource-types.md) |
| Modeling resource types | The first step in creating a resource type is *modeling* that resource, which involves crafting a schema that defines the resource, its properties, and their attributes. | [resource-type-model.md](./resource-type-model.md) |
| Resource type schema | Provides the structure of a typical resource type schema. | [resource-type-schema.md](./resource-type-schema.md) |
| Patterns for modeling resources | Provides example patterns on specifying a property as a dependent, defining nested properties, and encapsulating complex logic. | [resource-type-howtos.md](./resource-type-howtos.md) |
| Preventing false drift results | Use property transforms to prevent resources from being incorrectly reported as drifted. | [resource-type-model-false-drift.md](./resource-type-model-false-drift.md) |
| Developing resource types | Once you've modeled your resource type, and validated its schema, the next step is to develop the resource. | [resource-type-develop.md](./resource-type-develop.md) |
| Testing resource types | As you model and develop your resource type, you should have the CloudFormation CLI perform tests to ensure that the resource type is behaving as expected during each event in the resource lifecycle. | [resource-type-test.md](./resource-type-test.md) |
| Resource type handler contract | Describes the resource type handler contract, which specifies the the expected and required behavior to which a resource must adhere in each given event handler. | [resource-type-test-contract.md](./resource-type-test-contract.md) |
| Contract tests | Describes the contact tests that test the requirements contained in the resource type handler contract. | [contract-tests.md](./contract-tests.md) |
| Handler error codes | Describes the potential error codes returned from a handler whenever there is a progress event with an operation status of FAILED. | [resource-type-test-contract-errors.md](./resource-type-test-contract-errors.md) |
| ProgressEvent object schema | Describes the ProgressEvent JSON object, which represents the current operation status of the handler, state of the resource, and other additional resource info. | [resource-type-test-progressevent.md](./resource-type-test-progressevent.md) |
| Progress chaining, stabilization, and callback pattern | Describes the CloudFormation framework used to chain patterns, as well as handle error conditions and throttle when calling downstream API. | [resource-type-develop-stabilize.md](./resource-type-develop-stabilize.md) |
| Walkthrough: Develop a resource type | Describes how to create a resource type, model the schema, and develop and test the handlers. | [resource-type-walkthrough.md](./resource-type-walkthrough.md) |
| Resource type troubleshooting | View the troubleshooting scenarios about resource type development. | [resource-type-troubleshooting.md](./resource-type-troubleshooting.md) |
| Developing modules | *Module*s are a way for you to package resource configurations for inclusion across stack templates, in a transparent, manageable, and repeatable way. | [modules.md](./modules.md) |
| Module structure | Describes the main components of modules, requirements, creating module template fragments, and generating the module schema. | [modules-structure.md](./modules-structure.md) |
| Develop a module | Provides a procedure for developing and registering a module project. | [modules-develop.md](./modules-develop.md) |
| Publishing extensions | After you've developed and registered a private extension, you can make it publicly available to general CloudFormation users by *publishing* it to the CloudFormation registry, as a third-party public extension. | [publish-extension.md](./publish-extension.md) |
| Publishing extensions in multiple Regions using StackSets | Describes how to publish extensions to the public registry in all Regions using CloudFormation StackSets. | [publish-extension-stacksets.md](./publish-extension-stacksets.md) |
| init | The `init` command launches a wizard that walks you through setting up your project. | [resource-type-cli-init.md](./resource-type-cli-init.md) |
| generate | The `generate` command generates code based on the project and appropriate extension type schema. | [resource-type-cli-generate.md](./resource-type-cli-generate.md) |
| validate | Validates a project's specification against the appropriate extension schema. | [resource-type-cli-validate.md](./resource-type-cli-validate.md) |
| invoke | Use the `invoke` command to test a single handler. | [resource-type-cli-invoke.md](./resource-type-cli-invoke.md) |
| test | Performs contract tests on the handlers of an extension type. | [resource-type-cli-test.md](./resource-type-cli-test.md) |
| submit | Registers the extension with CloudFormation, in the specified region. | [resource-type-cli-submit.md](./resource-type-cli-submit.md) |
