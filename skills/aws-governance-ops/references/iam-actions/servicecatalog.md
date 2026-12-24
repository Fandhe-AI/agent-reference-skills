---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html
---

# AWS Service Catalog IAM actions, resources and condition keys (`servicecatalog`)

## Signature / Usage

Use `servicecatalog:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `servicecatalog` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/servicecatalog/latest/adminguide/security_iam_service-with-iam-id-based-policies-examples.html (lines 190-208 of its Markdown twin https://docs.aws.amazon.com/servicecatalog/latest/adminguide/security_iam_service-with-iam-id-based-policies-examples.md, retrieved 2026-12-24, verbatim: a policy example from the service's own documentation):

```json
{
    "Version":"2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "servicecatalog:DescribeRecord",
                "servicecatalog:ListRecordHistory",
                "servicecatalog:ScanProvisionedProducts"
            ],
            "Resource": "*",
            "Condition": {
                "StringEquals": {
                    "servicecatalog:accountLevel": "self"
                }
            }
        }
    ]
 }
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `servicecatalog:AcceptPortfolioShare` | Grants permission to accept a portfolio that has been shared with you | Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:AssociateAttributeGroup` | Grants permission to associate an attribute group with an application | Write | Application\*, AttributeGroup\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:AssociateBudgetWithResource` | Grants permission to associate a budget with a resource | Write | not listed | not listed |
| `servicecatalog:AssociatePrincipalWithPortfolio` | Grants permission to associate an IAM principal with a portfolio, giving the specified principal access to any products associated with the specified portfolio | Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:AssociateProductWithPortfolio` | Grants permission to associate a product with a portfolio | Write | not listed | not listed |
| `servicecatalog:AssociateResource` | Grants permission to associate a resource with an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `servicecatalog:Resource`, `servicecatalog:ResourceType` |
| `servicecatalog:AssociateServiceActionWithProvisioningArtifact` | Grants permission to associate an action with a provisioning artifact | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:AssociateTagOptionWithResource` | Grants permission to associate the specified TagOption with the specified portfolio or product | Write | Portfolio, Product | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:BatchAssociateServiceActionWithProvisioningArtifact` | Grants permission to associate multiple self-service actions with provisioning artifacts | Write | not listed | not listed |
| `servicecatalog:BatchDisassociateServiceActionFromProvisioningArtifact` | Grants permission to disassociate a batch of self-service actions from the specified provisioning artifact | Write | not listed | not listed |
| `servicecatalog:CopyProduct` | Grants permission to copy the specified source product to the specified target product or a new product | Write | not listed | not listed |
| `servicecatalog:CreateApplication` | Grants permission to create an application | Write | Application\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:CreateAttributeGroup` | Grants permission to create an attribute group | Write | AttributeGroup\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:CreateConstraint` | Grants permission to create a constraint on an associated product and portfolio | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:CreatePortfolio` | Grants permission to create a portfolio | Write | Portfolio\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:CreatePortfolioShare` | Grants permission to share a portfolio you own with another AWS account | Permissions management, Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:CreateProduct` | Grants permission to create a product and that product's first provisioning artifact | Write | Product\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:CreateProvisionedProductPlan` | Grants permission to add a new provisioned product plan | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:CreateProvisioningArtifact` | Grants permission to add a new provisioning artifact to an existing product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:CreateServiceAction` | Grants permission to create a self-service action | Write | not listed | not listed |
| `servicecatalog:CreateTagOption` | Grants permission to create a TagOption | Write | not listed | not listed |
| `servicecatalog:DeleteApplication` | Grants permission to delete an application if all associations have been removed from the application | Write | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeleteAttributeGroup` | Grants permission to delete an attribute group if all associations have been removed from the attribute group | Write | AttributeGroup\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeleteConstraint` | Grants permission to remove and delete an existing constraint from an associated product and portfolio | Write | not listed | not listed |
| `servicecatalog:DeletePortfolio` | Grants permission to delete a portfolio if all associations and shares have been removed from the portfolio | Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeletePortfolioShare` | Grants permission to unshare a portfolio you own from an AWS account you previously shared the portfolio with | Permissions management, Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeleteProduct` | Grants permission to delete a product if all associations have been removed from the product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeleteProvisionedProductPlan` | Grants permission to delete a provisioned product plan | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:DeleteProvisioningArtifact` | Grants permission to delete a provisioning artifact from a product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DeleteServiceAction` | Grants permission to delete a self-service action | Write | not listed | not listed |
| `servicecatalog:DeleteTagOption` | Grants permission to delete the specified TagOption | Write | not listed | not listed |
| `servicecatalog:DescribeConstraint` | Grants permission to describe a constraint | Read | not listed | not listed |
| `servicecatalog:DescribeCopyProductStatus` | Grants permission to get the status of the specified copy product operation | Read | not listed | not listed |
| `servicecatalog:DescribePortfolio` | Grants permission to describe a portfolio | Read | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribePortfolioShareStatus` | Grants permission to get the status of the specified portfolio share operation | Read | not listed | not listed |
| `servicecatalog:DescribePortfolioShares` | Grants permission to view a summary of each of the portfolio shares that were created for the specified portfolio | List | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribeProduct` | Grants permission to describe a product as an end-user | Read | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribeProductAsAdmin` | Grants permission to describe a product as an admin | Read | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribeProductView` | Grants permission to describe a product as an end-user | Read | not listed | not listed |
| `servicecatalog:DescribeProvisionedProduct` | Grants permission to describe a provisioned product | Read | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:DescribeProvisionedProductPlan` | Grants permission to describe a provisioned product plan | Read | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:DescribeProvisioningArtifact` | Grants permission to describe a provisioning artifact | Read | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribeProvisioningParameters` | Grants permission to describe the parameters that you need to specify to successfully provision a specified provisioning artifact | Read | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DescribeRecord` | Grants permission to describe a record and lists any outputs | Read | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:DescribeServiceAction` | Grants permission to describe a self-service action | Read | not listed | not listed |
| `servicecatalog:DescribeServiceActionExecutionParameters` | Grants permission to get the default parameters if you executed the specified Service Action on the specified Provisioned Product | Read | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:DescribeTagOption` | Grants permission to get information about the specified TagOption | Read | not listed | not listed |
| `servicecatalog:DisableAWSOrganizationsAccess` | Grants permission to disable portfolio sharing through AWS Organizations feature | Write | not listed | not listed |
| `servicecatalog:DisassociateAttributeGroup` | Grants permission to disassociate an attribute group from an application | Write | Application\*, AttributeGroup\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DisassociateBudgetFromResource` | Grants permission to disassociate a budget from a resource | Write | not listed | not listed |
| `servicecatalog:DisassociatePrincipalFromPortfolio` | Grants permission to disassociate an IAM principal from a portfolio | Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DisassociateProductFromPortfolio` | Grants permission to disassociate a product from a portfolio | Write | not listed | not listed |
| `servicecatalog:DisassociateResource` | Grants permission to disassociate a resource from an application | Write | Application\* | `aws:ResourceTag/${TagKey}`, `servicecatalog:Resource`, `servicecatalog:ResourceType` |
| `servicecatalog:DisassociateServiceActionFromProvisioningArtifact` | Grants permission to disassociate the specified self-service action association from the specified provisioning artifact | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:DisassociateTagOptionFromResource` | Grants permission to disassociate the specified TagOption from the specified resource | Write | Portfolio, Product | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:EnableAWSOrganizationsAccess` | Grants permission to enable portfolio sharing feature through AWS Organizations | Write | not listed | not listed |
| `servicecatalog:ExecuteProvisionedProductPlan` | Grants permission to execute a provisioned product plan | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:ExecuteProvisionedProductServiceAction` | Grants permission to executes a provisioned product plan | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:GetAWSOrganizationsAccessStatus` | Grants permission to get the access status of AWS Organization portfolio share feature | Read | not listed | not listed |
| `servicecatalog:GetApplication` | Grants permission to get an application | Read | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:GetAssociatedResource` | Grants permission to get information about a resource associated to an application | Read | Application\* | `aws:ResourceTag/${TagKey}`, `servicecatalog:Resource`, `servicecatalog:ResourceType` |
| `servicecatalog:GetAttributeGroup` | Grants permission to get an attribute group | Read | AttributeGroup\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:GetConfiguration` | Grants permission to read AppRegistry configurations | Read | not listed | not listed |
| `servicecatalog:GetProvisionedProductOutputs` | Grants permission to get the provisioned product output with either provisioned product id or name | Read | not listed | not listed |
| `servicecatalog:ImportAsProvisionedProduct` | Grants permission to import a resource into a provisioned product | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListAcceptedPortfolioShares` | Grants permission to list the portfolios that have been shared with you and you have accepted | List | not listed | not listed |
| `servicecatalog:ListApplications` | Grants permission to list your applications | List | not listed | not listed |
| `servicecatalog:ListAssociatedAttributeGroups` | Grants permission to list the attribute groups associated with an application | List | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListAssociatedResources` | Grants permission to list the resources associated with an application | List | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListAttributeGroups` | Grants permission to list your attribute groups | List | not listed | not listed |
| `servicecatalog:ListAttributeGroupsForApplication` | Grants permission to list the associated attribute groups for a given application | List | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListBudgetsForResource` | Grants permission to list all the budgets associated to a resource | List | not listed | not listed |
| `servicecatalog:ListConstraintsForPortfolio` | Grants permission to list constraints associated with a given portfolio | List | not listed | not listed |
| `servicecatalog:ListLaunchPaths` | Grants permission to list the different ways to launch a given product as an end-user | List | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListOrganizationPortfolioAccess` | Grants permission to list the organization nodes that have access to the specified portfolio | List | not listed | not listed |
| `servicecatalog:ListPortfolioAccess` | Grants permission to list the AWS accounts you have shared a given portfolio with | List | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListPortfolios` | Grants permission to list the portfolios in your account | List | not listed | not listed |
| `servicecatalog:ListPortfoliosForProduct` | Grants permission to list the portfolios associated with a given product | List | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListPrincipalsForPortfolio` | Grants permission to list the IAM principals associated with a given portfolio | List | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListProvisionedProductPlans` | Grants permission to list the provisioned product plans | List | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:ListProvisioningArtifacts` | Grants permission to list the provisioning artifacts associated with a given product | List | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ListProvisioningArtifactsForServiceAction` | Grants permission to list all provisioning artifacts for the specified self-service action | List | not listed | not listed |
| `servicecatalog:ListRecordHistory` | Grants permission to list all the records in your account or all the records related to a given provisioned product | List | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:ListResourcesForTagOption` | Grants permission to list the resources associated with the specified TagOption | List | not listed | not listed |
| `servicecatalog:ListServiceActions` | Grants permission to list all self-service actions | List | not listed | not listed |
| `servicecatalog:ListServiceActionsForProvisioningArtifact` | Grants permission to list all the service actions associated with the specified provisioning artifact in your account | List | Product\* | `aws:ResourceTag/${TagKey}`, `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:ListStackInstancesForProvisionedProduct` | Grants permission to list account, region and status of each stack instances that are associated with a CFN\_STACKSET type provisioned product | List | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:ListTagOptions` | Grants permission to list the specified TagOptions or all TagOptions | List | not listed | not listed |
| `servicecatalog:ListTagsForResource` | Grants permission to list the tags for a service catalog appregistry resource | Read | Application, AttributeGroup | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:NotifyProvisionProductEngineWorkflowResult` | Grants permission to notify the result of the provisioning engine execution | Write | not listed | not listed |
| `servicecatalog:NotifyTerminateProvisionedProductEngineWorkflowResult` | Grants permission to notify the result of the terminate engine execution | Write | not listed | not listed |
| `servicecatalog:NotifyUpdateProvisionedProductEngineWorkflowResult` | Grants permission to notify the result of the update engine execution | Write | not listed | not listed |
| `servicecatalog:ProvisionProduct` | Grants permission to provision a product with a specified provisioning artifact and launch parameters | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:PutConfiguration` | Grants permission to assign AppRegistry configurations | Write | not listed | not listed |
| `servicecatalog:RejectPortfolioShare` | Grants permission to reject a portfolio that has been shared with you that you previously accepted | Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:ScanProvisionedProducts` | Grants permission to list all the provisioned products in your account | List | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:SearchProducts` | Grants permission to list the products available to you as an end-user | List | not listed | not listed |
| `servicecatalog:SearchProductsAsAdmin` | Grants permission to list all the products in your account or all the products associated with a given portfolio | List | not listed | not listed |
| `servicecatalog:SearchProvisionedProducts` | Grants permission to list all the provisioned products in your account | List | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:SyncResource` | Grants permission to sync a resource with its current state in AppRegistry | Write | not listed | not listed |
| `servicecatalog:TagResource` | Grants permission to tag a service catalog appregistry resource | Tagging, Write | Application, AttributeGroup | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:TerminateProvisionedProduct` | Grants permission to terminate an existing provisioned product | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:UntagResource` | Grants permission to remove a tag from a service catalog appregistry resource | Tagging, Write | Application, AttributeGroup | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:UpdateApplication` | Grants permission to update the attributes of an existing application | Write | Application\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:UpdateAttributeGroup` | Grants permission to update the attributes of an existing attribute group | Write | AttributeGroup\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:UpdateConstraint` | Grants permission to update the metadata fields of an existing constraint | Write | not listed | not listed |
| `servicecatalog:UpdatePortfolio` | Grants permission to update the metadata fields and/or tags of an existing portfolio | Write | Portfolio\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:UpdatePortfolioShare` | Grants permission to enable or disable resource sharing for an existing portfolio share | Permissions management, Write | Portfolio\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:UpdateProduct` | Grants permission to update the metadata fields and/or tags of an existing product | Write | Product\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `servicecatalog:UpdateProvisionedProduct` | Grants permission to update an existing provisioned product | Write | not listed | `servicecatalog:accountLevel`, `servicecatalog:roleLevel`, `servicecatalog:userLevel` |
| `servicecatalog:UpdateProvisionedProductProperties` | Grants permission to update the properties of an existing provisioned product | Write | not listed | not listed |
| `servicecatalog:UpdateProvisioningArtifact` | Grants permission to update the metadata fields of an existing provisioning artifact | Write | Product\* | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:UpdateServiceAction` | Grants permission to update a self-service action | Write | not listed | not listed |
| `servicecatalog:UpdateTagOption` | Grants permission to update the specified TagOption | Write | not listed | not listed |
| `servicecatalog:DeleteResourcePolicy` | Grants permission to delete a resource-based policy for the specified resource | Write | Application, AttributeGroup | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:GetResourcePolicy` | Grants permission to get a resource-based policy for the specified resource | Read | Application, AttributeGroup | `aws:ResourceTag/${TagKey}` |
| `servicecatalog:PutResourcePolicy` | Grants permission to add a resource-based policy for the specified resource | Write | Application, AttributeGroup | `aws:ResourceTag/${TagKey}` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `Application` | `arn:${Partition}:servicecatalog:${Region}:${Account}:/applications/${ApplicationId}` | `aws:ResourceTag/${TagKey}` |
| `AttributeGroup` | `arn:${Partition}:servicecatalog:${Region}:${Account}:/attribute-groups/${AttributeGroupId}` | `aws:ResourceTag/${TagKey}` |
| `Portfolio` | `arn:${Partition}:catalog:${Region}:${Account}:portfolio/${PortfolioId}` | `aws:ResourceTag/${TagKey}` |
| `Product` | `arn:${Partition}:catalog:${Region}:${Account}:product/${ProductId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by the presence of tag key-value pairs in the request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the presence of tag keys in the request | ArrayOfString |
| `servicecatalog:Resource` | Filters access by controlling what value can be specified as the Resource parameter in an AppRegistry associate resource API | String |
| `servicecatalog:ResourceType` | Filters access by controlling what value can be specified as the ResourceType parameter in an AppRegistry associate resource API | String |
| `servicecatalog:accountLevel` | Filters access by user to see and perform actions on resources created by anyone in the account | String |
| `servicecatalog:roleLevel` | Filters access by user to see and perform actions on resources created either by them or by anyone federating into the same role as them | String |
| `servicecatalog:userLevel` | Filters access by user to see and perform actions on only resources that they created | String |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `AcceptPortfolioShare` | `servicecatalog` | `servicecatalog:AcceptPortfolioShare` |
| `AssociateBudgetWithResource` | `servicecatalog` | `servicecatalog:AssociateBudgetWithResource` |
| `AssociatePrincipalWithPortfolio` | `servicecatalog` | `servicecatalog:AssociatePrincipalWithPortfolio` |
| `AssociateProductWithPortfolio` | `servicecatalog` | `servicecatalog:AssociateProductWithPortfolio` |
| `AssociateServiceActionWithProvisioningArtifact` | `servicecatalog` | `servicecatalog:AssociateServiceActionWithProvisioningArtifact` |
| `AssociateTagOptionWithResource` | `servicecatalog` | `servicecatalog:AssociateTagOptionWithResource` |
| `BatchAssociateServiceActionWithProvisioningArtifact` | `servicecatalog` | `servicecatalog:BatchAssociateServiceActionWithProvisioningArtifact` |
| `BatchDisassociateServiceActionFromProvisioningArtifact` | `servicecatalog` | `servicecatalog:BatchDisassociateServiceActionFromProvisioningArtifact` |
| `CopyProduct` | `servicecatalog` | `servicecatalog:CopyProduct` |
| `CreateConstraint` | `servicecatalog` | `servicecatalog:CreateConstraint`, `iam:PassRole` |
| `CreatePortfolio` | `servicecatalog` | `servicecatalog:CreatePortfolio` |
| `CreatePortfolioShare` | `servicecatalog` | `servicecatalog:CreatePortfolioShare` |
| `CreateProduct` | `servicecatalog` | `servicecatalog:CreateProduct`, `codestar-connections:PassConnection` |
| `CreateProvisionedProductPlan` | `servicecatalog` | `servicecatalog:CreateProvisionedProductPlan` |
| `CreateProvisioningArtifact` | `servicecatalog` | `servicecatalog:CreateProvisioningArtifact` |
| `CreateServiceAction` | `servicecatalog` | `servicecatalog:CreateServiceAction`, `iam:PassRole` |
| `CreateTagOption` | `servicecatalog` | `servicecatalog:CreateTagOption` |
| `DeleteConstraint` | `servicecatalog` | `servicecatalog:DeleteConstraint` |
| `DeletePortfolio` | `servicecatalog` | `servicecatalog:DeletePortfolio` |
| `DeletePortfolioShare` | `servicecatalog` | `servicecatalog:DeletePortfolioShare` |
| `DeleteProduct` | `servicecatalog` | `servicecatalog:DeleteProduct` |
| `DeleteProvisionedProductPlan` | `servicecatalog` | `servicecatalog:DeleteProvisionedProductPlan` |
| `DeleteProvisioningArtifact` | `servicecatalog` | `servicecatalog:DeleteProvisioningArtifact` |
| `DeleteServiceAction` | `servicecatalog` | `servicecatalog:DeleteServiceAction` |
| `DeleteTagOption` | `servicecatalog` | `servicecatalog:DeleteTagOption` |
| `DescribeConstraint` | `servicecatalog` | `servicecatalog:DescribeConstraint` |
| `DescribeCopyProductStatus` | `servicecatalog` | `servicecatalog:DescribeCopyProductStatus` |
| `DescribePortfolio` | `servicecatalog` | `servicecatalog:DescribePortfolio` |
| `DescribePortfolioShareStatus` | `servicecatalog` | `servicecatalog:DescribePortfolioShareStatus` |
| `DescribePortfolioShares` | `servicecatalog` | `servicecatalog:DescribePortfolioShares` |
| `DescribeProduct` | `servicecatalog` | `servicecatalog:DescribeProduct` |
| `DescribeProductAsAdmin` | `servicecatalog` | `servicecatalog:DescribeProductAsAdmin` |
| `DescribeProductView` | `servicecatalog` | `servicecatalog:DescribeProductView` |
| `DescribeProvisionedProduct` | `servicecatalog` | `servicecatalog:DescribeProvisionedProduct` |
| `DescribeProvisionedProductPlan` | `servicecatalog` | `servicecatalog:DescribeProvisionedProductPlan` |
| `DescribeProvisioningArtifact` | `servicecatalog` | `servicecatalog:DescribeProvisioningArtifact` |
| `DescribeProvisioningParameters` | `servicecatalog` | `servicecatalog:DescribeProvisioningParameters` |
| `DescribeRecord` | `servicecatalog` | `servicecatalog:DescribeRecord` |
| `DescribeServiceAction` | `servicecatalog` | `servicecatalog:DescribeServiceAction` |
| `DescribeServiceActionExecutionParameters` | `servicecatalog` | `servicecatalog:DescribeServiceActionExecutionParameters` |
| `DescribeTagOption` | `servicecatalog` | `servicecatalog:DescribeTagOption` |
| `DisableAWSOrganizationsAccess` | `servicecatalog` | `servicecatalog:DisableAWSOrganizationsAccess` |
| `DisassociateBudgetFromResource` | `servicecatalog` | `servicecatalog:DisassociateBudgetFromResource` |
| `DisassociatePrincipalFromPortfolio` | `servicecatalog` | `servicecatalog:DisassociatePrincipalFromPortfolio` |
| `DisassociateProductFromPortfolio` | `servicecatalog` | `servicecatalog:DisassociateProductFromPortfolio` |
| `DisassociateServiceActionFromProvisioningArtifact` | `servicecatalog` | `servicecatalog:DisassociateServiceActionFromProvisioningArtifact` |
| `DisassociateTagOptionFromResource` | `servicecatalog` | `servicecatalog:DisassociateTagOptionFromResource` |
| `EnableAWSOrganizationsAccess` | `servicecatalog` | `servicecatalog:EnableAWSOrganizationsAccess` |
| `ExecuteProvisionedProductPlan` | `servicecatalog` | `servicecatalog:ExecuteProvisionedProductPlan` |
| `ExecuteProvisionedProductServiceAction` | `servicecatalog` | `servicecatalog:ExecuteProvisionedProductServiceAction` |
| `GetAWSOrganizationsAccessStatus` | `servicecatalog` | `servicecatalog:GetAWSOrganizationsAccessStatus` |
| `GetProvisionedProductOutputs` | `servicecatalog` | `servicecatalog:GetProvisionedProductOutputs` |
| `ImportAsProvisionedProduct` | `servicecatalog` | `servicecatalog:ImportAsProvisionedProduct` |
| `ListAcceptedPortfolioShares` | `servicecatalog` | `servicecatalog:ListAcceptedPortfolioShares` |
| `ListBudgetsForResource` | `servicecatalog` | `servicecatalog:ListBudgetsForResource` |
| `ListConstraintsForPortfolio` | `servicecatalog` | `servicecatalog:ListConstraintsForPortfolio` |
| `ListLaunchPaths` | `servicecatalog` | `servicecatalog:ListLaunchPaths` |
| `ListOrganizationPortfolioAccess` | `servicecatalog` | `servicecatalog:ListOrganizationPortfolioAccess` |
| `ListPortfolioAccess` | `servicecatalog` | `servicecatalog:ListPortfolioAccess` |
| `ListPortfolios` | `servicecatalog` | `servicecatalog:ListPortfolios` |
| `ListPortfoliosForProduct` | `servicecatalog` | `servicecatalog:ListPortfoliosForProduct` |
| `ListPrincipalsForPortfolio` | `servicecatalog` | `servicecatalog:ListPrincipalsForPortfolio` |
| `ListProvisionedProductPlans` | `servicecatalog` | `servicecatalog:ListProvisionedProductPlans` |
| `ListProvisioningArtifacts` | `servicecatalog` | `servicecatalog:ListProvisioningArtifacts` |
| `ListProvisioningArtifactsForServiceAction` | `servicecatalog` | `servicecatalog:ListProvisioningArtifactsForServiceAction` |
| `ListRecordHistory` | `servicecatalog` | `servicecatalog:ListRecordHistory` |
| `ListResourcesForTagOption` | `servicecatalog` | `servicecatalog:ListResourcesForTagOption` |
| `ListServiceActions` | `servicecatalog` | `servicecatalog:ListServiceActions` |
| `ListServiceActionsForProvisioningArtifact` | `servicecatalog` | `servicecatalog:ListServiceActionsForProvisioningArtifact` |
| `ListStackInstancesForProvisionedProduct` | `servicecatalog` | `servicecatalog:ListStackInstancesForProvisionedProduct` |
| `ListTagOptions` | `servicecatalog` | `servicecatalog:ListTagOptions` |
| `NotifyProvisionProductEngineWorkflowResult` | `servicecatalog` | `servicecatalog:NotifyProvisionProductEngineWorkflowResult` |
| `NotifyTerminateProvisionedProductEngineWorkflowResult` | `servicecatalog` | `servicecatalog:NotifyTerminateProvisionedProductEngineWorkflowResult` |
| `NotifyUpdateProvisionedProductEngineWorkflowResult` | `servicecatalog` | `servicecatalog:NotifyUpdateProvisionedProductEngineWorkflowResult` |
| `ProvisionProduct` | `servicecatalog` | `servicecatalog:ProvisionProduct` |
| `RejectPortfolioShare` | `servicecatalog` | `servicecatalog:RejectPortfolioShare` |
| `ScanProvisionedProducts` | `servicecatalog` | `servicecatalog:ScanProvisionedProducts` |
| `SearchProducts` | `servicecatalog` | `servicecatalog:SearchProducts` |
| `SearchProductsAsAdmin` | `servicecatalog` | `servicecatalog:SearchProductsAsAdmin` |
| `SearchProvisionedProducts` | `servicecatalog` | `servicecatalog:SearchProvisionedProducts` |
| `TerminateProvisionedProduct` | `servicecatalog` | `servicecatalog:TerminateProvisionedProduct` |
| `UpdateConstraint` | `servicecatalog` | `servicecatalog:UpdateConstraint`, `iam:PassRole` |
| `UpdatePortfolio` | `servicecatalog` | `servicecatalog:UpdatePortfolio` |
| `UpdatePortfolioShare` | `servicecatalog` | `servicecatalog:UpdatePortfolioShare` |
| `UpdateProduct` | `servicecatalog` | `servicecatalog:UpdateProduct`, `codestar-connections:PassConnection` |
| `UpdateProvisionedProduct` | `servicecatalog` | `servicecatalog:UpdateProvisionedProduct` |
| `UpdateProvisionedProductProperties` | `servicecatalog` | `servicecatalog:UpdateProvisionedProductProperties`, `iam:PassRole` |
| `UpdateProvisioningArtifact` | `servicecatalog` | `servicecatalog:UpdateProvisioningArtifact` |
| `UpdateServiceAction` | `servicecatalog` | `servicecatalog:UpdateServiceAction`, `iam:PassRole` |
| `UpdateTagOption` | `servicecatalog` | `servicecatalog:UpdateTagOption` |
| `AssociateAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:AssociateAttributeGroup` |
| `AssociateResource` | `servicecatalog-appregistry` | `servicecatalog:AssociateResource` |
| `CreateApplication` | `servicecatalog-appregistry` | `servicecatalog:CreateApplication`, `servicecatalog:TagResource` |
| `CreateAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:CreateAttributeGroup`, `servicecatalog:TagResource` |
| `DeleteApplication` | `servicecatalog-appregistry` | `servicecatalog:DeleteApplication` |
| `DeleteAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:DeleteAttributeGroup` |
| `DisassociateAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:DisassociateAttributeGroup` |
| `DisassociateResource` | `servicecatalog-appregistry` | `servicecatalog:DisassociateResource` |
| `GetApplication` | `servicecatalog-appregistry` | `servicecatalog:GetApplication` |
| `GetAssociatedResource` | `servicecatalog-appregistry` | `servicecatalog:GetAssociatedResource` |
| `GetAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:GetAttributeGroup` |
| `GetConfiguration` | `servicecatalog-appregistry` | `servicecatalog:GetConfiguration` |
| `ListApplications` | `servicecatalog-appregistry` | `servicecatalog:ListApplications` |
| `ListAssociatedAttributeGroups` | `servicecatalog-appregistry` | `servicecatalog:ListAssociatedAttributeGroups` |
| `ListAssociatedResources` | `servicecatalog-appregistry` | `servicecatalog:ListAssociatedResources` |
| `ListAttributeGroups` | `servicecatalog-appregistry` | `servicecatalog:ListAttributeGroups` |
| `ListAttributeGroupsForApplication` | `servicecatalog-appregistry` | `servicecatalog:ListAttributeGroupsForApplication` |
| `ListTagsForResource` | `servicecatalog-appregistry` | `servicecatalog:ListTagsForResource` |
| `PutConfiguration` | `servicecatalog-appregistry` | `servicecatalog:PutConfiguration` |
| `SyncResource` | `servicecatalog-appregistry` | `servicecatalog:SyncResource` |
| `TagResource` | `servicecatalog-appregistry` | `servicecatalog:TagResource` |
| `UntagResource` | `servicecatalog-appregistry` | `servicecatalog:UntagResource` |
| `UpdateApplication` | `servicecatalog-appregistry` | `servicecatalog:UpdateApplication` |
| `UpdateAttributeGroup` | `servicecatalog-appregistry` | `servicecatalog:UpdateAttributeGroup` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_service-catalog.html (Service Authorization Reference, retrieved 2026-12-23 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/servicecatalog/latest/adminguide/security_iam_service-with-iam-id-based-policies-examples.html (retrieved 2026-12-24 as the Markdown twin https://docs.aws.amazon.com/servicecatalog/latest/adminguide/security_iam_service-with-iam-id-based-policies-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
