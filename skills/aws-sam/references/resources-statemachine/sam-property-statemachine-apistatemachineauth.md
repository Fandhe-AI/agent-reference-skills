---
source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-apistatemachineauth.html
---

# ApiStateMachineAuth

## Signature / Usage

Configures authorization at the event level, for a specific API, path, and method.

### Syntax

To declare this entity in your AWS Serverless Application Model (AWS SAM) template, use the following syntax.

#### YAML

Adapted (not in the official docs): the source Markdown twin wraps 4 placeholder values in this code in double curly braces (`{{...}}`); the braces are removed and only the values are kept.

```yaml
  ApiKeyRequired: Boolean
  AuthorizationScopes: List
  Authorizer: String
  ResourcePolicy: ResourcePolicyStatement
```

### Examples

#### StateMachine-Auth

The following example specifies authorization at the state machine level.

##### YAML

```yaml
Auth:
  ApiKeyRequired: true
  Authorizer: NONE
```

## Options / Props

| Name | Type | Required | Default | Description |
| --- | --- | --- | --- | --- |
| `ApiKeyRequired` | Boolean | No | — | Requires an API key for this API, path, and method.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `AuthorizationScopes` | List | No | — | The authorization scopes to apply to this API, path, and method.<br>The scopes that you specify will override any scopes applied by the `DefaultAuthorizer` property if you have specified it.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `Authorizer` | String | No | — | The `Authorizer` for a specific state machine.<br>If you have specified a global authorizer for the API and want to make this state machine public, override the global authorizer by setting `Authorizer` to `NONE`.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |
| `ResourcePolicy` | [ResourcePolicyStatement](https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-resourcepolicystatement.html) | No | — | Configure the resource policy for this API and path.<br>*CloudFormation compatibility*: This property is unique to AWS SAM and doesn't have an CloudFormation equivalent. |

## Notes

- Source: https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-apistatemachineauth.html (Markdown twin https://docs.aws.amazon.com/serverless-application-model/latest/developerguide/sam-property-statemachine-apistatemachineauth.md; retrieved 2026-12-24; guide Document history latest entry 2026-11-20)
- Links that the Markdown twin adds inside code blocks were removed to match the rendered page.
- Adapted from the official docs: the source Markdown twin wraps 4 placeholder values in the code on this page in double curly braces (for example `{{Boolean}}`); only the braces were removed, leaving the values unchanged.

## Related

- [resources-statemachine](./README.md)
- [ResourcePolicyStatement](./sam-property-statemachine-resourcepolicystatement.md)
