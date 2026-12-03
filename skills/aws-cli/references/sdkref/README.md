# sdkref

| Name | Description | Path |
| --- | --- | --- |
| What is covered in the AWS SDKs and Tools Reference Guide | Many SDKs and tools share some common functionality, either through shared design specifications or through a shared library. | [overview.md](./overview.md) |
| AWS Common Runtime (CRT) libraries | The AWS Common Runtime (CRT) libraries are a base library of the SDKs. | [common-runtime.md](./common-runtime.md) |
| Protocol support changes for AWS service clients (part 1 of 2) | AWS SDKs handle the wire protocols used to serialize requests and deserialize responses when communicating with AWS services. | [service-protocol-updates-part-1.md](./service-protocol-updates-part-1.md) |
| Protocol support changes for AWS service clients (part 2 of 2) | AWS SDKs handle the wire protocols used to serialize requests and deserialize responses when communicating with AWS services. | [service-protocol-updates-part-2.md](./service-protocol-updates-part-2.md) |
| AWS SDKs and Tools maintenance policy | This document outlines the maintenance policy for AWS Software Development Kits (SDKs) and Tools, including Mobile and IoT SDKs, and their underlying dependencies. | [maint-policy.md](./maint-policy.md) |
| AWS SDKs and Tools version lifecycle | The table below shows the list of available AWS Software Development Kit (SDK) major versions and where they are in the maintenance lifecycle with associated timelines. | [version-support-matrix.md](./version-support-matrix.md) |
| Using shared `config` and `credentials` files to globally configure AWS SDKs and tools | Format and syntax specifications for the ~\.aws\config and ~\.aws\credentials file for the AWS Command Line Interface (AWS CLI), the AWS SDKs, and other tools. | [file-format.md](./file-format.md) |
| Finding and changing the location of the shared `config` and `credentials` files of AWS SDKs and tools | Location of the shared config and credentials files on different operating systems. | [file-location.md](./file-location.md) |
| Using environment variables to globally configure AWS SDKs and tools | Environment variables provide another way to specify configuration options and credentials, and can be useful for scripting or temporarily setting a named profile as the default. | [environment-variables.md](./environment-variables.md) |
| Authentication and access using AWS SDKs and tools | When you develop an AWS SDK application or use AWS tools to use AWS services, you must establish how your code or tool authenticates with AWS. | [access.md](./access.md) |
| Using IAM Identity Center to authenticate AWS SDK and tools | AWS IAM Identity Center can be used to provide AWS credentials when developing an AWS application on a non-AWS compute service environments. | [access-sso.md](./access-sso.md) |
| How IAM Identity Center authentication is resolved for AWS SDKs and tools | Deep dive explanation of the authentication process for SDKs and tools using AWS IAM Identity Center. | [understanding-sso.md](./understanding-sso.md) |
| Using IAM Roles Anywhere to authenticate AWS SDKs and tools | Learn how to authenticate calls for AWS SDKs and tools by using IAM Roles Anywhere. | [access-rolesanywhere.md](./access-rolesanywhere.md) |
| Assuming a role with AWS credentials to authenticate AWS SDKs and tools | Learn how to configure and assume a role. | [access-assume-role.md](./access-assume-role.md) |
| Assuming a role with web identity or OpenID Connect to authenticate AWS SDKs and tools | Learn how to configure and assume a role. | [access-assume-role-web.md](./access-assume-role-web.md) |
| Using AWS access keys to authenticate AWS SDKs and tools | Using AWS access keys is an option for authentication when using AWS SDKs and tools. | [access-users.md](./access-users.md) |
| Using short-term credentials to authenticate AWS SDKs and tools | Learn how to get temporary credentials from the AWS IAM Identity Center for your SDK or tool. | [access-temp-idc.md](./access-temp-idc.md) |
| Using long-term credentials to authenticate AWS SDKs and tools | Learn how to use long-term credentials from an IAM user to quickly get started using AWS SDKs and tools. | [access-iam-users.md](./access-iam-users.md) |
| Using IAM roles to authenticate applications deployed to Amazon EC2 | Sets up an IAM role to provide permissions for applications to use on Amazon EC2 instances | [access-iam-roles-for-ec2.md](./access-iam-roles-for-ec2.md) |
| Using the TIP plugin to access AWS services | Learn how to use the trusted identity propagation (TIP) SDK plugin that streamlines the token exchange process for applications that authenticate outside of AWS via an external identity provider (IdP) such as Microsoft EntraID, Okta, and others. | [access-tip.md](./access-tip.md) |
