---
source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json
---

# Amazon Lex Model Building Service operations (lex-model-building-service) (part 2/2)

## Signature / Usage

Operations of `lex-model-building-service` (sdkId `Lex Model Building Service`, protocol `restJson1`), from the Smithy model. Nested types link to `shapes-N.md`.

## Options / Props

### `PutIntent`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates an intent or replaces an existing intent.<br>To define the interaction between the user and your bot, you use one or more intents. For a pizza ordering bot, for example, you would create an `OrderPizza` intent.<br>To create an intent or replace an existing intent, you must provide the following:<br>- Intent name. For example, `OrderPizza`.<br>- Sample utterances. For example, "Can I order a pizza, please." and "I want to order a pizza."<br>- Information to be gathered. You specify slot types for the information that your bot will request from the user. You can specify standard slot types, such as a date or a time, or custom slot types such as the size and crust of a pizza.<br>- How the intent will be fulfilled. You can provide a Lambda function or configure the intent to return the intent information to the client application. If you use a Lambda function, when all of the intent information is available, Amazon Lex invokes your Lambda function. If you configure your intent to return the intent information to the client application.<br>You can specify other optional information in the request, such as:<br>- A confirmation prompt to ask the user to confirm an intent. For example, "Shall I order your pizza?"<br>- A conclusion statement to send to the user after the intent has been fulfilled. For example, "I placed your pizza order."<br>- A follow-up prompt that asks the user for additional activity. For example, asking "Do you want to order a drink with your pizza?"<br>If you specify an existing intent name to update the intent, Amazon Lex replaces the values in the `$LATEST` version of the intent with the values in the request. Amazon Lex removes fields that you don't provide in the request. If you don't specify the required fields, Amazon Lex throws an exception. When you update the `$LATEST` version of an intent, the `status` field of any bot that uses the `$LATEST` version of the intent is set to `NOT_BUILT`.<br>For more information, see how-it-works.<br>This operation requires permissions for the `lex:PutIntent` action.
- HTTP: `PUT /intents/{name}/versions/$LATEST` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `put_intent` (client `lex-models`)
- IAM actions: `lex:PutIntent`

Request (`PutIntentRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. The name is not case sensitive.<br>The name can't match a built-in intent name, or a built-in intent name with "AMAZON." removed. For example, because there is a built-in intent called `AMAZON.HelpIntent`, you can't create a custom intent called `HelpIntent`.<br>For a list of built-in intents, see [Standard Built-in Intents](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/standard-intents) in the Alexa Skills Kit. |
| `description` | string | body | no | length 0..200 | A description of the intent. |
| `slots` | list<[Slot](shapes-1.md#slot)> | body | no | length 0..100 | An array of intent slots. At runtime, Amazon Lex elicits required slot values from the user using prompts defined in the slots. For more information, see how-it-works. |
| `sampleUtterances` | list<string> | body | no | length 0..1500 | An array of utterances (strings) that a user might say to signal the intent. For example, "I want {PizzaSize} pizza", "Order {Quantity} {PizzaSize} pizzas".<br>In each utterance, a slot name is enclosed in curly braces. |
| `confirmationPrompt` | [Prompt](shapes-1.md#prompt) | body | no |  | Prompts the user to confirm the intent. This question should have a yes or no answer.<br>Amazon Lex uses this prompt to ensure that the user acknowledges that the intent is ready for fulfillment. For example, with the `OrderPizza` intent, you might want to confirm that the order is correct before placing it. For other intents, such as intents that simply respond to user questions, you might not need to ask the user for confirmation before providing the information.<br>Note:<br>You you must provide both the `rejectionStatement` and the `confirmationPrompt`, or neither. |
| `rejectionStatement` | [Statement](shapes-1.md#statement) | body | no |  | When the user answers "no" to the question defined in `confirmationPrompt`, Amazon Lex responds with this statement to acknowledge that the intent was canceled.<br>Note:<br>You must provide both the `rejectionStatement` and the `confirmationPrompt`, or neither. |
| `followUpPrompt` | [FollowUpPrompt](shapes-1.md#followupprompt) | body | no |  | Amazon Lex uses this prompt to solicit additional activity after fulfilling an intent. For example, after the `OrderPizza` intent is fulfilled, you might prompt the user to order a drink.<br>The action that Amazon Lex takes depends on the user's response, as follows:<br>- If the user says "Yes" it responds with the clarification prompt that is configured for the bot.<br>- if the user says "Yes" and continues with an utterance that triggers an intent it starts a conversation for the intent.<br>- If the user says "No" it responds with the rejection statement configured for the the follow-up prompt.<br>- If it doesn't recognize the utterance it repeats the follow-up prompt again.<br>The `followUpPrompt` field and the `conclusionStatement` field are mutually exclusive. You can specify only one. |
| `conclusionStatement` | [Statement](shapes-1.md#statement) | body | no |  | The statement that you want Amazon Lex to convey to the user after the intent is successfully fulfilled by the Lambda function.<br>This element is relevant only if you provide a Lambda function in the `fulfillmentActivity`. If you return the intent to the client application, you can't specify this element.<br>Note:<br>The `followUpPrompt` and `conclusionStatement` are mutually exclusive. You can specify only one. |
| `dialogCodeHook` | [CodeHook](shapes-1.md#codehook) | body | no |  | Specifies a Lambda function to invoke for each user input. You can invoke this Lambda function to personalize user interaction.<br>For example, suppose your bot determines that the user is John. Your Lambda function might retrieve John's information from a backend database and prepopulate some of the values. For example, if you find that John is gluten intolerant, you might set the corresponding intent slot, `GlutenIntolerant`, to true. You might find John's phone number and set the corresponding session attribute. |
| `fulfillmentActivity` | [FulfillmentActivity](shapes-1.md#fulfillmentactivity) | body | no |  | Required. Describes how the intent is fulfilled. For example, after a user provides all of the information for a pizza order, `fulfillmentActivity` defines how the bot places an order with a local pizza store.<br>You might configure Amazon Lex to return all of the intent information to the client application, or direct it to invoke a Lambda function that can process the intent (for example, place an order with a pizzeria). |
| `parentIntentSignature` | string | body | no |  | A unique identifier for the built-in intent to base this intent on. To find the signature for an intent, see [Standard Built-in Intents](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/standard-intents) in the Alexa Skills Kit. |
| `checksum` | string | body | no |  | Identifies a specific revision of the `$LATEST` version.<br>When you create a new intent, leave the `checksum` field blank. If you specify a checksum you get a `BadRequestException` exception.<br>When you want to update a intent, set the `checksum` field to the checksum of the most recent revision of the `$LATEST` version. If you don't specify the `checksum` field, or if the checksum does not match the `$LATEST` version, you get a `PreconditionFailedException` exception. |
| `createVersion` | boolean | body | no |  | When set to `true` a new numbered version of the intent is created. This is the same as calling the `CreateIntentVersion` operation. If you do not specify `createVersion`, the default is `false`. |
| `kendraConfiguration` | [KendraConfiguration](shapes-1.md#kendraconfiguration) | body | no |  | Configuration information required to use the `AMAZON.KendraSearchIntent` intent to connect to an Amazon Kendra index. For more information, see [AMAZON.KendraSearchIntent](http://docs.aws.amazon.com/lex/latest/dg/built-in-intent-kendra-search.html). |
| `inputContexts` | list<[InputContext](shapes-1.md#inputcontext)> | body | no | length 0..5 | An array of `InputContext` objects that lists the contexts that must be active for Amazon Lex to choose the intent in a conversation with the user. |
| `outputContexts` | list<[OutputContext](shapes-1.md#outputcontext)> | body | no | length 0..10 | An array of `OutputContext` objects that lists the contexts that the intent activates when the intent is fulfilled. |

Response (`PutIntentResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the intent. |
| `description` | string | body | length 0..200 | A description of the intent. |
| `slots` | list<[Slot](shapes-1.md#slot)> | body | length 0..100 | An array of intent slots that are configured for the intent. |
| `sampleUtterances` | list<string> | body | length 0..1500 | An array of sample utterances that are configured for the intent. |
| `confirmationPrompt` | [Prompt](shapes-1.md#prompt) | body |  | If defined in the intent, Amazon Lex prompts the user to confirm the intent before fulfilling it. |
| `rejectionStatement` | [Statement](shapes-1.md#statement) | body |  | If the user answers "no" to the question defined in `confirmationPrompt` Amazon Lex responds with this statement to acknowledge that the intent was canceled. |
| `followUpPrompt` | [FollowUpPrompt](shapes-1.md#followupprompt) | body |  | If defined in the intent, Amazon Lex uses this prompt to solicit additional user activity after the intent is fulfilled. |
| `conclusionStatement` | [Statement](shapes-1.md#statement) | body |  | After the Lambda function specified in the`fulfillmentActivity`intent fulfills the intent, Amazon Lex conveys this statement to the user. |
| `dialogCodeHook` | [CodeHook](shapes-1.md#codehook) | body |  | If defined in the intent, Amazon Lex invokes this Lambda function for each user input. |
| `fulfillmentActivity` | [FulfillmentActivity](shapes-1.md#fulfillmentactivity) | body |  | If defined in the intent, Amazon Lex invokes this Lambda function to fulfill the intent after the user provides all of the information required by the intent. |
| `parentIntentSignature` | string | body |  | A unique identifier for the built-in intent that this intent is based on. |
| `lastUpdatedDate` | timestamp | body |  | The date that the intent was updated. When you create a resource, the creation date and last update dates are the same. |
| `createdDate` | timestamp | body |  | The date that the intent was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the intent. For a new intent, the version is always `$LATEST`. |
| `checksum` | string | body |  | Checksum of the `$LATEST`version of the intent created or updated. |
| `createVersion` | boolean | body |  | `True` if a new version of the intent was created. If the `createVersion` field was not specified in the request, the `createVersion` field is set to false in the response. |
| `kendraConfiguration` | [KendraConfiguration](shapes-1.md#kendraconfiguration) | body |  | Configuration information, if any, required to connect to an Amazon Kendra index and use the `AMAZON.KendraSearchIntent` intent. |
| `inputContexts` | list<[InputContext](shapes-1.md#inputcontext)> | body | length 0..5 | An array of `InputContext` objects that lists the contexts that must be active for Amazon Lex to choose the intent in a conversation with the user. |
| `outputContexts` | list<[OutputContext](shapes-1.md#outputcontext)> | body | length 0..10 | An array of `OutputContext` objects that lists the contexts that the intent activates when the intent is fulfilled. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

Example from the model (`smithy.api#examples` of `PutIntent`, lines 7351-7616 of the model file, verbatim): To create an intent

```json
          {
            "title": "To create an intent",
            "documentation": "This example shows how to create an intent for ordering pizzas.",
            "input": {
              "name": "DocOrderPizza",
              "description": "Order a pizza from a local pizzeria.",
              "slots": [
                {
                  "name": "Type",
                  "description": "The type of pizza to order.",
                  "slotConstraint": "Required",
                  "slotType": "DocPizzaType",
                  "slotTypeVersion": "$LATEST",
                  "valueElicitationPrompt": {
                    "messages": [
                      {
                        "contentType": "PlainText",
                        "content": "What type of pizza would you like?"
                      },
                      {
                        "contentType": "PlainText",
                        "content": "Vegie or cheese pizza?"
                      },
                      {
                        "contentType": "PlainText",
                        "content": "I can get you a vegie or a cheese pizza."
                      }
                    ],
                    "maxAttempts": 1
                  },
                  "priority": 1,
                  "sampleUtterances": [
                    "Get me a {Type} pizza.",
                    "A {Type} pizza please.",
                    "I'd like a {Type} pizza."
                  ]
                },
                {
                  "name": "Crust",
                  "description": "The type of pizza crust to order.",
                  "slotConstraint": "Required",
                  "slotType": "DocPizzaCrustType",
                  "slotTypeVersion": "$LATEST",
                  "valueElicitationPrompt": {
                    "messages": [
                      {
                        "contentType": "PlainText",
                        "content": "What type of crust would you like?"
                      },
                      {
                        "contentType": "PlainText",
                        "content": "Thick or thin crust?"
                      }
                    ],
                    "maxAttempts": 1
                  },
                  "priority": 2,
                  "sampleUtterances": [
                    "Make it a {Crust} crust.",
                    "I'd like a {Crust} crust."
                  ]
                },
                {
                  "name": "Sauce",
                  "description": "The type of sauce to use on the pizza.",
                  "slotConstraint": "Required",
                  "slotType": "DocPizzaSauceType",
                  "slotTypeVersion": "$LATEST",
                  "valueElicitationPrompt": {
                    "messages": [
                      {
                        "contentType": "PlainText",
                        "content": "White or red sauce?"
                      },
                      {
                        "contentType": "PlainText",
                        "content": "Garlic or tomato sauce?"
                      }
                    ],
                    "maxAttempts": 1
                  },
                  "priority": 3,
                  "sampleUtterances": [
                    "Make it {Sauce} sauce.",
                    "I'd like {Sauce} sauce."
                  ]
                }
              ],
              "sampleUtterances": [
                "Order me a pizza.",
                "Order me a {Type} pizza.",
                "I want a {Crust} crust {Type} pizza",
                "I want a {Crust} crust {Type} pizza with {Sauce} sauce."
              ],
              "confirmationPrompt": {
                "messages": [
                  {
                    "contentType": "PlainText",
                    "content": "Should I order  your {Crust} crust {Type} pizza with {Sauce} sauce?"
                  }
                ],
                "maxAttempts": 1
              },
              "rejectionStatement": {
                "messages": [
                  {
                    "contentType": "PlainText",
                    "content": "Ok, I'll cancel your order."
                  },
                  {
                    "contentType": "PlainText",
                    "content": "I cancelled your order."
                  }
                ]
              },
              "conclusionStatement": {
                "messages": [
                  {
                    "contentType": "PlainText",
                    "content": "All right, I ordered  you a {Crust} crust {Type} pizza with {Sauce} sauce."
                  },
                  {
                    "contentType": "PlainText",
                    "content": "OK, your {Crust} crust {Type} pizza with {Sauce} sauce is on the way."
                  }
                ],
                "responseCard": "foo"
              },
              "fulfillmentActivity": {
                "type": "ReturnIntent"
              }
            },
            "output": {
              "confirmationPrompt": {
                "maxAttempts": 1,
                "messages": [
                  {
                    "content": "Should I order  your {Crust} crust {Type} pizza with {Sauce} sauce?",
                    "contentType": "PlainText"
                  }
                ]
              },
              "name": "DocOrderPizza",
              "checksum": "ca9bc13d-afc8-4706-bbaf-091f7a5935d6",
              "conclusionStatement": {
                "messages": [
                  {
                    "content": "All right, I ordered  you a {Crust} crust {Type} pizza with {Sauce} sauce.",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "OK, your {Crust} crust {Type} pizza with {Sauce} sauce is on the way.",
                    "contentType": "PlainText"
                  }
                ],
                "responseCard": "foo"
              },
              "version": "$LATEST",
              "rejectionStatement": {
                "messages": [
                  {
                    "content": "Ok, I'll cancel your order.",
                    "contentType": "PlainText"
                  },
                  {
                    "content": "I cancelled your order.",
                    "contentType": "PlainText"
                  }
                ]
              },
              "createdDate": 1494359783.453,
              "lastUpdatedDate": 1494359783.453,
              "sampleUtterances": [
                "Order me a pizza.",
                "Order me a {Type} pizza.",
                "I want a {Crust} crust {Type} pizza",
                "I want a {Crust} crust {Type} pizza with {Sauce} sauce."
              ],
              "slots": [
                {
                  "slotType": "DocPizzaSauceType",
                  "name": "Sauce",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "White or red sauce?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Garlic or tomato sauce?",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 3,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Make it {Sauce} sauce.",
                    "I'd like {Sauce} sauce."
                  ],
                  "description": "The type of sauce to use on the pizza."
                },
                {
                  "slotType": "DocPizzaType",
                  "name": "Type",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "What type of pizza would you like?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Vegie or cheese pizza?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "I can get you a vegie or a cheese pizza.",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 1,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Get me a {Type} pizza.",
                    "A {Type} pizza please.",
                    "I'd like a {Type} pizza."
                  ],
                  "description": "The type of pizza to order."
                },
                {
                  "slotType": "DocPizzaCrustType",
                  "name": "Crust",
                  "slotConstraint": "Required",
                  "valueElicitationPrompt": {
                    "maxAttempts": 1,
                    "messages": [
                      {
                        "content": "What type of crust would you like?",
                        "contentType": "PlainText"
                      },
                      {
                        "content": "Thick or thin crust?",
                        "contentType": "PlainText"
                      }
                    ]
                  },
                  "priority": 2,
                  "slotTypeVersion": "$LATEST",
                  "sampleUtterances": [
                    "Make it a {Crust} crust.",
                    "I'd like a {Crust} crust."
                  ],
                  "description": "The type of pizza crust to order."
                }
              ],
              "fulfillmentActivity": {
                "type": "ReturnIntent"
              },
              "description": "Order a pizza from a local pizzeria."
            }
          }
```

### `PutSlotType`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Creates a custom slot type or replaces an existing custom slot type.<br>To create a custom slot type, specify a name for the slot type and a set of enumeration values, which are the values that a slot of this type can assume. For more information, see how-it-works.<br>If you specify the name of an existing slot type, the fields in the request replace the existing values in the `$LATEST` version of the slot type. Amazon Lex removes the fields that you don't provide in the request. If you don't specify required fields, Amazon Lex throws an exception. When you update the `$LATEST` version of a slot type, if a bot uses the `$LATEST` version of an intent that contains the slot type, the bot's `status` field is set to `NOT_BUILT`.<br>This operation requires permissions for the `lex:PutSlotType` action.
- HTTP: `PUT /slottypes/{name}/versions/$LATEST` (success 200)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `put_slot_type` (client `lex-models`)
- IAM actions: `lex:PutSlotType`

Request (`PutSlotTypeRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `name` | string | uri | yes | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. The name is not case sensitive.<br>The name can't match a built-in slot type name, or a built-in slot type name with "AMAZON." removed. For example, because there is a built-in slot type called `AMAZON.DATE`, you can't create a custom slot type called `DATE`.<br>For a list of built-in slot types, see [Slot Type Reference](https://developer.amazon.com/public/solutions/alexa/alexa-skills-kit/docs/built-in-intent-ref/slot-type-reference) in the Alexa Skills Kit. |
| `description` | string | body | no | length 0..200 | A description of the slot type. |
| `enumerationValues` | list<[EnumerationValue](shapes-1.md#enumerationvalue)> | body | no | length 0..10000 | A list of `EnumerationValue` objects that defines the values that the slot type can take. Each value can have a list of `synonyms`, which are additional values that help train the machine learning model about the values that it resolves for a slot.<br>A regular expression slot type doesn't require enumeration values. All other slot types require a list of enumeration values.<br>When Amazon Lex resolves a slot value, it generates a resolution list that contains up to five possible values for the slot. If you are using a Lambda function, this resolution list is passed to the function. If you are not using a Lambda function you can choose to return the value that the user entered or the first value in the resolution list as the slot value. The `valueSelectionStrategy` field indicates the option to use. |
| `checksum` | string | body | no |  | Identifies a specific revision of the `$LATEST` version.<br>When you create a new slot type, leave the `checksum` field blank. If you specify a checksum you get a `BadRequestException` exception.<br>When you want to update a slot type, set the `checksum` field to the checksum of the most recent revision of the `$LATEST` version. If you don't specify the `checksum` field, or if the checksum does not match the `$LATEST` version, you get a `PreconditionFailedException` exception. |
| `valueSelectionStrategy` | [SlotValueSelectionStrategy](shapes-1.md#slotvalueselectionstrategy) | body | no |  | Determines the slot resolution strategy that Amazon Lex uses to return slot type values. The field can be set to one of the following values:<br>- `ORIGINAL_VALUE` - Returns the value entered by the user, if the user value is similar to the slot value.<br>- `TOP_RESOLUTION` - If there is a resolution list for the slot, return the first value in the resolution list as the slot type value. If there is no resolution list, null is returned.<br>If you don't specify the `valueSelectionStrategy`, the default is `ORIGINAL_VALUE`. |
| `createVersion` | boolean | body | no |  | When set to `true` a new numbered version of the slot type is created. This is the same as calling the `CreateSlotTypeVersion` operation. If you do not specify `createVersion`, the default is `false`. |
| `parentSlotTypeSignature` | string | body | no | length 1..100; pattern `^((AMAZON\.)_?\|[A-Za-z]_?)+$` | The built-in slot type used as the parent of the slot type. When you define a parent slot type, the new slot type has all of the same configuration as the parent.<br>Only `AMAZON.AlphaNumeric` is supported. |
| `slotTypeConfigurations` | list<[SlotTypeConfiguration](shapes-1.md#slottypeconfiguration)> | body | no | length 0..10 | Configuration information that extends the parent built-in slot type. The configuration is added to the settings for the parent slot type. |

Response (`PutSlotTypeResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^([A-Za-z]_?)+$` | The name of the slot type. |
| `description` | string | body | length 0..200 | A description of the slot type. |
| `enumerationValues` | list<[EnumerationValue](shapes-1.md#enumerationvalue)> | body | length 0..10000 | A list of `EnumerationValue` objects that defines the values that the slot type can take. |
| `lastUpdatedDate` | timestamp | body |  | The date that the slot type was updated. When you create a slot type, the creation date and last update date are the same. |
| `createdDate` | timestamp | body |  | The date that the slot type was created. |
| `version` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the slot type. For a new slot type, the version is always `$LATEST`. |
| `checksum` | string | body |  | Checksum of the `$LATEST` version of the slot type. |
| `valueSelectionStrategy` | [SlotValueSelectionStrategy](shapes-1.md#slotvalueselectionstrategy) | body |  | The slot resolution strategy that Amazon Lex uses to determine the value of the slot. For more information, see PutSlotType. |
| `createVersion` | boolean | body |  | `True` if a new version of the slot type was created. If the `createVersion` field was not specified in the request, the `createVersion` field is set to false in the response. |
| `parentSlotTypeSignature` | string | body | length 1..100; pattern `^((AMAZON\.)_?\|[A-Za-z]_?)+$` | The built-in slot type used as the parent of the slot type. |
| `slotTypeConfigurations` | list<[SlotTypeConfiguration](shapes-1.md#slottypeconfiguration)> | body | length 0..10 | Configuration information that extends the parent built-in slot type. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`PreconditionFailedException`](shapes-1.md#preconditionfailedexception)

Example from the model (`smithy.api#examples` of `PutSlotType`, lines 7893-7924 of the model file, verbatim): To Create a Slot Type

```json
          {
            "title": "To Create a Slot Type",
            "documentation": "This example shows how to create a slot type that describes pizza sauces.",
            "input": {
              "name": "PizzaSauceType",
              "description": "Available pizza sauces",
              "enumerationValues": [
                {
                  "value": "red"
                },
                {
                  "value": "white"
                }
              ]
            },
            "output": {
              "enumerationValues": [
                {
                  "value": "red"
                },
                {
                  "value": "white"
                }
              ],
              "name": "DocPizzaSauceType",
              "checksum": "cfd00ed1-775d-4357-947c-aca7e73b44ba",
              "version": "$LATEST",
              "lastUpdatedDate": 1494356442.23,
              "createdDate": 1494356442.23,
              "description": "Available pizza sauces"
            }
          }
```

### `StartImport`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Starts a job to import a resource to Amazon Lex.
- HTTP: `POST /imports` (success 201)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `start_import` (client `lex-models`)
- IAM actions: `lex:DeleteIntent`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `iam:PassRole`

Request (`StartImportRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `payload` | blob | body | yes |  | A zip archive in binary format. The archive should contain one file, a JSON file containing the resource to import. The resource should match the type specified in the `resourceType` field. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | body | yes |  | Specifies the type of resource to export. Each resource also exports any resources that it depends on.<br>- A bot exports dependent intents.<br>- An intent exports dependent slot types. |
| `mergeStrategy` | [MergeStrategy](shapes-1.md#mergestrategy) | body | yes |  | Specifies the action that the `StartImport` operation should take when there is an existing resource with the same name.<br>- FAIL_ON_CONFLICT - The import operation is stopped on the first conflict between a resource in the import file and an existing resource. The name of the resource causing the conflict is in the `failureReason` field of the response to the `GetImport` operation.<br>OVERWRITE_LATEST - The import operation proceeds even if there is a conflict with an existing resource. The $LASTEST version of the existing resource is overwritten with the data from the import file. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | no | length 0..200 | A list of tags to add to the imported bot. You can only add tags when you import a bot, you can't add tags to an intent or slot type. |

Response (`StartImportResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `name` | string | body | length 1..100; pattern `^[a-zA-Z_]+$` | The name given to the import job. |
| `resourceType` | [ResourceType](shapes-1.md#resourcetype) | body |  | The type of resource to import. |
| `mergeStrategy` | [MergeStrategy](shapes-1.md#mergestrategy) | body |  | The action to take when there is a merge conflict. |
| `importId` | string | body |  | The identifier for the specific import job. |
| `importStatus` | [ImportStatus](shapes-1.md#importstatus) | body |  | The status of the import job. If the status is `FAILED`, you can get the reason for the failure using the `GetImport` operation. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | length 0..200 | A list of tags added to the imported bot. |
| `createdDate` | timestamp | body |  | A timestamp for the date and time that the import job was requested. |

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception)

### `StartMigration`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Starts migrating a bot from Amazon Lex V1 to Amazon Lex V2. Migrate your bot when you want to take advantage of the new features of Amazon Lex V2.<br>For more information, see [Migrating a bot](https://docs.aws.amazon.com/lex/latest/dg/migrate.html) in the Amazon Lex developer guide.
- HTTP: `POST /migrations` (success 202)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `start_migration` (client `lex-models`)
- IAM actions: `lex:StartMigration`

Request (`StartMigrationRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `v1BotName` | string | body | yes | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex V1 bot that you are migrating to Amazon Lex V2. |
| `v1BotVersion` | string | body | yes | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot to migrate to Amazon Lex V2. You can migrate the `$LATEST` version as well as any numbered version. |
| `v2BotName` | string | body | yes | length 1..100; pattern `^([0-9a-zA-Z][_-]?)+$` | The name of the Amazon Lex V2 bot that you are migrating the Amazon Lex V1 bot to.<br>- If the Amazon Lex V2 bot doesn't exist, you must use the `CREATE_NEW` migration strategy.<br>- If the Amazon Lex V2 bot exists, you must use the `UPDATE_EXISTING` migration strategy to change the contents of the Amazon Lex V2 bot. |
| `v2BotRole` | string | body | yes | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The IAM role that Amazon Lex uses to run the Amazon Lex V2 bot. |
| `migrationStrategy` | [MigrationStrategy](shapes-1.md#migrationstrategy) | body | yes |  | The strategy used to conduct the migration.<br>- `CREATE_NEW` - Creates a new Amazon Lex V2 bot and migrates the Amazon Lex V1 bot to the new bot.<br>- `UPDATE_EXISTING` - Overwrites the existing Amazon Lex V2 bot metadata and the locale being migrated. It doesn't change any other locales in the Amazon Lex V2 bot. If the locale doesn't exist, a new locale is created in the Amazon Lex V2 bot. |

Response (`StartMigrationResponse`):

| Name | Type | In | Constraints | Description |
|---|---|---|---|---|
| `v1BotName` | string | body | length 2..50; pattern `^([A-Za-z]_?)+$` | The name of the Amazon Lex V1 bot that you are migrating to Amazon Lex V2. |
| `v1BotVersion` | string | body | length 1..64; pattern `^\$LATEST\|[0-9]+$` | The version of the bot to migrate to Amazon Lex V2. |
| `v1BotLocale` | [Locale](shapes-1.md#locale) | body |  | The locale used for the Amazon Lex V1 bot. |
| `v2BotId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier for the Amazon Lex V2 bot. |
| `v2BotRole` | string | body | length 20..2048; pattern `^arn:[\w\-]+:iam::[\d]{12}:role/.+$` | The IAM role that Amazon Lex uses to run the Amazon Lex V2 bot. |
| `migrationId` | string | body | length 10..10; pattern `^[0-9a-zA-Z]+$` | The unique identifier that Amazon Lex assigned to the migration. |
| `migrationStrategy` | [MigrationStrategy](shapes-1.md#migrationstrategy) | body |  | The strategy used to conduct the migration. |
| `migrationTimestamp` | timestamp | body |  | The date and time that the migration started. |

Errors: [`AccessDeniedException`](shapes-1.md#accessdeniedexception), [`BadRequestException`](shapes-1.md#badrequestexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `TagResource`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Adds the specified tags to the specified resource. If a tag key already exists, the existing value is replaced with the new value.
- HTTP: `POST /tags/{resourceArn}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `tag_resource` (client `lex-models`)
- IAM actions: `lex:TagResource`

Request (`TagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the bot, bot alias, or bot channel to tag. |
| `tags` | list<[Tag](shapes-1.md#tag)> | body | yes | length 0..200 | A list of tag keys to add to the resource. If a tag key already exists, the existing value is replaced with the new value. |

Response (`TagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

### `UntagResource`

- Deprecated: Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.
- Removes tags from a bot, bot alias or bot channel.
- HTTP: `DELETE /tags/{resourceArn}` (success 204)
- CLI: not listed in the AWS CLI v2 command reference (2.42.7)
- boto3: `untag_resource` (client `lex-models`)
- IAM actions: `lex:UntagResource`

Request (`UntagResourceRequest`):

| Name | Type | In | Required | Constraints | Description |
|---|---|---|---|---|---|
| `resourceArn` | string | uri | yes | length 1..1011 | The Amazon Resource Name (ARN) of the resource to remove the tags from. |
| `tagKeys` | list<string> | query `tagKeys` | yes | length 0..200 | A list of tag keys to remove from the resource. If a tag key does not exist on the resource, it is ignored. |

Response (`UntagResourceResponse`):

(no members)

Errors: [`BadRequestException`](shapes-1.md#badrequestexception), [`ConflictException`](shapes-1.md#conflictexception), [`InternalFailureException`](shapes-1.md#internalfailureexception), [`LimitExceededException`](shapes-1.md#limitexceededexception), [`NotFoundException`](shapes-1.md#notfoundexception)

## Notes

- End of support: every operation of this model is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08"). The Amazon Connect Customer Administrator Guide page "Add an Amazon Lex bot to Connect Customer" (https://docs.aws.amazon.com/connect/latest/adminguide/amazon-lex.html, retrieved 2026-12-17) states "On September 15, 2025, AWS will discontinue support for Amazon Lex V1. After September 15, 2025, you will no longer be able to access the Amazon Lex V1 console or Amazon Lex V1 resources." Amazon Lex V2 is the separate models `lex-models-v2` (Amazon Lex Model Building V2) and `lex-runtime-v2` (Amazon Lex Runtime V2).
- Source: https://github.com/aws/api-models-aws/blob/5f67801665323ce243c208079783ed895324e99a/models/lex-model-building-service/service/2017-04-19/lex-model-building-service-2017-04-19.json (api-models-aws commit `5f67801665323ce243c208079783ed895324e99a`, 2026-11-30). Generated from the Smithy JSON AST; descriptions are the model's `smithy.api#documentation` converted from HTML (paragraphs and list items joined with `<br>`).
- Deprecated: the operation `PutIntent` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `PutSlotType` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `StartImport` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `StartMigration` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `TagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Deprecated: the operation `UntagResource` is marked deprecated in the Smithy model (`smithy.api#deprecated`, message "Amazon Lex V1 is deprecated. Use Amazon Lex V2 instead.", since "2025-09-08").
- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex.html, https://docs.aws.amazon.com/service-authorization/latest/reference/list_lex-v2.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). IAM actions are the "IAM action" entries of the operation in the section "API operations defined by ..."; "not listed" means the documentation does not map the operation (or that every action it maps is documented for another API; see the line below).
- Checked against the actions table of the Service Authorization Reference: the "API operations defined by" entry of these operations lists actions whose own entries in the actions table link to an operation of another API (the reference lists same-named operations of several APIs under one entry); only those actions are left out, together with actions of such an entry that are defined only in the actions table of another API's section of the reference. `StartImport`: the entry lists `lex:CreateBot`, `lex:CreateBotLocale`, `lex:CreateCustomVocabulary`, `lex:CreateIntent`, `lex:CreateSlot`, `lex:CreateSlotType`, `lex:CreateTestSet`, `lex:DeleteBotLocale`, `lex:DeleteCustomVocabulary`, `lex:DeleteIntent`, `lex:DeleteSlot`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `lex:UpdateBot`, `lex:UpdateBotLocale`, `lex:UpdateCustomVocabulary`, `lex:UpdateIntent`, `lex:UpdateSlot`, `lex:UpdateSlotType`, `lex:UpdateTestSet`, `iam:PassRole`; the actions table links `lex:CreateBot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateBot.html; `lex:CreateBotLocale` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateBotLocale.html; `lex:CreateIntent` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateIntent.html; `lex:CreateSlot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateSlot.html; `lex:CreateSlotType` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_CreateSlotType.html; `lex:DeleteBotLocale` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteBotLocale.html; `lex:DeleteCustomVocabulary` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteCustomVocabulary.html; `lex:DeleteSlot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_DeleteSlot.html; `lex:UpdateBot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateBot.html; `lex:UpdateBotLocale` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateBotLocale.html; `lex:UpdateIntent` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateIntent.html; `lex:UpdateSlot` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateSlot.html; `lex:UpdateSlotType` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateSlotType.html; `lex:UpdateTestSet` to https://docs.aws.amazon.com/lexv2/latest/APIReference/API_UpdateTestSet.html, so those actions are not shown; `lex:CreateCustomVocabulary` has no entry in the actions table of the section Amazon Lex (the section whose entry lists `StartImport` for this API) and is defined only in the actions table of the section Amazon Lex V2 (linked to https://docs.aws.amazon.com/lexv2/latest/dg/vocab.html), so it cannot be attributed to this API and is not shown; `lex:CreateTestSet` has no entry in the actions table of the section Amazon Lex (the section whose entry lists `StartImport` for this API) and is defined only in the actions table of the section Amazon Lex V2 (linked to https://docs.aws.amazon.com/lexv2/latest/dg/create-test-set-from-CSV.html), so it cannot be attributed to this API and is not shown; `lex:UpdateCustomVocabulary` has no entry in the actions table of the section Amazon Lex (the section whose entry lists `StartImport` for this API) and is defined only in the actions table of the section Amazon Lex V2 (linked to https://docs.aws.amazon.com/lexv2/latest/dg/vocab.html), so it cannot be attributed to this API and is not shown; kept: `lex:DeleteIntent`, `lex:DeleteSlotType`, `lex:StartImport`, `lex:TagResource`, `iam:PassRole`.
- Added from the actions table of the Service Authorization Reference: the "API operations defined by" entry does not list these actions, but their own entries in the actions table link to the operation's API Reference page. `StartMigration`: `lex:StartMigration` (linked to https://docs.aws.amazon.com/lex/latest/dg/API_StartMigration.html).
- Source: https://github.com/boto/botocore/blob/ba3471b9469e977642d72aea8df476b4dd26b2d1/botocore/data/lex-models/2017-04-19/service-2.json (botocore 1.44.15: tag object `5fcd9d76a0711fdd02f93b0a402971921fdc2d9d`, commit `ba3471b9469e977642d72aea8df476b4dd26b2d1`; Apache-2.0). boto3 method names are botocore's `xform_name(operation, "_")` for operations present in that file.
- Not published: none for this service. The Service Authorization Reference JSON is used only for a local cross-check (it states no license); it maps no operation that the documentation leaves unmapped.
- Source: https://docs.aws.amazon.com/cli/latest/reference/lex-models/index.html (AWS CLI v2 command reference 2.42.7, retrieved 2026-12-01). CLI commands are shown only when the reference lists them.

## Related

- [README](README.md)
