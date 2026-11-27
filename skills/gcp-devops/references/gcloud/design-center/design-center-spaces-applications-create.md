---
source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/create
---

# gcloud design-center spaces applications create

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS (use `gcloud alpha|beta <command> --help` for the rest).

### gcloud design-center spaces applications create

Adapted (not in the official docs): in this help text, the `create` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`), also in its description; example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud design-center spaces applications create - create an application

SYNOPSIS
    gcloud design-center spaces applications create
        (APPLICATION : --location=LOCATION --space=SPACE)
        --scope-type=SCOPE_TYPE
        (--source-application-template-revision=SOURCE_APPLICATION_TEMPLATE_REVISION | --source-shared-template-revision-uri=SOURCE_SHARED_TEMPLATE_REVISION_URI)
        [--app-parameters=[key=KEY],[value=VALUE]]
        [--component-parameters=[applicationInfo=APPLICATIONINFO],
          [component=COMPONENT],[parameters=PARAMETERS]]
        [--composite-application-parameters-service-account-map=[COMPOSITE_APPLICATION_PARAMETERS_SERVICE_ACCOUNT_MAP,
          ...]]
        [--connection-configs=[connectionUri=CONNECTIONURI],
          [destinationComponentParameters=DESTINATIONCOMPONENTPARAMETERS],
          [sourceComponentParameters=SOURCECOMPONENTPARAMETERS]]
        [--deployment-project=DEPLOYMENT_PROJECT]
        [--deployment-region=DEPLOYMENT_REGION] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--import-existing-resources]
        [--params-update-strategy=PARAMS_UPDATE_STRATEGY]
        [--service-account=SERVICE_ACCOUNT] [--type=TYPE]
        [--attributes-business-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          --attributes-developer-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          --attributes-operator-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          [--criticality-type=CRITICALITY_TYPE
          : --criticality-level=CRITICALITY_LEVEL
          --criticality-mission-critical] [--environment-type=ENVIRONMENT_TYPE
          : --environment=ENVIRONMENT]]
        [--gke-deployment-target-cluster-self-link=GKE_DEPLOYMENT_TARGET_CLUSTER_SELF_LINK --gke-deployment-target-kubernetes-service-account=GKE_DEPLOYMENT_TARGET_KUBERNETES_SERVICE_ACCOUNT --gke-deployment-target-namespace=GKE_DEPLOYMENT_TARGET_NAMESPACE : --gke-deployment-target-kubernetes-service-account-creation]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    Create an application in a space.

EXAMPLES
    To create the application my-application with a display name My
    Application, description My application description, scope type global and
    source application template revision
    projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/rev1
    in space SPACE_ID, project PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces applications create my-application \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --display-name="My Application" \
            --description="My application description" --scope-type=global \
            --source-application-template-revision=projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/rev1

    To create the application my-application with a deployment project
    my-deployment-project, deployment region us-east1, scope type regional and
    source application template revision
    projects/my-project/locations/us-central1/spaces/my-space/applicationTemplates/my-app-template/revisions/rev1
    in space SPACE_ID, project PROJECT_ID and location us-central1, run:

        $ gcloud design-center spaces applications create my-application \
            --space=SPACE_ID --project=PROJECT_ID --location=us-central1 \
            --deployment-project=my-deployment-project \
            --deployment-region=us-east1 --scope-type=regional \
            --source-application-template-revision=projects/PROJECT_ID/locations/us-central1/spaces/SPACE_ID/applicationTemplates/APPLICATION_TEMPLATE_ID/revisions/rev1

POSITIONAL ARGUMENTS
     Application resource - Identifier. The name of the application. Format:
     projects/{project}/locations/{location}/spaces/{space}/applications/{application}
     The arguments in this group can be used to specify the attributes of this
     resource. (NOTE) Some attributes are not given arguments in this group but
     can be set in other ways.

     To set the project attribute:
      * provide the argument application on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       APPLICATION
          ID of the application or fully qualified identifier for the
          application.

          To set the application attribute:
          + provide the argument application on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          The location id of the application resource.

          To set the location attribute:
          + provide the argument application on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

       --space=SPACE
          The space id of the application resource.

          To set the space attribute:
          + provide the argument application on the command line with a fully
            specified name;
          + provide the argument --space on the command line.

REQUIRED FLAGS
     Scope of an application.

     This must be specified.

       --scope-type=SCOPE_TYPE
          Scope Type. SCOPE_TYPE must be one of:

           global
              Global type.
           regional
              Regional type.

     Source template information for the deployment.

     This must be specified.

       Arguments for the source.

       At most one of these can be specified:

         --source-application-template-revision=SOURCE_APPLICATION_TEMPLATE_REVISION
            Application template revision URI.

         --source-shared-template-revision-uri=SOURCE_SHARED_TEMPLATE_REVISION_URI
            Shared template revision URI.

OPTIONAL FLAGS
     --app-parameters=[key=KEY],[value=VALUE]
        A list of parameters to attach to the deployment source object, which
        is a catalog entry or application template snapshot.

         key
            The key of the parameter.

         value
            The value of the parameter.

        Shorthand Example:

            --app-parameters=key=string,value={...} --app-parameters=key=string,value={...}

        JSON Example:

            --app-parameters='[{"key": "string", "value": {...}}]'

        File Example:

            --app-parameters=path_to_file.(yaml|json)

     --component-parameters=[applicationInfo=APPLICATIONINFO],[component=COMPONENT],[parameters=PARAMETERS]
        A list of component parameters to associate with the application.

         applicationInfo
            The application associated with the component.

             apphubApplicationId
                The application ID of the apphub application. The ID must be
                1-63 characters long and should match the regular expression
                ^[a-z]([a-z0-9-]{0,61}[a-z0-9])?$.

             attributes
                Attributes of apphub application.

                 businessOwners
                    Business team that ensures user needs are met and value is
                    delivered.

                     channel
                        Communication channel of the contacts.

                         uri
                            URI of the channel.

                     displayName
                        Contact's name. Can have a maximum length of 63
                        characters.

                     email
                        Email address of the contacts.

                 criticality
                    User-defined criticality information.

                     level
                        Criticality level. Can contain only lowercase letters,
                        numeric characters, underscores, and dashes. Can have a
                        maximum length of 63 characters. Deprecated: Please
                        refer to type instead.

                     missionCritical
                        Indicates mission-critical Application, Service, or
                        Workload. Deprecated: Please refer to type instead.

                     type
                        Criticality Type.

                 developerOwners
                    Developer team that owns development and coding.

                     channel
                        Communication channel of the contacts.

                         uri
                            URI of the channel.

                     displayName
                        Contact's name. Can have a maximum length of 63
                        characters.

                     email
                        Email address of the contacts.

                 environment
                    User-defined environment information.

                     environment
                        Environment name. Can contain only lowercase letters,
                        numeric characters, underscores, and dashes. Can have a
                        maximum length of 63 characters. Deprecated: Please
                        refer to type instead.

                     type
                        Environment Type.

                 operatorOwners
                    Operator team that ensures runtime and operations.

                     channel
                        Communication channel of the contacts.

                         uri
                            URI of the channel.

                     displayName
                        Contact's name. Can have a maximum length of 63
                        characters.

                     email
                        Email address of the contacts.

             deploymentRegion
                Deployment region for the component. If the scope is set to
                REGIONAL, then the apphub application is created in this
                region, e.g. us-central1.

             displayName
                Display name for the application. The number of characters
                should be less than 64 characters.

             scope
                Scope of apphub application.

                 type
                    Scope Type.

         component
            The name of the component parameter.

         parameters
            A list of parameters associated with the component.

             key
                The key of the parameter.

             value
                The value of the parameter.

        Shorthand Example:

            --component-parameters=applicationInfo={apphubApplicationId=string,attributes={businessOwners=[{channel={uri=string},displayName=string,email=string}],criticality={level=string,missionCritical=boolean,type=string},developerOwners=[{channel={uri=string},displayName=string,email=string}],environment={environment=string,type=string},operatorOwners=[{channel={uri=string},displayName=string,email=string}]},deploymentRegion=string,displayName=string,scope={type=string}},component=string,parameters=[{key=string,value={...}}] --component-parameters=applicationInfo={apphubApplicationId=string,attributes={businessOwners=[{channel={uri=string},displayName=string,email=string}],criticality={level=string,missionCritical=boolean,type=string},developerOwners=[{channel={uri=string},displayName=string,email=string}],environment={environment=string,type=string},operatorOwners=[{channel={uri=string},displayName=string,email=string}]},deploymentRegion=string,displayName=string,scope={type=string}},component=string,parameters=[{key=string,value={...}}]

        JSON Example:

            --component-parameters='[{"applicationInfo": {"apphubApplicationId": "string", "attributes": {"businessOwners": [{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}], "criticality": {"level": "string", "missionCritical": boolean, "type": "string"}, "developerOwners": [{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}], "environment": {"environment": "string", "type": "string"}, "operatorOwners": [{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}]}, "deploymentRegion": "string", "displayName": "string", "scope": {"type": "string"}}, "component": "string", "parameters": [{"key": "string", "value": {...}}]}]'

        File Example:

            --component-parameters=path_to_file.(yaml|json)

     Holds parameters that are specific to composite applications.

     --composite-application-parameters-service-account-map=[COMPOSITE_APPLICATION_PARAMETERS_SERVICE_ACCOUNT_MAP,...]
        A map from a component's URI to the deployment service account for
        composite application. key format:
        projects/{project}/locations/{location}/spaces/{space}/applicationTemplates/{application_template}/components/{component}
        value format: projects/{project}/serviceAccounts/{email_address}.

         KEY
            Sets KEY value.

         VALUE
            Sets VALUE value.

        Shorthand Example:

            --composite-application-parameters-service-account-map=string=string

        JSON Example:

            --composite-application-parameters-service-account-map='{"string": "string"}'

        File Example:

            --composite-application-parameters-service-account-map=path_to_file.(yaml|json)

     --connection-configs=[connectionUri=CONNECTIONURI],[destinationComponentParameters=DESTINATIONCOMPONENTPARAMETERS],[sourceComponentParameters=SOURCECOMPONENTPARAMETERS]
        Connection configuration for the application.

         connectionUri
            The connection URI.

         destinationComponentParameters
            The parameters of the connection associated with the destination
            component.

             key
                The key of the parameter.

             value
                The value of the parameter.

         sourceComponentParameters
            The parameters of the connection associated with the source
            component.

             key
                The key of the parameter.

             value
                The value of the parameter.

        Shorthand Example:

            --connection-configs=connectionUri=string,destinationComponentParameters=[{key=string,value={...}}],sourceComponentParameters=[{key=string,value={...}}] --connection-configs=connectionUri=string,destinationComponentParameters=[{key=string,value={...}}],sourceComponentParameters=[{key=string,value={...}}]

        JSON Example:

            --connection-configs='[{"connectionUri": "string", "destinationComponentParameters": [{"key": "string", "value": {...}}], "sourceComponentParameters": [{"key": "string", "value": {...}}]}]'

        File Example:

            --connection-configs=path_to_file.(yaml|json)

     --deployment-project=DEPLOYMENT_PROJECT
        Deployment project of the application.

     --deployment-region=DEPLOYMENT_REGION
        The region where the application is deployed.

     --description=DESCRIPTION
        Description of the application.

     --display-name=DISPLAY_NAME
        Display name of the application.

     --import-existing-resources
        Import existing resources into the application.

     --params-update-strategy=PARAMS_UPDATE_STRATEGY
        Specifies the strategy to use when updating the application parameters
        while updating the application template revision.
        PARAMS_UPDATE_STRATEGY must be (only one value is supported):

         replace
            Replaces the existing field values with the provided ones.

     --service-account=SERVICE_ACCOUNT
        Your own service account that you use to deploy an application.

     --type=TYPE
        The type of the application. TYPE must be one of:

         helm-app
            Application type is helm application.
         terraform-app
            Application type is terraform application.

     Consumer provided attributes.

     --attributes-business-owners=[channel=CHANNEL],[displayName=DISPLAYNAME],[email=EMAIL]
        Business team that ensures user needs are met and value is delivered.

         channel
            Communication channel of the contacts.

             uri
                URI of the channel.

         displayName
            Contact's name. Can have a maximum length of 63 characters.

         email
            Email address of the contacts.

        Shorthand Example:

            --attributes-business-owners=channel={uri=string},displayName=string,email=string --attributes-business-owners=channel={uri=string},displayName=string,email=string

        JSON Example:

            --attributes-business-owners='[{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}]'

        File Example:

            --attributes-business-owners=path_to_file.(yaml|json)

     --attributes-developer-owners=[channel=CHANNEL],[displayName=DISPLAYNAME],[email=EMAIL]
        Developer team that owns development and coding.

         channel
            Communication channel of the contacts.

             uri
                URI of the channel.

         displayName
            Contact's name. Can have a maximum length of 63 characters.

         email
            Email address of the contacts.

        Shorthand Example:

            --attributes-developer-owners=channel={uri=string},displayName=string,email=string --attributes-developer-owners=channel={uri=string},displayName=string,email=string

        JSON Example:

            --attributes-developer-owners='[{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}]'

        File Example:

            --attributes-developer-owners=path_to_file.(yaml|json)

     --attributes-operator-owners=[channel=CHANNEL],[displayName=DISPLAYNAME],[email=EMAIL]
        Operator team that ensures runtime and operations.

         channel
            Communication channel of the contacts.

             uri
                URI of the channel.

         displayName
            Contact's name. Can have a maximum length of 63 characters.

         email
            Email address of the contacts.

        Shorthand Example:

            --attributes-operator-owners=channel={uri=string},displayName=string,email=string --attributes-operator-owners=channel={uri=string},displayName=string,email=string

        JSON Example:

            --attributes-operator-owners='[{"channel": {"uri": "string"}, "displayName": "string", "email": "string"}]'

        File Example:

            --attributes-operator-owners=path_to_file.(yaml|json)

     Criticality of the Application, Service, or Workload

     --criticality-type=CRITICALITY_TYPE
        Criticality Type. CRITICALITY_TYPE must be one of:

         high
            High impact.
         low
            Low impact.
         medium
            Medium impact.
         mission-critical
            Mission critical service, application or workload.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --criticality-level=CRITICALITY_LEVEL
        Criticality level. Can contain only lowercase letters, numeric
        characters, underscores, and dashes. Can have a maximum length of 63
        characters. Deprecated: Please refer to type instead.

     --criticality-mission-critical
        Indicates mission-critical Application, Service, or Workload.
        Deprecated: Please refer to type instead.

     Environment of the Application, Service, or Workload

     --environment-type=ENVIRONMENT_TYPE
        Environment Type. ENVIRONMENT_TYPE must be one of:

         development
            Development environment.
         production
            Production environment.
         staging
            Staging environment.
         test
            Test environment.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --environment=ENVIRONMENT
        Environment name. Can contain only lowercase letters, numeric
        characters, underscores, and dashes. Can have a maximum length of 63
        characters. Deprecated: Please refer to type instead.

     The deployment target of the application.

     Arguments for the target.

     The GKE deployment target.

     --gke-deployment-target-cluster-self-link=GKE_DEPLOYMENT_TARGET_CLUSTER_SELF_LINK
        The self link of the cluster where GKE based application is deployed.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --gke-deployment-target-kubernetes-service-account=GKE_DEPLOYMENT_TARGET_KUBERNETES_SERVICE_ACCOUNT
        The kubernetes service account that is created within the namespace
        provided above. Example: default or node-sa

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --gke-deployment-target-namespace=GKE_DEPLOYMENT_TARGET_NAMESPACE
        The namespace where the application is deployed.

        This flag argument must be specified if any of the other arguments in
        this group are specified.

     --gke-deployment-target-kubernetes-service-account-creation
        Whether to create the provided KSA. If true, the KSA will be created in
        the namespace provided above. If false, the KSA is expected to already
        exist in the namespace provided above.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

API REFERENCE
    This command uses the designcenter/v1 API. The full documentation for this
    API can be found at: http://cloud.google.com/application-design-center/docs

NOTES
    This variant is also available:

        $ gcloud alpha design-center spaces applications create
```

### gcloud alpha design-center spaces applications create

```text
NAME
    gcloud alpha design-center spaces applications create - create an
        application

SYNOPSIS
    gcloud alpha design-center spaces applications create
        (APPLICATION : --location=LOCATION --space=SPACE)
        --scope-type=SCOPE_TYPE
        (--source-application-template-revision=SOURCE_APPLICATION_TEMPLATE_REVISION | --source-shared-template-revision-uri=SOURCE_SHARED_TEMPLATE_REVISION_URI)
        [--app-parameters=[key=KEY],[value=VALUE]]
        [--component-parameters=[applicationInfo=APPLICATIONINFO],
          [component=COMPONENT],[parameters=PARAMETERS]]
        [--composite-application-parameters-service-account-map=[COMPOSITE_APPLICATION_PARAMETERS_SERVICE_ACCOUNT_MAP,
          ...]]
        [--connection-configs=[connectionUri=CONNECTIONURI],
          [destinationComponentParameters=DESTINATIONCOMPONENTPARAMETERS],
          [sourceComponentParameters=SOURCECOMPONENTPARAMETERS]]
        [--deployment-project=DEPLOYMENT_PROJECT]
        [--deployment-region=DEPLOYMENT_REGION] [--description=DESCRIPTION]
        [--display-name=DISPLAY_NAME] [--import-existing-resources]
        [--params-update-strategy=PARAMS_UPDATE_STRATEGY]
        [--service-account=SERVICE_ACCOUNT] [--type=TYPE]
        [--attributes-business-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          --attributes-developer-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          --attributes-operator-owners=[channel=CHANNEL],
          [displayName=DISPLAYNAME],[email=EMAIL]
          [--criticality-type=CRITICALITY_TYPE
          : --criticality-level=CRITICALITY_LEVEL
          --criticality-mission-critical] [--environment-type=ENVIRONMENT_TYPE
          : --environment=ENVIRONMENT]]
        [--gke-deployment-target-cluster-self-link=GKE_DEPLOYMENT_TARGET_CLUSTER_SELF_LINK --gke-deployment-target-kubernetes-service-account=GKE_DEPLOYMENT_TARGET_KUBERNETES_SERVICE_ACCOUNT --gke-deployment-target-namespace=GKE_DEPLOYMENT_TARGET_NAMESPACE : --gke-deployment-target-kubernetes-service-account-creation]
        [GCLOUD_WIDE_FLAG ...]
```

## Notes

- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `create` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`APPLICATION_TEMPLATE_ID`, `SPACE_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Deprecated flags: the help text marks `--criticality-level`, `--criticality-mission-critical` (`--[no-]criticality-mission-critical` in `update`) and `--environment` as deprecated ("Deprecated: Please refer to type instead."); use `--criticality-type` (`high`, `low`, `medium` or `mission-critical`) and `--environment-type` instead. In `--component-parameters` (and its `--add-` / `--remove-` forms), the nested `applicationInfo.attributes.criticality.level`, `criticality.missionCritical` and `environment.environment` are deprecated the same way; use `criticality.type` and `environment.type`.
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 593.0.0 (retrieved 2026-11-14). Release tracks on this page: alpha, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/design-center/spaces/applications/create (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
