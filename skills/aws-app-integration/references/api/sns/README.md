# Amazon Simple Notification Service API (sns)

| Name | Description | Path |
|---|---|---|
| `AddPermission` | Adds a statement to a topic's access control policy, granting access for the specified Amazon Web Services accounts to ... | [operations-1.md](operations-1.md#addpermission) |
| `CheckIfPhoneNumberIsOptedOut` | Accepts a phone number and indicates whether the phone holder has opted out of receiving SMS messages from your Amazon ... | [operations-1.md](operations-1.md#checkifphonenumberisoptedout) |
| `ConfirmSubscription` | Verifies an endpoint owner's intent to receive messages by validating the token sent to the endpoint by an earlier ... | [operations-1.md](operations-1.md#confirmsubscription) |
| `CreatePlatformApplication` | Creates a platform application object for one of the supported push notification services, such as APNS and GCM ... | [operations-1.md](operations-1.md#createplatformapplication) |
| `CreatePlatformEndpoint` | Creates an endpoint for a device and mobile app on one of the supported push notification services, such as GCM ... | [operations-1.md](operations-1.md#createplatformendpoint) |
| `CreateSMSSandboxPhoneNumber` | Adds a destination phone number to an Amazon Web Services account in the SMS sandbox and sends a one-time password ... | [operations-1.md](operations-1.md#createsmssandboxphonenumber) |
| `CreateTopic` | Creates a topic to which notifications can be published. | [operations-1.md](operations-1.md#createtopic) |
| `DeleteEndpoint` | Deletes the endpoint for a device and mobile app from Amazon SNS. | [operations-1.md](operations-1.md#deleteendpoint) |
| `DeletePlatformApplication` | Deletes a platform application object for one of the supported push notification services, such as APNS and GCM ... | [operations-1.md](operations-1.md#deleteplatformapplication) |
| `DeleteSMSSandboxPhoneNumber` | Deletes an Amazon Web Services account's verified or pending phone number from the SMS sandbox. | [operations-1.md](operations-1.md#deletesmssandboxphonenumber) |
| `DeleteTopic` | Deletes a topic and all its subscriptions. | [operations-1.md](operations-1.md#deletetopic) |
| `GetDataProtectionPolicy` | Retrieves the specified inline `DataProtectionPolicy` document that is stored in the specified Amazon SNS topic. | [operations-1.md](operations-1.md#getdataprotectionpolicy) |
| `GetEndpointAttributes` | Retrieves the endpoint attributes for a device on one of the supported push notification services, such as GCM ... | [operations-1.md](operations-1.md#getendpointattributes) |
| `GetPlatformApplicationAttributes` | Retrieves the attributes of the platform application object for the supported push notification services, such as APNS ... | [operations-1.md](operations-1.md#getplatformapplicationattributes) |
| `GetSMSAttributes` | Returns the settings for sending SMS messages from your Amazon Web Services account. | [operations-1.md](operations-1.md#getsmsattributes) |
| `GetSMSSandboxAccountStatus` | Retrieves the SMS sandbox status for the calling Amazon Web Services account in the target Amazon Web Services Region. | [operations-1.md](operations-1.md#getsmssandboxaccountstatus) |
| `GetSubscriptionAttributes` | Returns all of the properties of a subscription. | [operations-1.md](operations-1.md#getsubscriptionattributes) |
| `GetTopicAttributes` | Returns all of the properties of a topic. | [operations-1.md](operations-1.md#gettopicattributes) |
| `ListEndpointsByPlatformApplication` | Lists the endpoints and endpoint attributes for devices in a supported push notification service, such as GCM (Firebase ... | [operations-1.md](operations-1.md#listendpointsbyplatformapplication) |
| `ListOriginationNumbers` | Lists the calling Amazon Web Services account's dedicated origination numbers and their metadata. | [operations-1.md](operations-1.md#listoriginationnumbers) |
| `ListPhoneNumbersOptedOut` | Returns a list of phone numbers that are opted out, meaning you cannot send SMS messages to them. | [operations-1.md](operations-1.md#listphonenumbersoptedout) |
| `ListPlatformApplications` | Lists the platform application objects for the supported push notification services, such as APNS and GCM (Firebase ... | [operations-1.md](operations-1.md#listplatformapplications) |
| `ListSMSSandboxPhoneNumbers` | Lists the calling Amazon Web Services account's current verified and pending destination phone numbers in the SMS ... | [operations-1.md](operations-1.md#listsmssandboxphonenumbers) |
| `ListSubscriptions` | Returns a list of the requester's subscriptions. | [operations-1.md](operations-1.md#listsubscriptions) |
| `ListSubscriptionsByTopic` | Returns a list of the subscriptions to a specific topic. | [operations-1.md](operations-1.md#listsubscriptionsbytopic) |
| `ListTagsForResource` | List all tags added to the specified Amazon SNS topic. | [operations-1.md](operations-1.md#listtagsforresource) |
| `ListTopics` | Returns a list of the requester's topics. | [operations-1.md](operations-1.md#listtopics) |
| `OptInPhoneNumber` | Use this request to opt in a phone number that is opted out, which enables you to resume sending SMS messages to the ... | [operations-1.md](operations-1.md#optinphonenumber) |
| `Publish` | Sends a message to an Amazon SNS topic, a text message (SMS message) directly to a phone number, or a message to a ... | [operations-1.md](operations-1.md#publish) |
| `PublishBatch` | Publishes up to 10 messages to the specified topic in a single batch. | [operations-1.md](operations-1.md#publishbatch) |
| `PutDataProtectionPolicy` | Adds or updates an inline policy document that is stored in the specified Amazon SNS topic. | [operations-1.md](operations-1.md#putdataprotectionpolicy) |
| `RemovePermission` | Removes a statement from a topic's access control policy. | [operations-1.md](operations-1.md#removepermission) |
| `SetEndpointAttributes` | Sets the attributes for an endpoint for a device on one of the supported push notification services, such as GCM ... | [operations-1.md](operations-1.md#setendpointattributes) |
| `SetPlatformApplicationAttributes` | Sets the attributes of the platform application object for the supported push notification services, such as APNS and ... | [operations-1.md](operations-1.md#setplatformapplicationattributes) |
| `SetSMSAttributes` | Use this request to set the default settings for sending SMS messages and receiving daily SMS usage reports. | [operations-1.md](operations-1.md#setsmsattributes) |
| `SetSubscriptionAttributes` | Allows a subscription owner to set an attribute of the subscription to a new value. | [operations-1.md](operations-1.md#setsubscriptionattributes) |
| `SetTopicAttributes` | Allows a topic owner to set an attribute of the topic to a new value. | [operations-1.md](operations-1.md#settopicattributes) |
| `Subscribe` | Subscribes an endpoint to an Amazon SNS topic. | [operations-1.md](operations-1.md#subscribe) |
| `TagResource` | Add tags to the specified Amazon SNS topic. | [operations-1.md](operations-1.md#tagresource) |
| `Unsubscribe` | Deletes a subscription. | [operations-1.md](operations-1.md#unsubscribe) |
| `UntagResource` | Remove tags from the specified Amazon SNS topic. | [operations-1.md](operations-1.md#untagresource) |
| `VerifySMSSandboxPhoneNumber` | Verifies a destination phone number with a one-time password (OTP) for the calling Amazon Web Services account. | [operations-1.md](operations-1.md#verifysmssandboxphonenumber) |
| Data types | Structures, unions, enums and errors referenced by the operations of `sns`. | [shapes-1.md](shapes-1.md) |
