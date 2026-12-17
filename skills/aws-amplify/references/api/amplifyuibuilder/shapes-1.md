---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json
---

# AWS Amplify UI Builder data types (amplifyuibuilder)

## Signature / Usage

Structures, unions, enums and errors referenced by the operations of `amplifyuibuilder`.

Snippet taken from https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json#L3036-L3042 (shape `DataStoreRenderConfig`, lines 3036-3042 of the model file, verbatim):

```json
    "com.amazonaws.amplifyuibuilder#DataStoreRenderConfig": {
      "type": "structure",
      "members": {},
      "traits": {
        "smithy.api#documentation": "<p>Describes the DataStore configuration for an API for a code generation job.</p>"
      }
    },
```

## Options / Props

### ActionParameters

- Kind: structure
- Represents the event action configuration for an element of a `Component` or `ComponentChild`. Use for the workflow feature in Amplify Studio that allows you to bind events and actions to components. `ActionParameters` defines the action that is performed when an event occurs on the component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The type of navigation action. Valid values are `url` and `anchor`. This value is required for a navigation action. |
| `url` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The URL to the location to open. Specify this value for a navigation action. |
| `anchor` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The HTML anchor link to the location to open. Specify this value for a navigation action. |
| `target` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The element within the same component to modify when the action occurs. |
| `global` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | Specifies whether the user should be signed out globally. Specify this value for an auth sign out action. |
| `model` | string | no |  | The name of the data model. Use when the action performs an operation on an Amplify DataStore model. |
| `id` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The unique ID of the component that the `ActionParameters` apply to. |
| `fields` | map<string, [ComponentProperty](shapes-1.md#componentproperty)> | no |  | A dictionary of key-value pairs mapping Amplify Studio properties to fields in a data model. Use when the action performs an operation on an Amplify DataStore model. |
| `state` | [MutationActionSetStateParameter](shapes-1.md#mutationactionsetstateparameter) | no |  | A key-value pair that specifies the state property name and its initial value. |

### ApiConfiguration

- Kind: union
- Describes the API configuration for a code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `graphQLConfig` | [GraphQLRenderConfig](shapes-1.md#graphqlrenderconfig) | no |  | The configuration for an application using GraphQL APIs. |
| `dataStoreConfig` | [DataStoreRenderConfig](shapes-1.md#datastorerenderconfig) | no |  | The configuration for an application using DataStore APIs. |
| `noApiConfig` | [NoApiRenderConfig](shapes-1.md#noapirenderconfig) | no |  | The configuration for an application with no API being used. |

### CodegenDependency

- Kind: structure
- Dependency package that may be required for the project code to run.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no |  | Name of the dependency package. |
| `supportedVersion` | string | no |  | Indicates the version of the supported dependency package. |
| `isSemVer` | boolean | no |  | Determines if the dependency package is using Semantic versioning. If set to true, it indicates that the dependency package uses Semantic versioning. |
| `reason` | string | no |  | Indicates the reason to include the dependency package in your project code. |

### CodegenFeatureFlags

- Kind: structure
- Describes the feature flags that you can specify for a code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `isRelationshipSupported` | boolean | no |  | Specifes whether a code generation job supports data relationships. |
| `isNonModelSupported` | boolean | no |  | Specifies whether a code generation job supports non models. |

### CodegenGenericDataEnum

- Kind: structure
- Describes the enums in a generic data schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `values` | list<string> | yes |  | The list of enum values in the generic data schema. |

### CodegenGenericDataField

- Kind: structure
- Describes a field in a generic data schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataType` | [CodegenGenericDataFieldDataType](shapes-1.md#codegengenericdatafielddatatype) | yes |  | The data type for the generic data field. |
| `dataTypeValue` | string | yes |  | The value of the data type for the generic data field. |
| `required` | boolean | yes |  | Specifies whether the generic data field is required. |
| `readOnly` | boolean | yes |  | Specifies whether the generic data field is read-only. |
| `isArray` | boolean | yes |  | Specifies whether the generic data field is an array. |
| `relationship` | [CodegenGenericDataRelationshipType](shapes-1.md#codegengenericdatarelationshiptype) | no |  | The relationship of the generic data schema. |

### CodegenGenericDataFieldDataType

- Kind: enum

| Value | Description |
|---|---|
| `ID` |  |
| `String` |  |
| `Int` |  |
| `Float` |  |
| `AWSDate` |  |
| `AWSTime` |  |
| `AWSDateTime` |  |
| `AWSTimestamp` |  |
| `AWSEmail` |  |
| `AWSURL` |  |
| `AWSIPAddress` |  |
| `Boolean` |  |
| `AWSJSON` |  |
| `AWSPhone` |  |
| `Enum` |  |
| `Model` |  |
| `NonModel` |  |

### CodegenGenericDataModel

- Kind: structure
- Describes a model in a generic data schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | map<string, [CodegenGenericDataField](shapes-1.md#codegengenericdatafield)> | yes |  | The fields in the generic data model. |
| `isJoinTable` | boolean | no |  | Specifies whether the generic data model is a join table. |
| `primaryKeys` | list<string> | yes |  | The primary keys of the generic data model. |

### CodegenGenericDataNonModel

- Kind: structure
- Describes a non-model in a generic data schema.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fields` | map<string, [CodegenGenericDataField](shapes-1.md#codegengenericdatafield)> | yes |  | The fields in a generic data schema non model. |

### CodegenGenericDataRelationshipType

- Kind: structure
- Describes the relationship between generic data models.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | [GenericDataRelationshipType](shapes-1.md#genericdatarelationshiptype) | yes |  | The data relationship type. |
| `relatedModelName` | string | yes |  | The name of the related model in the data relationship. |
| `relatedModelFields` | list<string> | no |  | The related model fields in the data relationship. |
| `canUnlinkAssociatedModel` | boolean | no |  | Specifies whether the relationship can unlink the associated model. |
| `relatedJoinFieldName` | string | no |  | The name of the related join field in the data relationship. |
| `relatedJoinTableName` | string | no |  | The name of the related join table in the data relationship. |
| `belongsToFieldOnRelatedModel` | string | no |  | The value of the `belongsTo` field on the related data model. |
| `associatedFields` | list<string> | no |  | The associated fields of the data relationship. |
| `isHasManyIndex` | boolean | no |  | Specifies whether the `@index` directive is supported for a `hasMany` data relationship. |

### CodegenJob

- Kind: structure
- Describes the configuration for a code generation job that is associated with an Amplify app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | yes |  | The unique ID for the code generation job. |
| `appId` | string | yes | length 1..20; pattern `^d[a-z0-9]+$` | The ID of the Amplify app associated with the code generation job. |
| `environmentName` | string | yes |  | The name of the backend environment associated with the code generation job. |
| `renderConfig` | [CodegenJobRenderConfig](shapes-1.md#codegenjobrenderconfig) | no |  |  |
| `genericDataSchema` | [CodegenJobGenericDataSchema](shapes-1.md#codegenjobgenericdataschema) | no |  |  |
| `autoGenerateForms` | boolean | no |  | Specifies whether to autogenerate forms in the code generation job. |
| `features` | [CodegenFeatureFlags](shapes-1.md#codegenfeatureflags) | no |  |  |
| `status` | [CodegenJobStatus](shapes-1.md#codegenjobstatus) | no |  | The status of the code generation job. |
| `statusMessage` | string | no |  | The customized status message for the code generation job. |
| `asset` | [CodegenJobAsset](shapes-1.md#codegenjobasset) | no |  | The `CodegenJobAsset` to use for the code generation job. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the code generation job. |
| `createdAt` | timestamp | no |  | The time that the code generation job was created. |
| `modifiedAt` | timestamp | no |  | The time that the code generation job was modified. |
| `dependencies` | list<[CodegenDependency](shapes-1.md#codegendependency)> | no |  | Lists the dependency packages that may be required for the project code to run. |

### CodegenJobAsset

- Kind: structure
- Describes an asset for a code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `downloadUrl` | string | no |  | The URL to use to access the asset. |

### CodegenJobGenericDataSchema

- Kind: structure
- Describes the data schema for a code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceType` | [CodegenJobGenericDataSourceType](shapes-1.md#codegenjobgenericdatasourcetype) | yes |  | The type of the data source for the schema. Currently, the only valid value is an Amplify `DataStore`. |
| `models` | map<string, [CodegenGenericDataModel](shapes-1.md#codegengenericdatamodel)> | yes |  | The name of a `CodegenGenericDataModel`. |
| `enums` | map<string, [CodegenGenericDataEnum](shapes-1.md#codegengenericdataenum)> | yes |  | The name of a `CodegenGenericDataEnum`. |
| `nonModels` | map<string, [CodegenGenericDataNonModel](shapes-1.md#codegengenericdatanonmodel)> | yes |  | The name of a `CodegenGenericDataNonModel`. |

### CodegenJobGenericDataSourceType

- Kind: enum

| Value | Description |
|---|---|
| `DataStore` |  |

### CodegenJobRenderConfig

- Kind: union
- Describes the configuration information for rendering the UI component associated with the code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `react` | [ReactStartCodegenJobData](shapes-1.md#reactstartcodegenjobdata) | no |  | The name of the `ReactStartCodegenJobData` object. |

### CodegenJobStatus

- Kind: enum

| Value | Description |
|---|---|
| `in_progress` |  |
| `failed` |  |
| `succeeded` |  |

### CodegenJobSummary

- Kind: structure
- A summary of the basic information about the code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes | length 1..20; pattern `^d[a-z0-9]+$` | The unique ID of the Amplify app associated with the code generation job. |
| `environmentName` | string | yes |  | The name of the backend environment associated with the code generation job. |
| `id` | string | yes |  | The unique ID for the code generation job summary. |
| `createdAt` | timestamp | no |  | The time that the code generation job summary was created. |
| `modifiedAt` | timestamp | no |  | The time that the code generation job summary was modified. |

### Component

- Kind: structure
- Contains the configuration settings for a user interface (UI) element for an Amplify app. A component is configured as a primary, stand-alone UI element. Use `ComponentChild` to configure an instance of a `Component`. A `ComponentChild` instance inherits the configuration of the main `Component`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID of the Amplify app associated with the component. |
| `environmentName` | string | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `sourceId` | string | no |  | The unique ID of the component in its original source system, such as Figma. |
| `id` | string | yes |  | The unique ID of the component. |
| `name` | string | yes | length 1..255 | The name of the component. |
| `componentType` | string | yes | length 1..255 | The type of the component. This can be an Amplify custom UI component or another custom component. |
| `properties` | map<string, [ComponentProperty](shapes-1.md#componentproperty)> | yes |  | Describes the component's properties. You can't specify `tags` as a valid property for `properties`. |
| `children` | list<[ComponentChild](shapes-1.md#componentchild)> | no |  | A list of the component's `ComponentChild` instances. |
| `variants` | list<[ComponentVariant](shapes-1.md#componentvariant)> | yes |  | A list of the component's variants. A variant is a unique style configuration of a main component. |
| `overrides` | map<string, map<string, string>> | yes |  | Describes the component's properties that can be overriden in a customized instance of the component. You can't specify `tags` as a valid property for `overrides`. |
| `bindingProperties` | map<string, [ComponentBindingPropertiesValue](shapes-1.md#componentbindingpropertiesvalue)> | yes |  | The information to connect a component's properties to data at runtime. You can't specify `tags` as a valid property for `bindingProperties`. |
| `collectionProperties` | map<string, [ComponentDataConfiguration](shapes-1.md#componentdataconfiguration)> | no |  | The data binding configuration for the component's properties. Use this for a collection component. You can't specify `tags` as a valid property for `collectionProperties`. |
| `createdAt` | timestamp | yes |  | The time that the component was created. |
| `modifiedAt` | timestamp | no |  | The time that the component was modified. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the component. |
| `events` | map<string, [ComponentEvent](shapes-1.md#componentevent)> | no |  | Describes the events that can be raised on the component. Use for the workflow feature in Amplify Studio that allows you to bind events and actions to components. |
| `schemaVersion` | string | no |  | The schema version of the component when it was imported. |

### ComponentBindingPropertiesValue

- Kind: structure
- Represents the data binding configuration for a component at runtime. You can use `ComponentBindingPropertiesValue` to add exposed properties to a component to allow different values to be entered when a component is reused in different places in an app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The property type. |
| `bindingProperties` | [ComponentBindingPropertiesValueProperties](shapes-1.md#componentbindingpropertiesvalueproperties) | no |  | Describes the properties to customize with data at runtime. |
| `defaultValue` | string | no |  | The default value of the property. |

### ComponentBindingPropertiesValueProperties

- Kind: structure
- Represents the data binding configuration for a specific property using data stored in Amazon Web Services. For Amazon Web Services connected properties, you can bind a property to data stored in an Amazon S3 bucket, an Amplify DataStore model or an authenticated user attribute.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `model` | string | no |  | An Amplify DataStore model. |
| `field` | string | no |  | The field to bind the data to. |
| `predicates` | list<[Predicate](shapes-1.md#predicate)> | no |  | A list of predicates for binding a component's properties to data. |
| `userAttribute` | string | no |  | An authenticated user attribute. |
| `bucket` | string | no |  | An Amazon S3 bucket. |
| `key` | string | no |  | The storage key for an Amazon S3 bucket. |
| `defaultValue` | string | no |  | The default value to assign to the property. |
| `slotName` | string | no |  | The name of a component slot. |

### ComponentChild

- Kind: structure
- A nested UI configuration within a parent `Component`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentType` | string | yes |  | The type of the child component. |
| `name` | string | yes |  | The name of the child component. |
| `properties` | map<string, [ComponentProperty](shapes-1.md#componentproperty)> | yes |  | Describes the properties of the child component. You can't specify `tags` as a valid property for `properties`. |
| `children` | list<[ComponentChild](shapes-1.md#componentchild)> | no |  | The list of `ComponentChild` instances for this component. |
| `events` | map<string, [ComponentEvent](shapes-1.md#componentevent)> | no |  | Describes the events that can be raised on the child component. Use for the workflow feature in Amplify Studio that allows you to bind events and actions to components. |
| `sourceId` | string | no |  | The unique ID of the child component in its original source system, such as Figma. |

### ComponentConditionProperty

- Kind: structure
- Represents a conditional expression to set a component property. Use `ComponentConditionProperty` to set a property to different values conditionally, based on the value of another property.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `property` | string | no |  | The name of the conditional property. |
| `field` | string | no |  | The name of a field. Specify this when the property is a data model. |
| `operator` | string | no |  | The operator to use to perform the evaluation, such as `eq` to represent equals. |
| `operand` | string | no |  | The value of the property to evaluate. |
| `then` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The value to assign to the property if the condition is met. |
| `else` | [ComponentProperty](shapes-1.md#componentproperty) | no |  | The value to assign to the property if the condition is not met. |
| `operandType` | string | no |  | The type of the property to evaluate. |

### ComponentDataConfiguration

- Kind: structure
- Describes the configuration for binding a component's properties to data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `model` | string | yes |  | The name of the data model to use to bind data to a component. |
| `sort` | list<[SortProperty](shapes-1.md#sortproperty)> | no |  | Describes how to sort the component's properties. |
| `predicate` | [Predicate](shapes-1.md#predicate) | no |  | Represents the conditional logic to use when binding data to a component. Use this property to retrieve only a subset of the data in a collection. |
| `identifiers` | list<string> | no |  | A list of IDs to use to bind data to a component. Use this property to bind specifically chosen data, rather than data retrieved from a query. |

### ComponentEvent

- Kind: structure
- Describes the configuration of an event. You can bind an event and a corresponding action to a `Component` or a `ComponentChild`. A button click is an example of an event.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `action` | string | no |  | The action to perform when a specific event is raised. |
| `parameters` | [ActionParameters](shapes-1.md#actionparameters) | no |  | Describes information about the action. |
| `bindingEvent` | string | no |  | Binds an event to an action on a component. When you specify a `bindingEvent`, the event is called when the action is performed. |

### ComponentProperty

- Kind: structure
- Describes the configuration for all of a component's properties. Use `ComponentProperty` to specify the values to render or bind by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The value to assign to the component property. |
| `bindingProperties` | [ComponentPropertyBindingProperties](shapes-1.md#componentpropertybindingproperties) | no |  | The information to bind the component property to data at runtime. |
| `collectionBindingProperties` | [ComponentPropertyBindingProperties](shapes-1.md#componentpropertybindingproperties) | no |  | The information to bind the component property to data at runtime. Use this for collection components. |
| `defaultValue` | string | no |  | The default value to assign to the component property. |
| `model` | string | no |  | The data model to use to assign a value to the component property. |
| `bindings` | map<string, [FormBindingElement](shapes-1.md#formbindingelement)> | no |  | The information to bind the component property to form data. |
| `event` | string | no |  | An event that occurs in your app. Use this for workflow data binding. |
| `userAttribute` | string | no |  | An authenticated user attribute to use to assign a value to the component property. |
| `concat` | list<[ComponentProperty](shapes-1.md#componentproperty)> | no |  | A list of component properties to concatenate to create the value to assign to this component property. |
| `condition` | [ComponentConditionProperty](shapes-1.md#componentconditionproperty) | no |  | The conditional expression to use to assign a value to the component property. |
| `configured` | boolean | no |  | Specifies whether the user configured the property in Amplify Studio after importing it. |
| `type` | string | no |  | The component type. |
| `importedValue` | string | no |  | The default value assigned to the property when the component is imported into an app. |
| `componentName` | string | no |  | The name of the component that is affected by an event. |
| `property` | string | no |  | The name of the component's property that is affected by an event. |

### ComponentPropertyBindingProperties

- Kind: structure
- Associates a component property to a binding property. This enables exposed properties on the top level component to propagate data to the component's property values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `property` | string | yes |  | The component property to bind to the data field. |
| `field` | string | no |  | The data field to bind the property to. |

### ComponentSummary

- Kind: structure
- Contains a summary of a component. This is a read-only data type that is returned by `ListComponents`.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID of the Amplify app associated with the component. |
| `environmentName` | string | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | yes |  | The unique ID of the component. |
| `name` | string | yes | length 1..255 | The name of the component. |
| `componentType` | string | yes | length 1..255 | The component type. |

### ComponentVariant

- Kind: structure
- Describes the style configuration of a unique variation of a main component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `variantValues` | map<string, string> | no |  | The combination of variants that comprise this variant. You can't specify `tags` as a valid property for `variantValues`. |
| `overrides` | map<string, map<string, string>> | no |  | The properties of the component variant that can be overriden when customizing an instance of the component. You can't specify `tags` as a valid property for `overrides`. |

### CreateComponentData

- Kind: structure
- Represents all of the information that is required to create a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255 | The name of the component |
| `sourceId` | string | no |  | The unique ID of the component in its original source system, such as Figma. |
| `componentType` | string | yes | length 1..255 | The component type. This can be an Amplify custom UI component or another custom component. |
| `properties` | map<string, [ComponentProperty](shapes-1.md#componentproperty)> | yes |  | Describes the component's properties. |
| `children` | list<[ComponentChild](shapes-1.md#componentchild)> | no |  | A list of child components that are instances of the main component. |
| `variants` | list<[ComponentVariant](shapes-1.md#componentvariant)> | yes |  | A list of the unique variants of this component. |
| `overrides` | map<string, map<string, string>> | yes |  | Describes the component properties that can be overriden to customize an instance of the component. |
| `bindingProperties` | map<string, [ComponentBindingPropertiesValue](shapes-1.md#componentbindingpropertiesvalue)> | yes |  | The data binding information for the component's properties. |
| `collectionProperties` | map<string, [ComponentDataConfiguration](shapes-1.md#componentdataconfiguration)> | no |  | The data binding configuration for customizing a component's properties. Use this for a collection component. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the component data. |
| `events` | map<string, [ComponentEvent](shapes-1.md#componentevent)> | no |  | The event configuration for the component. Use for the workflow feature in Amplify Studio that allows you to bind events and actions to components. |
| `schemaVersion` | string | no |  | The schema version of the component when it was imported. |

### CreateFormData

- Kind: structure
- Represents all of the information that is required to create a form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255 | The name of the form. |
| `dataType` | [FormDataTypeConfig](shapes-1.md#formdatatypeconfig) | yes |  | The type of data source to use to create the form. |
| `formActionType` | [FormActionType](shapes-1.md#formactiontype) | yes |  | Specifies whether to perform a create or update action on the form. |
| `fields` | map<string, [FieldConfig](shapes-1.md#fieldconfig)> | yes |  | The configuration information for the form's fields. |
| `style` | [FormStyle](shapes-1.md#formstyle) | yes |  | The configuration for the form's style. |
| `sectionalElements` | map<string, [SectionalElement](shapes-1.md#sectionalelement)> | yes |  | The configuration information for the visual helper elements for the form. These elements are not associated with any data. |
| `schemaVersion` | string | yes |  | The schema version of the form. |
| `cta` | [FormCTA](shapes-1.md#formcta) | no |  | The `FormCTA` object that stores the call to action configuration for the form. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the form data. |
| `labelDecorator` | string | no |  | Specifies an icon or decoration to display on the form. |

### CreateThemeData

- Kind: structure
- Represents all of the information that is required to create a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | yes | length 1..255 | The name of the theme. |
| `values` | list<[ThemeValues](shapes-1.md#themevalues)> | yes |  | A list of key-value pairs that deﬁnes the properties of the theme. |
| `overrides` | list<[ThemeValues](shapes-1.md#themevalues)> | no |  | Describes the properties that can be overriden to customize an instance of the theme. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the theme data. |

### DataStoreRenderConfig

- Kind: structure
- Describes the DataStore configuration for an API for a code generation job.

(no members)

### ExchangeCodeForTokenRequestBody

- Kind: structure
- Describes the configuration of a request to exchange an access code for a token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `code` | string | yes | sensitive | The access code to send in the request. |
| `redirectUri` | string | yes |  | The location of the application that will receive the access code. |
| `clientId` | string | no | sensitive | The ID of the client to request the token from. |

### FieldConfig

- Kind: structure
- Describes the configuration information for a field in a table.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `label` | string | no |  | The label for the field. |
| `position` | [FieldPosition](shapes-1.md#fieldposition) | no |  | Specifies the field position. |
| `excluded` | boolean | no |  | Specifies whether to hide a field. |
| `inputType` | [FieldInputConfig](shapes-1.md#fieldinputconfig) | no |  | Describes the configuration for the default input value to display for a field. |
| `validations` | list<[FieldValidationConfiguration](shapes-1.md#fieldvalidationconfiguration)> | no |  | The validations to perform on the value in the field. |

### FieldInputConfig

- Kind: structure
- Describes the configuration for the default input values to display for a field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The input type for the field. |
| `required` | boolean | no |  | Specifies a field that requires input. |
| `readOnly` | boolean | no |  | Specifies a read only field. |
| `placeholder` | string | no |  | The text to display as a placeholder for the field. |
| `defaultValue` | string | no |  | The default value for the field. |
| `descriptiveText` | string | no |  | The text to display to describe the field. |
| `defaultChecked` | boolean | no |  | Specifies whether a field has a default value. |
| `defaultCountryCode` | string | no |  | The default country code for a phone number. |
| `valueMappings` | [ValueMappings](shapes-1.md#valuemappings) | no |  | The information to use to customize the input fields with data at runtime. |
| `name` | string | no |  | The name of the field. |
| `minValue` | float | no |  | The minimum value to display for the field. |
| `maxValue` | float | no |  | The maximum value to display for the field. |
| `step` | float | no |  | The stepping increment for a numeric value in a field. |
| `value` | string | no |  | The value for the field. |
| `isArray` | boolean | no |  | Specifies whether to render the field as an array. This property is ignored if the `dataSourceType` for the form is a Data Store. |
| `fileUploaderConfig` | [FileUploaderFieldConfig](shapes-1.md#fileuploaderfieldconfig) | no |  | The configuration for the file uploader field. |

### FieldPosition

- Kind: union
- Describes the field position.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `fixed` | [FixedPosition](shapes-1.md#fixedposition) | no |  | The field position is fixed and doesn't change in relation to other fields. |
| `rightOf` | string | no |  | The field position is to the right of the field specified by the string. |
| `below` | string | no |  | The field position is below the field specified by the string. |

### FieldValidationConfiguration

- Kind: structure
- Describes the validation configuration for a field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The validation to perform on an object type. |
| `strValues` | list<string> | no |  | The validation to perform on a string value. |
| `numValues` | list<integer> | no |  | The validation to perform on a number value. |
| `validationMessage` | string | no |  | The validation message to display. |

### FileUploaderFieldConfig

- Kind: structure
- Describes the configuration for the file uploader field.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `accessLevel` | [StorageAccessLevel](shapes-1.md#storageaccesslevel) | yes |  | The access level to assign to the uploaded files in the Amazon S3 bucket where they are stored. The valid values for this property are `private`, `protected`, or `public`. For detailed information about the permissions associated with each access level, see [File access levels](https://docs.amplify.aws/lib/storage/configureaccess/q/platform/js/) in the Amplify documentation. |
| `acceptedFileTypes` | list<string> | yes |  | The file types that are allowed to be uploaded by the file uploader. Provide this information in an array of strings specifying the valid file extensions. |
| `showThumbnails` | boolean | no |  | Specifies whether to display or hide the image preview after selecting a file for upload. The default value is `true` to display the image preview. |
| `isResumable` | boolean | no |  | Allows the file upload operation to be paused and resumed. The default value is `false`.<br>When `isResumable` is set to `true`, the file uploader uses a multipart upload to break the files into chunks before upload. The progress of the upload isn't continuous, because the file uploader uploads a chunk at a time. |
| `maxFileCount` | integer | no |  | Specifies the maximum number of files that can be selected to upload. The default value is an unlimited number of files. |
| `maxSize` | integer | no |  | The maximum file size in bytes that the file uploader will accept. The default value is an unlimited file size. |

### FixedPosition

- Kind: enum

| Value | Description |
|---|---|
| `first` |  |

### Form

- Kind: structure
- Contains the configuration settings for a `Form` user interface (UI) element for an Amplify app. A form is a component you can add to your project by specifying a data source as the default configuration for the form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID of the Amplify app associated with the form. |
| `environmentName` | string | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | yes |  | The unique ID of the form. |
| `name` | string | yes | length 1..255 | The name of the form. |
| `formActionType` | [FormActionType](shapes-1.md#formactiontype) | yes |  | The operation to perform on the specified form. |
| `style` | [FormStyle](shapes-1.md#formstyle) | yes |  | Stores the configuration for the form's style. |
| `dataType` | [FormDataTypeConfig](shapes-1.md#formdatatypeconfig) | yes |  | The type of data source to use to create the form. |
| `fields` | map<string, [FieldConfig](shapes-1.md#fieldconfig)> | yes |  | Stores the information about the form's fields. |
| `sectionalElements` | map<string, [SectionalElement](shapes-1.md#sectionalelement)> | yes |  | Stores the visual helper elements for the form that are not associated with any data. |
| `schemaVersion` | string | yes |  | The schema version of the form when it was imported. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the form. |
| `cta` | [FormCTA](shapes-1.md#formcta) | no |  | Stores the call to action configuration for the form. |
| `labelDecorator` | string | no |  | Specifies an icon or decoration to display on the form. |

### FormActionType

- Kind: enum

| Value | Description |
|---|---|
| `create` |  |
| `update` |  |

### FormBindingElement

- Kind: structure
- Describes how to bind a component property to form data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `element` | string | yes |  | The name of the component to retrieve a value from. |
| `property` | string | yes |  | The property to retrieve a value from. |

### FormButton

- Kind: structure
- Describes the configuration for a button UI element that is a part of a form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `excluded` | boolean | no |  | Specifies whether the button is visible on the form. |
| `children` | string | no |  | Describes the button's properties. |
| `position` | [FieldPosition](shapes-1.md#fieldposition) | no |  | The position of the button. |

### FormButtonsPosition

- Kind: enum

| Value | Description |
|---|---|
| `top` |  |
| `bottom` |  |
| `top_and_bottom` |  |

### FormCTA

- Kind: structure
- Describes the call to action button configuration for the form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `position` | [FormButtonsPosition](shapes-1.md#formbuttonsposition) | no |  | The position of the button. |
| `clear` | [FormButton](shapes-1.md#formbutton) | no |  | Displays a clear button. |
| `cancel` | [FormButton](shapes-1.md#formbutton) | no |  | Displays a cancel button. |
| `submit` | [FormButton](shapes-1.md#formbutton) | no |  | Displays a submit button. |

### FormDataTypeConfig

- Kind: structure
- Describes the data type configuration for the data source associated with a form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `dataSourceType` | string | yes |  | The data source type, either an Amplify DataStore model or a custom data type. |
| `dataTypeName` | string | yes |  | The unique name of the data type you are using as the data source for the form. |

### FormInputBindingPropertiesValue

- Kind: structure
- Represents the data binding configuration for a form's input fields at runtime.You can use `FormInputBindingPropertiesValue` to add exposed properties to a form to allow different values to be entered when a form is reused in different places in an app.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | no |  | The property type. |
| `bindingProperties` | [FormInputBindingPropertiesValueProperties](shapes-1.md#forminputbindingpropertiesvalueproperties) | no |  | Describes the properties to customize with data at runtime. |

### FormInputBindingPropertiesValueProperties

- Kind: structure
- Represents the data binding configuration for a specific property using data stored in Amazon Web Services. For Amazon Web Services connected properties, you can bind a property to data stored in an Amplify DataStore model.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `model` | string | no |  | An Amplify DataStore model. |

### FormInputValueProperty

- Kind: structure
- Describes the configuration for an input field on a form. Use `FormInputValueProperty` to specify the values to render or bind by default.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The value to assign to the input field. |
| `bindingProperties` | [FormInputValuePropertyBindingProperties](shapes-1.md#forminputvaluepropertybindingproperties) | no |  | The information to bind fields to data at runtime. |
| `concat` | list<[FormInputValueProperty](shapes-1.md#forminputvalueproperty)> | no |  | A list of form properties to concatenate to create the value to assign to this field property. |

### FormInputValuePropertyBindingProperties

- Kind: structure
- Associates a form property to a binding property. This enables exposed properties on the top level form to propagate data to the form's property values.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `property` | string | yes |  | The form property to bind to the data field. |
| `field` | string | no |  | The data field to bind the property to. |

### FormStyle

- Kind: structure
- Describes the configuration for the form's style.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `horizontalGap` | [FormStyleConfig](shapes-1.md#formstyleconfig) | no |  | The spacing for the horizontal gap. |
| `verticalGap` | [FormStyleConfig](shapes-1.md#formstyleconfig) | no |  | The spacing for the vertical gap. |
| `outerPadding` | [FormStyleConfig](shapes-1.md#formstyleconfig) | no |  | The size of the outer padding for the form. |

### FormStyleConfig

- Kind: union
- Describes the configuration settings for the form's style properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `tokenReference` | string | no |  | A reference to a design token to use to bind the form's style properties to an existing theme. |
| `value` | string | no |  | The value of the style setting. |

### FormSummary

- Kind: structure
- Describes the basic information about a form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID for the app associated with the form summary. |
| `dataType` | [FormDataTypeConfig](shapes-1.md#formdatatypeconfig) | yes |  | The form's data source type. |
| `environmentName` | string | yes |  | The name of the backend environment that is part of the Amplify app. |
| `formActionType` | [FormActionType](shapes-1.md#formactiontype) | yes |  | The type of operation to perform on the form. |
| `id` | string | yes |  | The ID of the form. |
| `name` | string | yes | length 1..255 | The name of the form. |

### GenericDataRelationshipType

- Kind: enum

| Value | Description |
|---|---|
| `HAS_MANY` |  |
| `HAS_ONE` |  |
| `BELONGS_TO` |  |

### GraphQLRenderConfig

- Kind: structure
- Describes the GraphQL configuration for an API for a code generation job.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `typesFilePath` | string | yes |  | The path to the GraphQL types file, relative to the component output directory. |
| `queriesFilePath` | string | yes |  | The path to the GraphQL queries file, relative to the component output directory. |
| `mutationsFilePath` | string | yes |  | The path to the GraphQL mutations file, relative to the component output directory. |
| `subscriptionsFilePath` | string | yes |  | The path to the GraphQL subscriptions file, relative to the component output directory. |
| `fragmentsFilePath` | string | yes |  | The path to the GraphQL fragments file, relative to the component output directory. |

### InternalServerException

- Kind: structure (error, server, HTTP 500)
- An internal error has occurred. Please retry your request.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### InvalidParameterException

- Kind: structure (error, client, HTTP 400)
- An invalid or out-of-range value was supplied for the input parameter.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### JSModule

- Kind: enum

| Value | Description |
|---|---|
| `es2020` |  |
| `esnext` |  |

### JSScript

- Kind: enum

| Value | Description |
|---|---|
| `jsx` |  |
| `tsx` |  |
| `js` |  |

### JSTarget

- Kind: enum

| Value | Description |
|---|---|
| `es2015` |  |
| `es2020` |  |

### MutationActionSetStateParameter

- Kind: structure
- Represents the state configuration when an action modifies a property of another element within the same component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `componentName` | string | yes |  | The name of the component that is being modified. |
| `property` | string | yes |  | The name of the component property to apply the state configuration to. |
| `set` | [ComponentProperty](shapes-1.md#componentproperty) | yes |  | The state configuration to assign to the property. |

### NoApiRenderConfig

- Kind: structure
- Describes the configuration for an application with no API being used.

(no members)

### Predicate

- Kind: structure
- Stores information for generating Amplify DataStore queries. Use a `Predicate` to retrieve a subset of the data in a collection.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `or` | list<[Predicate](shapes-1.md#predicate)> | no |  | A list of predicates to combine logically. |
| `and` | list<[Predicate](shapes-1.md#predicate)> | no |  | A list of predicates to combine logically. |
| `field` | string | no |  | The field to query. |
| `operator` | string | no |  | The operator to use to perform the evaluation. |
| `operand` | string | no |  | The value to use when performing the evaluation. |
| `operandType` | string | no | pattern `^boolean\|string\|number$` | The type of value to use when performing the evaluation. |

### PutMetadataFlagBody

- Kind: structure
- Stores the metadata information about a feature on a form.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `newValue` | string | yes |  | The new information to store. |

### ReactStartCodegenJobData

- Kind: structure
- Describes the code generation job configuration for a React project.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `module` | [JSModule](shapes-1.md#jsmodule) | no |  | The JavaScript module type. |
| `target` | [JSTarget](shapes-1.md#jstarget) | no |  | The ECMAScript specification to use. |
| `script` | [JSScript](shapes-1.md#jsscript) | no |  | The file type to use for a JavaScript project. |
| `renderTypeDeclarations` | boolean | no | model default `false` | Specifies whether the code generation job should render type declaration files. |
| `inlineSourceMap` | boolean | no | model default `false` | Specifies whether the code generation job should render inline source maps. |
| `apiConfiguration` | [ApiConfiguration](shapes-1.md#apiconfiguration) | no |  | The API configuration for the code generation job. |
| `dependencies` | map<string, string> | no |  | Lists the dependency packages that may be required for the project code to run. |

### RefreshTokenRequestBody

- Kind: structure
- Describes a refresh token.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `token` | string | yes | sensitive | The token to use to refresh a previously issued access token that might have expired. |
| `clientId` | string | no | sensitive | The ID of the client to request the token from. |

### ResourceConflictException

- Kind: structure (error, client, HTTP 409)
- The resource specified in the request conflicts with an existing resource.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### ResourceNotFoundException

- Kind: structure (error, client, HTTP 404)
- The requested resource does not exist, or access was denied.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SectionalElement

- Kind: structure
- Stores the configuration information for a visual helper element for a form. A sectional element can be a header, a text block, or a divider. These elements are static and not associated with any data.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `type` | string | yes |  | The type of sectional element. Valid values are `Heading`, `Text`, and `Divider`. |
| `position` | [FieldPosition](shapes-1.md#fieldposition) | no |  | Specifies the position of the text in a field for a `Text` sectional element. |
| `text` | string | no |  | The text for a `Text` sectional element. |
| `level` | integer | no |  | Specifies the size of the font for a `Heading` sectional element. Valid values are `1 \| 2 \| 3 \| 4 \| 5 \| 6`. |
| `orientation` | string | no |  | Specifies the orientation for a `Divider` sectional element. Valid values are `horizontal` or `vertical`. |
| `excluded` | boolean | no |  | Excludes a sectional element that was generated by default for a specified data model. |

### ServiceQuotaExceededException

- Kind: structure (error, client, HTTP 402)
- You exceeded your service quota. Service quotas, also referred to as limits, are the maximum number of service resources or operations for your Amazon Web Services account.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### SortDirection

- Kind: enum

| Value | Description |
|---|---|
| `ASC` |  |
| `DESC` |  |

### SortProperty

- Kind: structure
- Describes how to sort the data that you bind to a component.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `field` | string | yes |  | The field to perform the sort on. |
| `direction` | [SortDirection](shapes-1.md#sortdirection) | yes |  | The direction of the sort, either ascending or descending. |

### StartCodegenJobData

- Kind: structure
- The code generation job resource configuration.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `renderConfig` | [CodegenJobRenderConfig](shapes-1.md#codegenjobrenderconfig) | yes |  | The code generation configuration for the codegen job. |
| `genericDataSchema` | [CodegenJobGenericDataSchema](shapes-1.md#codegenjobgenericdataschema) | no |  | The data schema to use for a code generation job. |
| `autoGenerateForms` | boolean | no |  | Specifies whether to autogenerate forms in the code generation job. |
| `features` | [CodegenFeatureFlags](shapes-1.md#codegenfeatureflags) | no |  | The feature flags for a code generation job. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the code generation job data. |

### StorageAccessLevel

- Kind: enum

| Value | Description |
|---|---|
| `public` |  |
| `protected` |  |
| `private` |  |

### Theme

- Kind: structure
- A theme is a collection of style settings that apply globally to the components associated with an Amplify application.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID for the Amplify app associated with the theme. |
| `environmentName` | string | yes |  | The name of the backend environment that is a part of the Amplify app. |
| `id` | string | yes |  | The ID for the theme. |
| `name` | string | yes | length 1..255 | The name of the theme. |
| `createdAt` | timestamp | yes |  | The time that the theme was created. |
| `modifiedAt` | timestamp | no |  | The time that the theme was modified. |
| `values` | list<[ThemeValues](shapes-1.md#themevalues)> | yes |  | A list of key-value pairs that defines the properties of the theme. |
| `overrides` | list<[ThemeValues](shapes-1.md#themevalues)> | no |  | Describes the properties that can be overriden to customize a theme. |
| `tags` | map<string, string> | no |  | One or more key-value pairs to use when tagging the theme. |

### ThemeSummary

- Kind: structure
- Describes the basic information about a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `appId` | string | yes |  | The unique ID for the app associated with the theme summary. |
| `environmentName` | string | yes |  | The name of the backend environment that is part of the Amplify app. |
| `id` | string | yes |  | The ID of the theme. |
| `name` | string | yes | length 1..255 | The name of the theme. |

### ThemeValue

- Kind: structure
- Describes the configuration of a theme's properties.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `value` | string | no |  | The value of a theme property. |
| `children` | list<[ThemeValues](shapes-1.md#themevalues)> | no |  | A list of key-value pairs that define the theme's properties. |

### ThemeValues

- Kind: structure
- A key-value pair that defines a property of a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `key` | string | no |  | The name of the property. |
| `value` | [ThemeValue](shapes-1.md#themevalue) | no |  | The value of the property. |

### ThrottlingException

- Kind: structure (error, client, HTTP 429)
- The request was denied due to request throttling.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UnauthorizedException

- Kind: structure (error, client, HTTP 401)
- You don't have permission to perform this operation.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `message` | string | no |  |  |

### UpdateComponentData

- Kind: structure
- Updates and saves all of the information about a component, based on component ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique ID of the component to update. |
| `name` | string | no | length 1..255 | The name of the component to update. |
| `sourceId` | string | no |  | The unique ID of the component in its original source system, such as Figma. |
| `componentType` | string | no | length 1..255 | The type of the component. This can be an Amplify custom UI component or another custom component. |
| `properties` | map<string, [ComponentProperty](shapes-1.md#componentproperty)> | no |  | Describes the component's properties. |
| `children` | list<[ComponentChild](shapes-1.md#componentchild)> | no |  | The components that are instances of the main component. |
| `variants` | list<[ComponentVariant](shapes-1.md#componentvariant)> | no |  | A list of the unique variants of the main component being updated. |
| `overrides` | map<string, map<string, string>> | no |  | Describes the properties that can be overriden to customize the component. |
| `bindingProperties` | map<string, [ComponentBindingPropertiesValue](shapes-1.md#componentbindingpropertiesvalue)> | no |  | The data binding information for the component's properties. |
| `collectionProperties` | map<string, [ComponentDataConfiguration](shapes-1.md#componentdataconfiguration)> | no |  | The configuration for binding a component's properties to a data model. Use this for a collection component. |
| `events` | map<string, [ComponentEvent](shapes-1.md#componentevent)> | no |  | The event configuration for the component. Use for the workflow feature in Amplify Studio that allows you to bind events and actions to components. |
| `schemaVersion` | string | no |  | The schema version of the component when it was imported. |

### UpdateFormData

- Kind: structure
- Updates and saves all of the information about a form, based on form ID.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `name` | string | no | length 1..255 | The name of the form. |
| `dataType` | [FormDataTypeConfig](shapes-1.md#formdatatypeconfig) | no |  | The type of data source to use to create the form. |
| `formActionType` | [FormActionType](shapes-1.md#formactiontype) | no |  | Specifies whether to perform a create or update action on the form. |
| `fields` | map<string, [FieldConfig](shapes-1.md#fieldconfig)> | no |  | The configuration information for the form's fields. |
| `style` | [FormStyle](shapes-1.md#formstyle) | no |  | The configuration for the form's style. |
| `sectionalElements` | map<string, [SectionalElement](shapes-1.md#sectionalelement)> | no |  | The configuration information for the visual helper elements for the form. These elements are not associated with any data. |
| `schemaVersion` | string | no |  | The schema version of the form. |
| `cta` | [FormCTA](shapes-1.md#formcta) | no |  | The `FormCTA` object that stores the call to action configuration for the form. |
| `labelDecorator` | string | no |  | Specifies an icon or decoration to display on the form. |

### UpdateThemeData

- Kind: structure
- Saves the data binding information for a theme.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `id` | string | no |  | The unique ID of the theme to update. |
| `name` | string | no | length 1..255 | The name of the theme to update. |
| `values` | list<[ThemeValues](shapes-1.md#themevalues)> | yes |  | A list of key-value pairs that define the theme's properties. |
| `overrides` | list<[ThemeValues](shapes-1.md#themevalues)> | no |  | Describes the properties that can be overriden to customize the theme. |

### ValueMapping

- Kind: structure
- Associates a complex object with a display value. Use `ValueMapping` to store how to represent complex objects when they are displayed.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `displayValue` | [FormInputValueProperty](shapes-1.md#forminputvalueproperty) | no |  | The value to display for the complex object. |
| `value` | [FormInputValueProperty](shapes-1.md#forminputvalueproperty) | yes |  | The complex object. |

### ValueMappings

- Kind: structure
- Represents the data binding configuration for a value map.

| Name | Type | Required | Constraints | Description |
|---|---|---|---|---|
| `values` | list<[ValueMapping](shapes-1.md#valuemapping)> | yes |  | The value and display value pairs. |
| `bindingProperties` | map<string, [FormInputBindingPropertiesValue](shapes-1.md#forminputbindingpropertiesvalue)> | no |  | The information to bind fields to data at runtime. |

## Notes

- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/amplifyuibuilder/service/2021-08-11/amplifyuibuilder-2021-08-11.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30).

## Related

- [README](README.md)
