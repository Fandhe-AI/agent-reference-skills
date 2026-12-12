---
source:
  - https://recommender.googleapis.com/$discovery/rest?version=v1
  - https://recommender.googleapis.com/$discovery/rest?version=v1beta1
---

# Recommender API REST API (recommender)

## Signature / Usage

Base URL: `https://recommender.googleapis.com`. Methods are listed by `id`; the `Versions` line shows which API versions define the method (preferred: v1). The URL and parameters shown for a method come from the first version on its `Versions` line; a request or response type marked with a version, such as `Type` (v1), applies to that version and links to the definition of that version, a type marked with several versions, such as `Type` (v1, v1beta1), has one definition for those versions, a type marked "same fields in ..." has one definition for those versions, but the types it references differ by version, and an unmarked type is the same in every listed version, including the types it references. For the URL and parameters of another version, see the pinned Discovery document of that version linked on the `Generated from` line in Notes.

### `recommender.billingAccounts.locations.insightTypes.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested InsightTypeConfig. There is only one instance of the config for each InsightType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.billingAccounts.locations.insightTypes.insights.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested insight. Requires the recommender.\*.get IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.billingAccounts.locations.insightTypes.insights.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/insights`
- Lists insights for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListInsightsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listinsightsresponse), [`GoogleCloudRecommenderV1beta1ListInsightsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listinsightsresponse)

### `recommender.billingAccounts.locations.insightTypes.insights.markAccepted`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markAccepted`
- Marks the Insight State as Accepted. Users can use this method to indicate to the Recommender API that they have applied some action based on the insight. This stops the insight content from being updated. MarkInsightAccepted can be applied to insights in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkInsightAcceptedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markinsightacceptedrequest), [`GoogleCloudRecommenderV1beta1MarkInsightAcceptedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markinsightacceptedrequest); Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.billingAccounts.locations.insightTypes.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates an InsightTypeConfig change. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig); Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.billingAccounts.locations.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/{+name}/locations`
- Lists locations with recommendations or insights.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `recommender.billingAccounts.locations.recommenders.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested Recommender Config. There is only one instance of the config for each Recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.billingAccounts.locations.recommenders.recommendations.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested recommendation. Requires the recommender.\*.get IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.billingAccounts.locations.recommenders.recommendations.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/recommendations`
- Lists recommendations for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListRecommendationsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listrecommendationsresponse), [`GoogleCloudRecommenderV1beta1ListRecommendationsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listrecommendationsresponse)

### `recommender.billingAccounts.locations.recommenders.recommendations.markClaimed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markClaimed`
- Marks the Recommendation State as Claimed. Users can use this method to indicate to the Recommender API that they are starting to apply the recommendation themselves. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationClaimed can be applied to recommendations in CLAIMED, SUCCEEDED, FAILED, or ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationClaimedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationclaimedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationClaimedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationclaimedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.billingAccounts.locations.recommenders.recommendations.markDismissed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markDismissed`
- Mark the Recommendation State as Dismissed. Users can use this method to indicate to the Recommender API that an ACTIVE recommendation has to be marked back as DISMISSED. MarkRecommendationDismissed can be applied to recommendations in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationDismissedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationdismissedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationDismissedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationdismissedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.billingAccounts.locations.recommenders.recommendations.markFailed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markFailed`
- Marks the Recommendation State as Failed. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation failed. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationFailed can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationFailedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationfailedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationFailedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationfailedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.billingAccounts.locations.recommenders.recommendations.markSucceeded`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markSucceeded`
- Marks the Recommendation State as Succeeded. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation was successful. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationSucceeded can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationSucceededRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationsucceededrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationSucceededRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationsucceededrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.billingAccounts.locations.recommenders.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates a Recommender Config. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig); Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.folders.locations.insightTypes.insights.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested insight. Requires the recommender.\*.get IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.folders.locations.insightTypes.insights.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/insights`
- Lists insights for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListInsightsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listinsightsresponse), [`GoogleCloudRecommenderV1beta1ListInsightsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listinsightsresponse)

### `recommender.folders.locations.insightTypes.insights.markAccepted`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markAccepted`
- Marks the Insight State as Accepted. Users can use this method to indicate to the Recommender API that they have applied some action based on the insight. This stops the insight content from being updated. MarkInsightAccepted can be applied to insights in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkInsightAcceptedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markinsightacceptedrequest), [`GoogleCloudRecommenderV1beta1MarkInsightAcceptedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markinsightacceptedrequest); Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.folders.locations.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/{+name}/locations`
- Lists locations with recommendations or insights.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `recommender.folders.locations.recommenders.recommendations.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested recommendation. Requires the recommender.\*.get IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.folders.locations.recommenders.recommendations.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/recommendations`
- Lists recommendations for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListRecommendationsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listrecommendationsresponse), [`GoogleCloudRecommenderV1beta1ListRecommendationsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listrecommendationsresponse)

### `recommender.folders.locations.recommenders.recommendations.markClaimed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markClaimed`
- Marks the Recommendation State as Claimed. Users can use this method to indicate to the Recommender API that they are starting to apply the recommendation themselves. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationClaimed can be applied to recommendations in CLAIMED, SUCCEEDED, FAILED, or ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationClaimedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationclaimedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationClaimedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationclaimedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.folders.locations.recommenders.recommendations.markDismissed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markDismissed`
- Mark the Recommendation State as Dismissed. Users can use this method to indicate to the Recommender API that an ACTIVE recommendation has to be marked back as DISMISSED. MarkRecommendationDismissed can be applied to recommendations in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationDismissedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationdismissedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationDismissedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationdismissedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.folders.locations.recommenders.recommendations.markFailed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markFailed`
- Marks the Recommendation State as Failed. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation failed. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationFailed can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationFailedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationfailedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationFailedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationfailedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.folders.locations.recommenders.recommendations.markSucceeded`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markSucceeded`
- Marks the Recommendation State as Succeeded. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation was successful. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationSucceeded can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationSucceededRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationsucceededrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationSucceededRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationsucceededrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.insightTypes.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/insightTypes`
- Lists available InsightTypes. No IAM permissions are required.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommenderV1beta1ListInsightTypesResponse`

### `recommender.organizations.locations.insightTypes.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested InsightTypeConfig. There is only one instance of the config for each InsightType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.organizations.locations.insightTypes.insights.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested insight. Requires the recommender.\*.get IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.organizations.locations.insightTypes.insights.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/insights`
- Lists insights for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListInsightsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listinsightsresponse), [`GoogleCloudRecommenderV1beta1ListInsightsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listinsightsresponse)

### `recommender.organizations.locations.insightTypes.insights.markAccepted`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markAccepted`
- Marks the Insight State as Accepted. Users can use this method to indicate to the Recommender API that they have applied some action based on the insight. This stops the insight content from being updated. MarkInsightAccepted can be applied to insights in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkInsightAcceptedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markinsightacceptedrequest), [`GoogleCloudRecommenderV1beta1MarkInsightAcceptedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markinsightacceptedrequest); Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.organizations.locations.insightTypes.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates an InsightTypeConfig change. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig); Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.organizations.locations.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/{+name}/locations`
- Lists locations with recommendations or insights.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `recommender.organizations.locations.recommenders.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested Recommender Config. There is only one instance of the config for each Recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.organizations.locations.recommenders.recommendations.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested recommendation. Requires the recommender.\*.get IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.organizations.locations.recommenders.recommendations.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/recommendations`
- Lists recommendations for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListRecommendationsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listrecommendationsresponse), [`GoogleCloudRecommenderV1beta1ListRecommendationsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listrecommendationsresponse)

### `recommender.organizations.locations.recommenders.recommendations.markClaimed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markClaimed`
- Marks the Recommendation State as Claimed. Users can use this method to indicate to the Recommender API that they are starting to apply the recommendation themselves. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationClaimed can be applied to recommendations in CLAIMED, SUCCEEDED, FAILED, or ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationClaimedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationclaimedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationClaimedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationclaimedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.organizations.locations.recommenders.recommendations.markDismissed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markDismissed`
- Mark the Recommendation State as Dismissed. Users can use this method to indicate to the Recommender API that an ACTIVE recommendation has to be marked back as DISMISSED. MarkRecommendationDismissed can be applied to recommendations in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationDismissedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationdismissedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationDismissedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationdismissedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.organizations.locations.recommenders.recommendations.markFailed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markFailed`
- Marks the Recommendation State as Failed. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation failed. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationFailed can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationFailedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationfailedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationFailedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationfailedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.organizations.locations.recommenders.recommendations.markSucceeded`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markSucceeded`
- Marks the Recommendation State as Succeeded. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation was successful. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationSucceeded can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationSucceededRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationsucceededrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationSucceededRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationsucceededrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.organizations.locations.recommenders.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates a Recommender Config. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig); Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.projects.locations.insightTypes.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested InsightTypeConfig. There is only one instance of the config for each InsightType.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.projects.locations.insightTypes.insights.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested insight. Requires the recommender.\*.get IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.projects.locations.insightTypes.insights.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/insights`
- Lists insights for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified insight type.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListInsightsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listinsightsresponse), [`GoogleCloudRecommenderV1beta1ListInsightsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listinsightsresponse)

### `recommender.projects.locations.insightTypes.insights.markAccepted`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markAccepted`
- Marks the Insight State as Accepted. Users can use this method to indicate to the Recommender API that they have applied some action based on the insight. This stops the insight content from being updated. MarkInsightAccepted can be applied to insights in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified insight.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkInsightAcceptedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markinsightacceptedrequest), [`GoogleCloudRecommenderV1beta1MarkInsightAcceptedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markinsightacceptedrequest); Response: [`GoogleCloudRecommenderV1Insight` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insight), [`GoogleCloudRecommenderV1beta1Insight` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insight)

### `recommender.projects.locations.insightTypes.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates an InsightTypeConfig change. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig); Response: [`GoogleCloudRecommenderV1InsightTypeConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1insighttypeconfig), [`GoogleCloudRecommenderV1beta1InsightTypeConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1insighttypeconfig)

### `recommender.projects.locations.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/{+name}/locations`
- Lists locations with recommendations or insights.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudLocationListLocationsResponse`

### `recommender.projects.locations.recommenders.getConfig`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested Recommender Config. There is only one instance of the config for each Recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.projects.locations.recommenders.recommendations.get`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+name}`
- Gets the requested recommendation. Requires the recommender.\*.get IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.projects.locations.recommenders.recommendations.list`

- Versions: v1, v1beta1
- `GET https://recommender.googleapis.com/v1/{+parent}/recommendations`
- Lists recommendations for the specified Cloud Resource. Requires the recommender.\*.list IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: [`GoogleCloudRecommenderV1ListRecommendationsResponse` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1listrecommendationsresponse), [`GoogleCloudRecommenderV1beta1ListRecommendationsResponse` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1listrecommendationsresponse)

### `recommender.projects.locations.recommenders.recommendations.markClaimed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markClaimed`
- Marks the Recommendation State as Claimed. Users can use this method to indicate to the Recommender API that they are starting to apply the recommendation themselves. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationClaimed can be applied to recommendations in CLAIMED, SUCCEEDED, FAILED, or ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationClaimedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationclaimedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationClaimedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationclaimedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.projects.locations.recommenders.recommendations.markDismissed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markDismissed`
- Mark the Recommendation State as Dismissed. Users can use this method to indicate to the Recommender API that an ACTIVE recommendation has to be marked back as DISMISSED. MarkRecommendationDismissed can be applied to recommendations in ACTIVE state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationDismissedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationdismissedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationDismissedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationdismissedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.projects.locations.recommenders.recommendations.markFailed`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markFailed`
- Marks the Recommendation State as Failed. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation failed. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationFailed can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationFailedRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationfailedrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationFailedRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationfailedrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.projects.locations.recommenders.recommendations.markSucceeded`

- Versions: v1, v1beta1
- `POST https://recommender.googleapis.com/v1/{+name}:markSucceeded`
- Marks the Recommendation State as Succeeded. Users can use this method to indicate to the Recommender API that they have applied the recommendation themselves, and the operation was successful. This stops the recommendation content from being updated. Associated insights are frozen and placed in the ACCEPTED state. MarkRecommendationSucceeded can be applied to recommendations in ACTIVE, CLAIMED, SUCCEEDED, or FAILED state. Requires the recommender.\*.update IAM permission for the specified recommender.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1MarkRecommendationSucceededRequest` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1markrecommendationsucceededrequest), [`GoogleCloudRecommenderV1beta1MarkRecommendationSucceededRequest` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1markrecommendationsucceededrequest); Response: [`GoogleCloudRecommenderV1Recommendation` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommendation), [`GoogleCloudRecommenderV1beta1Recommendation` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommendation)

### `recommender.projects.locations.recommenders.updateConfig`

- Versions: v1, v1beta1
- `PATCH https://recommender.googleapis.com/v1/{+name}`
- Updates a Recommender Config. This will create a new revision of the config.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig); Response: [`GoogleCloudRecommenderV1RecommenderConfig` (v1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1recommenderconfig), [`GoogleCloudRecommenderV1beta1RecommenderConfig` (v1beta1)](../../rest-schemas/recommender/recommender.md#googlecloudrecommenderv1beta1recommenderconfig)

### `recommender.recommenders.list`

- Versions: v1beta1
- `GET https://recommender.googleapis.com/v1beta1/recommenders`
- Lists all available Recommenders. No IAM permissions are required.
- Scopes: `https://www.googleapis.com/auth/cloud-platform`
- Request: —; Response: `GoogleCloudRecommenderV1beta1ListRecommendersResponse`

### Example request

Generated from the Discovery entry of `recommender.billingAccounts.locations.insightTypes.getConfig` (not in the official docs); replace the upper-case placeholders (path variables from the method's `flatPath`; URL-encode query values) and `ACCESS_TOKEN`. `ACCESS_TOKEN` is an OAuth 2.0 access token for a principal allowed to call the method; the Google Cloud client libraries (the gcp-client-libraries skill) obtain and send it:

```http
GET /v1/billingAccounts/BILLING_ACCOUNT/locations/LOCATION/insightTypes/INSIGHT_TYPE/config HTTP/1.1
Host: recommender.googleapis.com
Authorization: Bearer ACCESS_TOKEN
```

## Options / Props

### `recommender.billingAccounts.locations.insightTypes.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the InsightTypeConfig to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config`. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.projects.locations.insightTypes.getConfig`), `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.projects.locations.insightTypes.getConfig`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.organizations.locations.insightTypes.getConfig`) name other routes, not this method (see Notes). |

### `recommender.billingAccounts.locations.insightTypes.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.billingAccounts.locations.insightTypes.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ INSIGHT_TYPE_ID refers to supported insight types: https://cloud.google.com/recommender/docs/insights/insight-types. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/insightTypes/{insightTypesId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.folders.locations.insightTypes.insights.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.organizations.locations.insightTypes.insights.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `stateInfo.state` \* `insightSubtype` \* `severity` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `insightSubtype = PERMISSIONS_USAGE` \* `severity = CRITICAL OR severity = HIGH` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (severity = CRITICAL OR severity = HIGH)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListInsightsResponse`); pass its value as `pageToken`. |

### `recommender.billingAccounts.locations.insightTypes.insights.markAccepted` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.billingAccounts.locations.insightTypes.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of insight type config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/insightTypes/\[INSIGHT_TYPE_ID\]/config. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.billingAccounts.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `recommender.billingAccounts.locations.recommenders.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Recommendation Config to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config`. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.projects.locations.recommenders.getConfig`), `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.projects.locations.recommenders.getConfig`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.organizations.locations.recommenders.getConfig`) name other routes, not this method (see Notes). |

### `recommender.billingAccounts.locations.recommenders.recommendations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.billingAccounts.locations.recommenders.recommendations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ RECOMMENDER_ID refers to supported recommenders: https://cloud.google.com/recommender/docs/recommenders. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.folders.locations.recommenders.recommendations.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.organizations.locations.recommenders.recommendations.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Filter expression to restrict the recommendations returned. Supported filter fields: \* `state_info.state` \* `recommenderSubtype` \* `priority` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `recommenderSubtype = REMOVE_ROLE OR recommenderSubtype = REPLACE_ROLE` \* `priority = P1 OR priority = P2` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (priority = P1 OR priority = P2)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListRecommendationsResponse`); pass its value as `pageToken`. |

### `recommender.billingAccounts.locations.recommenders.recommendations.markClaimed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.billingAccounts.locations.recommenders.recommendations.markDismissed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.billingAccounts.locations.recommenders.recommendations.markFailed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.billingAccounts.locations.recommenders.recommendations.markSucceeded` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.billingAccounts.locations.recommenders.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of recommender config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/recommenders/\[RECOMMENDER_ID\]/config. Format for this method (from its `flatPath`): `billingAccounts/{billingAccountsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.folders.locations.insightTypes.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.folders.locations.insightTypes.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ INSIGHT_TYPE_ID refers to supported insight types: https://cloud.google.com/recommender/docs/insights/insight-types. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/insightTypes/{insightTypesId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.billingAccounts.locations.insightTypes.insights.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.organizations.locations.insightTypes.insights.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `stateInfo.state` \* `insightSubtype` \* `severity` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `insightSubtype = PERMISSIONS_USAGE` \* `severity = CRITICAL OR severity = HIGH` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (severity = CRITICAL OR severity = HIGH)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListInsightsResponse`); pass its value as `pageToken`. |

### `recommender.folders.locations.insightTypes.insights.markAccepted` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.folders.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `folders/{foldersId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `recommender.folders.locations.recommenders.recommendations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.folders.locations.recommenders.recommendations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ RECOMMENDER_ID refers to supported recommenders: https://cloud.google.com/recommender/docs/recommenders. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.billingAccounts.locations.recommenders.recommendations.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.organizations.locations.recommenders.recommendations.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Filter expression to restrict the recommendations returned. Supported filter fields: \* `state_info.state` \* `recommenderSubtype` \* `priority` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `recommenderSubtype = REMOVE_ROLE OR recommenderSubtype = REPLACE_ROLE` \* `priority = P1 OR priority = P2` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (priority = P1 OR priority = P2)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListRecommendationsResponse`); pass its value as `pageToken`. |

### `recommender.folders.locations.recommenders.recommendations.markClaimed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.folders.locations.recommenders.recommendations.markDismissed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.folders.locations.recommenders.recommendations.markFailed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.folders.locations.recommenders.recommendations.markSucceeded` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `folders/{foldersId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.insightTypes.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The number of InsightTypes to return per page. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListRecommenders` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1beta1ListInsightTypesResponse`); pass its value as `pageToken`. |

### `recommender.organizations.locations.insightTypes.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the InsightTypeConfig to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.projects.locations.insightTypes.getConfig`), `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.projects.locations.insightTypes.getConfig`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.billingAccounts.locations.insightTypes.getConfig`) name other routes, not this method (see Notes). |

### `recommender.organizations.locations.insightTypes.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.organizations.locations.insightTypes.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ INSIGHT_TYPE_ID refers to supported insight types: https://cloud.google.com/recommender/docs/insights/insight-types. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insightTypes/{insightTypesId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.projects.locations.insightTypes.insights.list`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.billingAccounts.locations.insightTypes.insights.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.folders.locations.insightTypes.insights.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `stateInfo.state` \* `insightSubtype` \* `severity` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `insightSubtype = PERMISSIONS_USAGE` \* `severity = CRITICAL OR severity = HIGH` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (severity = CRITICAL OR severity = HIGH)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListInsightsResponse`); pass its value as `pageToken`. |

### `recommender.organizations.locations.insightTypes.insights.markAccepted` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.organizations.locations.insightTypes.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of insight type config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/insightTypes/\[INSIGHT_TYPE_ID\]/config. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.organizations.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `organizations/{organizationsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `recommender.organizations.locations.recommenders.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Recommendation Config to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config`. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.projects.locations.recommenders.getConfig`), `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.projects.locations.recommenders.getConfig`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.billingAccounts.locations.recommenders.getConfig`) name other routes, not this method (see Notes). |

### `recommender.organizations.locations.recommenders.recommendations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.organizations.locations.recommenders.recommendations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ RECOMMENDER_ID refers to supported recommenders: https://cloud.google.com/recommender/docs/recommenders. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}`. In the text, `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.projects.locations.recommenders.recommendations.list`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.billingAccounts.locations.recommenders.recommendations.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.folders.locations.recommenders.recommendations.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Filter expression to restrict the recommendations returned. Supported filter fields: \* `state_info.state` \* `recommenderSubtype` \* `priority` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `recommenderSubtype = REMOVE_ROLE OR recommenderSubtype = REPLACE_ROLE` \* `priority = P1 OR priority = P2` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (priority = P1 OR priority = P2)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListRecommendationsResponse`); pass its value as `pageToken`. |

### `recommender.organizations.locations.recommenders.recommendations.markClaimed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.organizations.locations.recommenders.recommendations.markDismissed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.organizations.locations.recommenders.recommendations.markFailed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.organizations.locations.recommenders.recommendations.markSucceeded` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.organizations.locations.recommenders.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of recommender config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/recommenders/\[RECOMMENDER_ID\]/config. Format for this method (from its `flatPath`): `organizations/{organizationsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.projects.locations.insightTypes.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the InsightTypeConfig to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. In the text, `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.organizations.locations.insightTypes.getConfig`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]/config` (route of `recommender.billingAccounts.locations.insightTypes.getConfig`) name other routes, not this method (see Notes). |

### `recommender.projects.locations.insightTypes.insights.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.projects.locations.insightTypes.insights.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ INSIGHT_TYPE_ID refers to supported insight types: https://cloud.google.com/recommender/docs/insights/insight-types. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightTypes/{insightTypesId}`. In the text, `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.billingAccounts.locations.insightTypes.insights.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.folders.locations.insightTypes.insights.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/insightTypes/[INSIGHT_TYPE_ID]` (route of `recommender.organizations.locations.insightTypes.insights.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Optional. Filter expression to restrict the insights returned. Supported filter fields: \* `stateInfo.state` \* `insightSubtype` \* `severity` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `insightSubtype = PERMISSIONS_USAGE` \* `severity = CRITICAL OR severity = HIGH` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (severity = CRITICAL OR severity = HIGH)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListInsightsResponse`); pass its value as `pageToken`. |

### `recommender.projects.locations.insightTypes.insights.markAccepted` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the insight. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightTypes/{insightTypesId}/insights/{insightsId}`. |

### `recommender.projects.locations.insightTypes.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of insight type config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/insightTypes/\[INSIGHT_TYPE_ID\]/config. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/insightTypes/{insightTypesId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.projects.locations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | The resource that owns the locations collection, if applicable. Format for this method (from its `flatPath`): `projects/{projectsId}`. |
| `extraLocationTypes` | query | repeated string | no | Optional. Do not use this field unless explicitly documented otherwise. This is primarily for internal usage. |
| `filter` | query | string | no | A filter to narrow down results to a preferred subset. The filtering language accepts strings like `"displayName=tokyo"`, and is documented in more detail in AIP-160 (https://google.aip.dev/160). |
| `pageSize` | query | integer (int32) | no | The maximum number of results to return. If not set, the service selects a default. |
| `pageToken` | query | string | no | A page token received from the `next_page_token` field in the response. Send that page token to receive the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudLocationListLocationsResponse`); pass its value as `pageToken`. |

### `recommender.projects.locations.recommenders.getConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the Recommendation Config to get. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config`. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. In the text, `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.organizations.locations.recommenders.getConfig`), `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]/config` (route of `recommender.billingAccounts.locations.recommenders.getConfig`) name other routes, not this method (see Notes). |

### `recommender.projects.locations.recommenders.recommendations.get` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.projects.locations.recommenders.recommendations.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `parent` | path | string | yes | Required. The container resource on which to execute the request. Acceptable formats: \* `projects/[PROJECT_NUMBER]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `projects/[PROJECT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` \* `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` LOCATION here refers to GCP Locations: https://cloud.google.com/about/locations/ RECOMMENDER_ID refers to supported recommenders: https://cloud.google.com/recommender/docs/recommenders. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}`. In the text, `billingAccounts/[BILLING_ACCOUNT_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.billingAccounts.locations.recommenders.recommendations.list`), `folders/[FOLDER_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.folders.locations.recommenders.recommendations.list`), `organizations/[ORGANIZATION_ID]/locations/[LOCATION]/recommenders/[RECOMMENDER_ID]` (route of `recommender.organizations.locations.recommenders.recommendations.list`) name other routes, not this method (see Notes). |
| `filter` | query | string | no | Filter expression to restrict the recommendations returned. Supported filter fields: \* `state_info.state` \* `recommenderSubtype` \* `priority` \* `targetResources` Examples: \* `stateInfo.state = ACTIVE OR stateInfo.state = DISMISSED` \* `recommenderSubtype = REMOVE_ROLE OR recommenderSubtype = REPLACE_ROLE` \* `priority = P1 OR priority = P2` \* `targetResources : //compute.googleapis.com/projects/1234/zones/us-central1-a/instances/instance-1` \* `stateInfo.state = ACTIVE AND (priority = P1 OR priority = P2)` The max allowed filter length is 500 characters. (These expressions are based on the filter language described at https://google.aip.dev/160) |
| `pageSize` | query | integer (int32) | no | Optional. The maximum number of results to return from this request. Non-positive values are ignored. If not specified, the server will determine the number of results to return. |
| `pageToken` | query | string | no | Optional. If present, retrieves the next batch of results from the preceding call to this method. `page_token` must be the value of `next_page_token` from the previous response. The values of other method parameters must be identical to those in the previous call. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1ListRecommendationsResponse`); pass its value as `pageToken`. |

### `recommender.projects.locations.recommenders.recommendations.markClaimed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.projects.locations.recommenders.recommendations.markDismissed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.projects.locations.recommenders.recommendations.markFailed` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.projects.locations.recommenders.recommendations.markSucceeded` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Required. Name of the recommendation. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/recommendations/{recommendationsId}`. |

### `recommender.projects.locations.recommenders.updateConfig` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `name` | path | string | yes | Identifier. Name of recommender config. Eg, projects/\[PROJECT_NUMBER\]/locations/\[LOCATION\]/recommenders/\[RECOMMENDER_ID\]/config. Format for this method (from its `flatPath`): `projects/{projectsId}/locations/{locationsId}/recommenders/{recommendersId}/config`. |
| `updateMask` | query | string (google-fieldmask) | no | The list of fields to be updated. |
| `validateOnly` | query | boolean | no | If true, validate the request and preview the change, but do not actually update it. |

### `recommender.recommenders.list` parameters

| Parameter | In | Type | Required | Description |
|---|---|---|---|---|
| `pageSize` | query | integer (int32) | no | Optional. The number of RecommenderTypes to return per page. The service may return fewer than this value. |
| `pageToken` | query | string | no | Optional. A page token, received from a previous `ListRecommenders` call. Provide this to retrieve the subsequent page. In the REST JSON response the field is `nextPageToken` (`GoogleCloudRecommenderV1beta1ListRecommendersResponse`); pass its value as `pageToken`. |

## Notes

- Generated from the Discovery document(s) v1, v1beta1 of `recommender` (retrieved 2026-11-14; byte-identical to `googleapiclient/discovery_cache/documents/recommender.<version>.json` in google-api-python-client v2.202.0, commit `ff24987`, use these pinned files for type lookups: v1 (revision 20261101) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/recommender.v1.json, v1beta1 (revision 20261101) https://github.com/googleapis/google-api-python-client/blob/ff2498706a01b02e92e687e892d14c84772c5107/googleapiclient/discovery_cache/documents/recommender.v1beta1.json). Resources on this page: billingAccounts, folders, insightTypes, organizations, projects, recommenders.
- The Required column is `yes` for path variables and required parameters, and `conditional` when the description says "Required if ..." (mutually exclusive alternatives), when a `parent.child` parameter is required only inside an optional parent message or one branch of a oneof, or when the description says that some requests must specify it (for example, `options.requestedPolicyVersion` must be 3 to get a policy with conditional role bindings). Path variables are `yes` unless a note below names an alternative route without them.
- Message schemas (the request and response types named above) are listed under `references/rest-schemas/recommender/`; they are the `schemas` section of the pinned Discovery documents linked on the `Generated from` line.
- Regional endpoints: the Discovery documents (`recommender` v1 revision 20261101, v1beta1 revision 20261101) each list 36 endpoints of the form `https://recommender.LOCATION.rep.googleapis.com/` (Regional Endpoint), for LOCATION in `asia-south1`, `asia-south2`, `ca`, `ch`, `eu`, `europe-central2`, `europe-north1`, `europe-north2`, `europe-southwest1`, `europe-west1`, `europe-west10`, `europe-west12`, `europe-west3`, `europe-west4`, `europe-west5`, `europe-west6`, `europe-west8`, `europe-west9`, `in`, `me-central2`, `northamerica-northeast1`, `northamerica-northeast2`, `sa`, `us`, `us-central1`, `us-central2`, `us-east1`, `us-east4`, `us-east5`, `us-east7`, `us-south1`, `us-west1`, `us-west2`, `us-west3`, `us-west4`, `us-west8`. The method URLs above use the global host `https://recommender.googleapis.com/`; to send a request through one of these endpoints, replace the host with the endpoint for the resource's location (for example `https://recommender.us-central1.rep.googleapis.com/`) and keep the path.
- Added to the Discovery description: the `pageToken` rows of 14 methods (`recommender.billingAccounts.locations.insightTypes.insights.list` … `recommender.recommenders.list`) end with "In the REST JSON response the field is `nextPageToken` (...); pass its value as `pageToken`."; the Discovery descriptions do not say this. The name and the response type come from the same method in the Discovery document.
- Clarified from the Discovery document: where a path variable's description lists resource-name forms of several routes, the sentence "In the text, `X` names another route, not this method" names the forms whose collections differ from the method's `flatPath`; where every form in the description belongs to another route, the cell starts with the format for this method and quotes the Discovery description after it ("The Discovery description reads ..."); substituting such a form into this method's URL sends the request to the other route. The method ID in parentheses is the one method of this Discovery document whose `flatPath` has those collections and that has the same resource and verb (or the same verb, or for a single resource such as `cmekConfig` the matching `get...` / `update...` method); without one, use only the format for this method.
- Source: https://recommender.googleapis.com/$discovery/rest?version=v1, https://recommender.googleapis.com/$discovery/rest?version=v1beta1 (https://developers.google.com/discovery)

## Related

- [README.md](./README.md)
