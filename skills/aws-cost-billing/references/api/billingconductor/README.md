# AWSBillingConductor API (billingconductor)

| Name | Description | Path |
|---|---|---|
| `AssociateAccounts` | Connects an array of account IDs in a consolidated billing family to a predefined billing group. | [operations-1.md](operations-1.md#associateaccounts) |
| `AssociatePricingRules` | Connects an array of `PricingRuleArns` to a defined `PricingPlan`. | [operations-1.md](operations-1.md#associatepricingrules) |
| `BatchAssociateResourcesToCustomLineItem` | Associates a batch of resources to a percentage custom line item. | [operations-1.md](operations-1.md#batchassociateresourcestocustomlineitem) |
| `BatchDisassociateResourcesFromCustomLineItem` | Disassociates a batch of resources from a percentage custom line item. | [operations-1.md](operations-1.md#batchdisassociateresourcesfromcustomlineitem) |
| `CreateBillingGroup` | Creates a billing group that resembles a consolidated billing family that Amazon Web Services charges, based off of the ... | [operations-1.md](operations-1.md#createbillinggroup) |
| `CreateCustomLineItem` | Creates a custom line item that can be used to create a one-time fixed charge that can be applied to a single billing ... | [operations-1.md](operations-1.md#createcustomlineitem) |
| `CreatePricingPlan` | Creates a pricing plan that is used for computing Amazon Web Services charges for billing groups. | [operations-1.md](operations-1.md#createpricingplan) |
| `CreatePricingRule` | Creates a pricing rule can be associated to a pricing plan, or a set of pricing plans. | [operations-1.md](operations-1.md#createpricingrule) |
| `DeleteBillingGroup` | Deletes a billing group. | [operations-1.md](operations-1.md#deletebillinggroup) |
| `DeleteCustomLineItem` | Deletes the custom line item identified by the given ARN in the current, or previous billing period. | [operations-1.md](operations-1.md#deletecustomlineitem) |
| `DeletePricingPlan` | Deletes a pricing plan. | [operations-1.md](operations-1.md#deletepricingplan) |
| `DeletePricingRule` | Deletes the pricing rule that's identified by the input Amazon Resource Name (ARN). | [operations-1.md](operations-1.md#deletepricingrule) |
| `DisassociateAccounts` | Removes the specified list of account IDs from the given billing group. | [operations-1.md](operations-1.md#disassociateaccounts) |
| `DisassociatePricingRules` | Disassociates a list of pricing rules from a pricing plan. | [operations-1.md](operations-1.md#disassociatepricingrules) |
| `GetBillingGroupCostReport` | Retrieves the margin summary report, which includes the Amazon Web Services cost and charged amount (pro forma cost) by ... | [operations-1.md](operations-1.md#getbillinggroupcostreport) |
| `GetBillingTransferPreference` | Retrieves the auto billing group creation preference for a billing transfer. | [operations-1.md](operations-1.md#getbillingtransferpreference) |
| `ListAccountAssociations` | This is a paginated call to list linked accounts that are linked to the payer account for the specified time period. | [operations-1.md](operations-1.md#listaccountassociations) |
| `ListBillingGroupCostReports` | A paginated call to retrieve a summary report of actual Amazon Web Services charges and the calculated Amazon Web ... | [operations-1.md](operations-1.md#listbillinggroupcostreports) |
| `ListBillingGroups` | A paginated call to retrieve a list of billing groups for the given billing period. | [operations-1.md](operations-1.md#listbillinggroups) |
| `ListCustomLineItemVersions` | A paginated call to get a list of all custom line item versions. | [operations-1.md](operations-1.md#listcustomlineitemversions) |
| `ListCustomLineItems` | A paginated call to get a list of all custom line items (FFLIs) for the given billing period. | [operations-1.md](operations-1.md#listcustomlineitems) |
| `ListPricingPlans` | A paginated call to get pricing plans for the given billing period. | [operations-1.md](operations-1.md#listpricingplans) |
| `ListPricingPlansAssociatedWithPricingRule` | A list of the pricing plans that are associated with a pricing rule. | [operations-1.md](operations-1.md#listpricingplansassociatedwithpricingrule) |
| `ListPricingRules` | Describes a pricing rule that can be associated to a pricing plan, or set of pricing plans. | [operations-1.md](operations-1.md#listpricingrules) |
| `ListPricingRulesAssociatedToPricingPlan` | Lists the pricing rules that are associated with a pricing plan. | [operations-1.md](operations-1.md#listpricingrulesassociatedtopricingplan) |
| `ListResourcesAssociatedToCustomLineItem` | List the resources that are associated to a custom line item. | [operations-1.md](operations-1.md#listresourcesassociatedtocustomlineitem) |
| `ListTagsForResource` | A list the tags for a resource. | [operations-1.md](operations-1.md#listtagsforresource) |
| `TagResource` | Associates the specified tags to a resource with the specified `resourceArn`. | [operations-1.md](operations-1.md#tagresource) |
| `UntagResource` | Deletes specified tags from a resource. | [operations-1.md](operations-1.md#untagresource) |
| `UpdateBillingGroup` | This updates an existing billing group. | [operations-1.md](operations-1.md#updatebillinggroup) |
| `UpdateBillingTransferPreference` | Sets the auto billing group creation preference for a billing transfer. | [operations-1.md](operations-1.md#updatebillingtransferpreference) |
| `UpdateCustomLineItem` | Update an existing custom line item in the current or previous billing period. | [operations-1.md](operations-1.md#updatecustomlineitem) |
| `UpdatePricingPlan` | This updates an existing pricing plan. | [operations-1.md](operations-1.md#updatepricingplan) |
| `UpdatePricingRule` | Updates an existing pricing rule. | [operations-1.md](operations-1.md#updatepricingrule) |
| Data types | Structures, unions, enums and errors referenced by the operations of `billingconductor`. | [shapes-1.md](shapes-1.md) |
