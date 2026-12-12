---
source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html
---

# Migrate user Lambda trigger

## Signature / Usage

When a user doesn't exist in the user pool at sign-in with a password, or in the forgot-password flow, Amazon Cognito invokes this trigger. After the Lambda function returns successfully, Amazon Cognito creates the user in the user pool. For details on the authentication flow with the user migration Lambda trigger, see [Importing users with a user migration Lambda trigger](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-import-using-lambda.html).

To migrate users from your existing user directory into Amazon Cognito user pools at sign-in, or during the forgot-password flow, use this Lambda trigger.

### Migrate user Lambda trigger sources

| triggerSource value | Event | 
| --- | --- | 
| UserMigration\_Authentication[1](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html#cognito-migrate-user-passwordless-note) | User migration at sign-in. | 
| UserMigration\_ForgotPassword | User migration during forgot-password flow. | 

<sup>1</sup> Amazon Cognito doesn't invoke this trigger when users authenticate with [passwordless sign-in](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passwordless).

### Migrate user Lambda trigger parameters

The request that Amazon Cognito passes to this Lambda function is a combination of the parameters below and the [common parameters](https://docs.aws.amazon.com/cognito/latest/developerguide/cognito-user-pools-working-with-lambda-triggers.html#cognito-user-pools-lambda-trigger-syntax-shared) that Amazon Cognito adds to all requests.

#### JSON

```json
{
    "userName": "{{string}}",
    "request": {
        "password": "{{string}}",
        "validationData": {
            "{{string}}": "{{string}}",
            . . .
        },
        "clientMetadata": {
            "{{string}}": "{{string}}",
      	. . .
        }
    },
    "response": {
        "userAttributes": {
            "{{string}}": "{{string}}",
            . . .
        },
        "finalUserStatus": "{{string}}",
        "messageAction": "{{string}}",
        "desiredDeliveryMediums": [ "{{string}}", . . .],
        "forceAliasCreation": {{boolean}},
        "enableSMSMFA": {{boolean}}
    }
}
```

#### Migrate user request parameters

**userName**  
The username that the user enters at sign-in.

**password**  
The password that the user enters at sign-in. Amazon Cognito doesn't send this value in a request that's initiated by a forgot-password flow.

**validationData**  
One or more key-value pairs that contain the validation data in the user's sign-in request. To pass this data to your Lambda function, you can use the ClientMetadata parameter in the [InitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_InitiateAuth.html) and [AdminInitiateAuth](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminInitiateAuth.html) API actions.

**clientMetadata**  
One or more key-value pairs that you can provide as custom input to the Lambda function for the migrate user trigger. To pass this data to your Lambda function, you can use the ClientMetadata parameter in the [AdminRespondToAuthChallenge](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_AdminRespondToAuthChallenge.html) and [ForgotPassword](https://docs.aws.amazon.com/cognito-user-identity-pools/latest/APIReference/API_ForgotPassword.html) API actions.

#### Migrate user response parameters

**userAttributes**  
This field is required.   
This field must contain one or more name-value pairs that Amazon Cognito stores in the user profile in your user pool and uses as user attributes. You can include both standard and custom user attributes. Custom attributes require the `custom:` prefix to distinguish them from standard attributes. For more information, see [Custom attributes](https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-settings-attributes.html#user-pool-settings-custom-attributes.html).  
To reset their passwords in the forgot-password flow, a user must have either a verified email address or a verified phone number. Amazon Cognito sends a message containing a reset password code to the email address or phone number in the user attributes. 

<table>
<thead>
  <tr><th>Attributes</th><th>Requirement</th></tr>
</thead>
<tbody>
  <tr><td>Any attributes marked as required when you created your user pool</td><td>If any required attributes are missing during the migration, Amazon Cognito uses default values.</td></tr>
  <tr><td><code>username</code></td><td>Required if you configured your user pool with alias attributes in addition to username for sign-in, and the user has entered a valid alias value as a username. This alias value can be an email address, preferred username, or phone number.<br />If the request and the user pool meet the alias requirements, the response from your function must assign the <code>username</code> parameter that it received to an alias attribute. Also, the response must assign your own value to the <code>username</code> attribute. If your user pool doesn't meet the conditions required to map the received <code>username</code> to an alias, then the <code>username</code> parameter in the response must either exactly match the request, or be omitted. <code>username</code> must be unique in the user pool. </td></tr>
</tbody>
</table>

**finalUserStatus**  
You can set this parameter to `CONFIRMED` to auto-confirm your users so that they can sign in with their previous passwords. When you set a user to `CONFIRMED`, they do not need to take additional action before they can sign in. If you don't set this attribute to `CONFIRMED`, it's set to `RESET_REQUIRED`.  
A `finalUserStatus` of `RESET_REQUIRED` means that the user must change their password immediately after migration at sign-in, and your client app must handle the `PasswordResetRequiredException` during the authentication flow.  
Amazon Cognito doesn't enforce the password strength policy that you configured for the user pool during migration using Lambda trigger. If the password doesn't meet the password policy that you configured, Amazon Cognito still accepts the password so that it can continue to migrate the user. To enforce password strength policy and reject passwords that don't meet the policy, validate the password strength in your code. Then, if the password doesn't meet the policy, set finalUserStatus to `RESET_REQUIRED`.

**messageAction**  
You can set this parameter to `SUPPRESS` to decline to send the welcome message that Amazon Cognito usually sends to new users. If your function doesn't return this parameter, Amazon Cognito sends the welcome message.

**desiredDeliveryMediums**  
You can set this parameter to `EMAIL` to send the welcome message by email, or `SMS` to send the welcome message by SMS. If your function doesn't return this parameter, Amazon Cognito sends the welcome message by SMS.

**forceAliasCreation**  
If you set this parameter to `TRUE` and the phone number or email address in the UserAttributes parameter already exists as an alias with a different user, the API call migrates the alias from the previous user to the newly created user. The previous user can no longer log in using that alias.  
If you set this parameter to `FALSE` and the alias exists, Amazon Cognito doesn't migrate the user and returns an error to the client app.  
If you don't return this parameter, Amazon Cognito assumes its value is "false".

**enableSMSMFA**  
Set this parameter to `true` to require that your migrated user complete SMS text message multi-factor authentication (MFA) to sign in. Your user pool must have MFA enabled. Your user's attributes in the request parameters must include a phone number, or else the migration of that user will fail.

### Example: Migrate a user with an existing password

This example Lambda function migrates the user with an existing password and suppresses the welcome message from Amazon Cognito.

#### Node.js

```javascript
exports.handler = (event, context, callback) => {
  var user;

  if (event.triggerSource == "UserMigration_Authentication") {
    // authenticate the user with your existing user directory service
    user = authenticateUser(event.userName, event.request.password);
    if (user) {
      event.response.userAttributes = {
        email: user.emailAddress,
        email_verified: "true",
      };
      event.response.finalUserStatus = "CONFIRMED";
      event.response.messageAction = "SUPPRESS";
      context.succeed(event);
    } else {
      // Return error to Amazon Cognito
      callback("Bad password");
    }
  } else if (event.triggerSource == "UserMigration_ForgotPassword") {
    // Lookup the user in your existing user directory service
    user = lookupUser(event.userName);
    if (user) {
      event.response.userAttributes = {
        email: user.emailAddress,
        // required to enable password-reset code to be sent to user
        email_verified: "true",
      };
      event.response.messageAction = "SUPPRESS";
      context.succeed(event);
    } else {
      // Return error to Amazon Cognito
      callback("Bad password");
    }
  } else {
    // Return error to Amazon Cognito
    callback("Bad triggerSource " + event.triggerSource);
  }
};
```

### Troubleshooting the migrate user trigger

If migration doesn't work as expected even though your function returns the documented response, check the following common causes.

**The trigger isn't invoked**  
Amazon Cognito invokes the migrate user trigger only when the user doesn't already exist in the user pool. It applies only to the `USER_PASSWORD_AUTH`, `ADMIN_USER_PASSWORD_AUTH`, and `USER_AUTH` (with a password) sign-in flows, and to the forgot-password flow. It isn't invoked for SRP (`USER_SRP_AUTH`) sign-in, because the user's password never reaches your function in that flow, or for [passwordless](https://docs.aws.amazon.com/cognito/latest/developerguide/amazon-cognito-user-pools-authentication-flow-methods.html#amazon-cognito-user-pools-authentication-flow-methods-passwordless) sign-in. If your trigger doesn't fire, confirm the app client permits one of these flows and that the user isn't already present in the pool.

**Amazon Cognito can't invoke the function**  
If you set the trigger with a resource-based policy on the function rather than through the Amazon Cognito console, the policy must allow the `cognito-idp.amazonaws.com` service principal to call `lambda:InvokeFunction`, scoped to your user pool ARN. The console adds this permission for you; a function wired up with infrastructure as code or the Lambda API needs it added explicitly. Without it, migration fails because Amazon Cognito can't invoke the trigger.

**The user signs in but no profile is created**  
Amazon Cognito creates the migrated user only when your function returns the response in the exact shape it expects: the `userAttributes` field must be present and must include every attribute marked required on the user pool. A function that authenticates the user but returns an empty or malformed `response` object, or omits a required attribute, completes the sign-in call without persisting a profile. Return `userAttributes` with all required attributes, and set `finalUserStatus` and `messageAction` as needed.

## Notes

- Source: https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.html (Markdown twin https://docs.aws.amazon.com/cognito/latest/developerguide/user-pool-lambda-migrate-user.md; retrieved 2026-12-11; guide Document history latest entry 2026-11-10)
- Mechanical change: heading levels are shifted under the template sections; tabs are written as sub-headings; the **Topics** link lists at the start of pages and sections are omitted; links to anchors within the page are written with the page URL; the wording is unchanged.
- Distinction: AWS Lambda itself is covered by the `aws-lambda` skill; this page covers only how Amazon Cognito uses Lambda triggers, not the Lambda service.

## Related

- [README](./README.md)
