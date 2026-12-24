# resources-other

| Name | Description | Path |
| --- | --- | --- |
| AWS::Serverless::Application | Embeds a serverless application from the AWS Serverless Application Repository or an Amazon S3 bucket as a nested application. | [sam-resource-application.md](./sam-resource-application.md) |
| AWS::Serverless::CapacityProvider | Creates a capacity provider for Lambda Managed Instances. | [sam-resource-capacityprovider.md](./sam-resource-capacityprovider.md) |
| AWS::Serverless::Connector | Configures permissions between two resources. | [sam-resource-connector.md](./sam-resource-connector.md) |
| AWS::Serverless::LayerVersion | Creates a Lambda layer version that contains library or runtime code needed by a Lambda Event Function. | [sam-resource-layerversion.md](./sam-resource-layerversion.md) |
| AWS::Serverless::MicrovmImage | Creates a Lambda MicroVM image from a code artifact in Amazon S3 or local source code. | [sam-resource-microvmimage.md](./sam-resource-microvmimage.md) |
| AWS::Serverless::NetworkConnector | Creates a Lambda network connector that defines network connectivity for MicroVMs or Web Functions. | [sam-resource-networkconnector.md](./sam-resource-networkconnector.md) |
| AWS::Serverless::SimpleTable | Creates a DynamoDB table with a single attribute primary key. | [sam-resource-simpletable.md](./sam-resource-simpletable.md) |
| AWS::Serverless::WebFunction | Creates a Lambda Web Function, which serves HTTP requests through a managed endpoint. | [sam-resource-webfunction.md](./sam-resource-webfunction.md) |
| ApplicationLocationObject | The `Location` of an AWS::Serverless::Application published to the AWS Serverless Application Repository. | [sam-property-application-applicationlocationobject.md](./sam-property-application-applicationlocationobject.md) |
| InstanceRequirements | Instance requirements of an AWS::Serverless::CapacityProvider. | [sam-property-capacityprovider-instancerequirements.md](./sam-property-capacityprovider-instancerequirements.md) |
| ManagedResourceTags | Tags for the resources that an AWS::Serverless::CapacityProvider manages. | [sam-property-capacityprovider-managedresourcetags.md](./sam-property-capacityprovider-managedresourcetags.md) |
| ScalingConfig | Scaling configuration of an AWS::Serverless::CapacityProvider. | [sam-property-capacityprovider-scalingconfig.md](./sam-property-capacityprovider-scalingconfig.md) |
| VpcConfig (CapacityProvider) | VPC settings of an AWS::Serverless::CapacityProvider. | [sam-property-capacityprovider-vpcconfig.md](./sam-property-capacityprovider-vpcconfig.md) |
| ResourceReference | A reference to a resource that AWS::Serverless::Connector uses. | [sam-property-connector-resourcereference.md](./sam-property-connector-resourcereference.md) |
| SourceReference | A reference to a source resource that AWS::Serverless::Connector uses. | [sam-property-connector-sourcereference.md](./sam-property-connector-sourcereference.md) |
| LayerContent | A ZIP archive with the contents of a Lambda layer, for AWS::Serverless::LayerVersion. | [sam-property-layerversion-layercontent.md](./sam-property-layerversion-layercontent.md) |
| ElasticIpConfiguration | Elastic IP address assignment in the `VpcConfig` of AWS::Serverless::NetworkConnector. | [sam-property-networkconnector-elasticipconfiguration.md](./sam-property-networkconnector-elasticipconfiguration.md) |
| VpcConfig (NetworkConnector) | VPC egress settings of an AWS::Serverless::NetworkConnector. | [sam-property-networkconnector-vpcconfig.md](./sam-property-networkconnector-vpcconfig.md) |
| PrimaryKeyObject | Primary key of an AWS::Serverless::SimpleTable. | [sam-property-simpletable-primarykeyobject.md](./sam-property-simpletable-primarykeyobject.md) |
| ProvisionedThroughputObject | Provisioned throughput of an AWS::Serverless::SimpleTable. | [sam-property-simpletable-provisionedthroughputobject.md](./sam-property-simpletable-provisionedthroughputobject.md) |
| CodeUri | Amazon S3 location of an AWS::Serverless::WebFunction deployment package. | [sam-property-webfunction-codeuri.md](./sam-property-webfunction-codeuri.md) |
| ReplicaRegions | Replica Regions of an AWS::Serverless::WebFunction. | [sam-property-webfunction-replicaregions.md](./sam-property-webfunction-replicaregions.md) |
| RevisionWeights | Traffic split across revisions of an AWS::Serverless::WebFunction endpoint. | [sam-property-webfunction-revisionweights.md](./sam-property-webfunction-revisionweights.md) |
