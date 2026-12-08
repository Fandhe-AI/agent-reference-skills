---
source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WIF.PreparingForUse.html
---

# Preparing to use web identity federation

## Signature / Usage

If you are an application developer and want to use web identity federation for your app, follow these steps:

1. **Sign up as a developer with a third-party identity provider.** The following external links provide information about signing up with supported identity providers:
   - [Login with Amazon Developer Center](http://login.amazon.com/)
   - [Registration](https://business.facebook.com/business/loginpage) on the Facebook site
   - [Using OAuth 2.0 to Access Google APIs](https://developers.google.com/accounts/docs/OAuth2) on the Google site

1. **Register your app with the identity provider.** When you do this, the provider gives you an ID that's unique to your app. If you want your app to work with multiple identity providers, you need to obtain an app ID from each provider.

1. **Create one or more IAM roles.** You need one role for each identity provider for each app. For example, you might create a role that can be assumed by an app where the user signed in using Login with Amazon, a second role for the same app where the user has signed in using Facebook, and a third role for the app where users sign in using Google.

   As part of the role creation process, you need to attach an IAM policy to the role. Your policy document should define the DynamoDB resources required by your app, and the permissions for accessing those resources.

For more information, see [About Web Identity Federation](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_providers_oidc.html) in *IAM User Guide*.

> [!NOTE]
> As an alternative to AWS Security Token Service, you can use Amazon Cognito. Amazon Cognito is the preferred service for managing temporary credentials for mobile apps. For more information, see [Getting credentials](https://docs.aws.amazon.com/cognito/latest/developerguide/getting-credentials.html) in the *Amazon Cognito Developer Guide.*

### Generating an IAM policy using the DynamoDB console

The DynamoDB console can help you create an IAM policy for use with web identity federation. To do this, you choose a DynamoDB table and specify the identity provider, actions, and attributes to be included in the policy. The DynamoDB console then generates a policy that you can attach to an IAM role.

1. Sign in to the AWS Management Console and open the DynamoDB console at [https://console.aws.amazon.com/dynamodb/](https://console.aws.amazon.com/dynamodb/).

1. In the navigation pane, choose **Tables**.

1. In the list of tables, choose the table for which you want to create the IAM policy.

1. Select the **Actions** button, and choose **Create Access Control Policy**.

1. Choose the identity provider, actions, and attributes for the policy.

    When the settings are as you want them, choose **Generate Policy**. The generated policy appears.

1. Choose **See Documentation**, and follow the steps required to attach the generated policy to an IAM role.

Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WIF.html

```json
{
   "Version":"2012-10-17",
   "Statement":[
      {
         "Sid":"AllowAccessToOnlyItemsMatchingUserID",
         "Effect":"Allow",
         "Action":[
            "dynamodb:GetItem",
            "dynamodb:BatchGetItem",
            "dynamodb:Query",
            "dynamodb:PutItem",
            "dynamodb:UpdateItem",
            "dynamodb:DeleteItem",
            "dynamodb:BatchWriteItem"
         ],
         "Resource":[
            "arn:aws:dynamodb:us-west-2:123456789012:table/GameScores"
         ],
         "Condition":{
            "ForAllValues:StringEquals":{
               "dynamodb:LeadingKeys":[
                  "${www.amazon.com:user_id}"
               ],
               "dynamodb:Attributes":[
                  "UserId",
                  "GameTitle",
                  "Wins",
                  "Losses",
                  "TopScore",
                  "TopScoreDateTime"
               ]
            },
            "StringEqualsIfExists":{
               "dynamodb:Select":"SPECIFIC_ATTRIBUTES",
               "dynamodb:ReturnValues":[
                  "NONE",
                  "UPDATED_OLD",
                  "UPDATED_NEW"
               ]
            }
         }
      }
   ]
}
```

## Notes

- Source: https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WIF.PreparingForUse.html (Markdown twin https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WIF.PreparingForUse.md; retrieved 2026-12-02; guide Document history latest entry 2026-11-20)
- Snippet taken from https://docs.aws.amazon.com/amazondynamodb/latest/developerguide/WIF.html (retrieved 2026-12-02): the policy for the web identity federation role that step 3 of this page asks you to attach.
- Mechanical change (MD030): extra spaces after list markers were removed; the wording is unchanged.
<!-- markdownlint-disable MD037 -->
- Corrected from the official docs: the source says "**Create one or more IAM roles. **You need"; the space inside the emphasis marker was moved outside it (MD037).
<!-- markdownlint-enable MD037 -->

## Related

- [Using web identity federation](./wif.md)
- [Writing your app to use web identity federation](./wif-runningyourapp.md)
- [Using IAM policy conditions for fine-grained access control](./specifying-conditions.md)
- [security](./README.md)
