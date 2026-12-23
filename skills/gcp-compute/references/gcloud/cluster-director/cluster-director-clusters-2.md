---
source: https://docs.cloud.google.com/sdk/gcloud/reference/cluster-director/clusters
---

# gcloud cluster-director clusters (part 2/2)

## Signature / Usage

GA commands show the full `gcloud help` text; alpha and beta commands show NAME and SYNOPSIS, plus EXAMPLES for commands that have no GA version, shown under one track only (the beta command when it exists, otherwise the alpha command; use `gcloud alpha|beta <command> --help` for the rest).

### gcloud cluster-director clusters update

Adapted (not in the official docs): in this help text, the `update` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`); example lines that `gcloud help` wraps inside an argument are joined, so that each argument is on one line (Notes); the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud cluster-director clusters update - updates a Cluster Director
        resource

SYNOPSIS
    gcloud cluster-director clusters update (CLUSTER : --location=LOCATION)
        (--add-filestore-instances=[id=ID],[name=NAME]
          --add-flex-start-instances=[id=ID],
          [machineType=MACHINETYPE],[maxDuration=MAXDURATION],[zone=ZONE]
          --add-labels=[ADD_LABELS,...]
          --add-lustre-instances=[id=ID],[name=NAME]
          --add-new-filestore-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],[fileshare=FILESHARE],
          [id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          --add-new-lustre-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],[filesystem=FILESYSTEM],[id=ID],
          [name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          --add-new-storage-buckets=[enableAutoclass=ENABLEAUTOCLASS],
          [enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS]
          --add-on-demand-instances=[id=ID],
          [machineType=MACHINETYPE],[zone=ZONE]
          --add-reserved-instances=[id=ID],[reservation=RESERVATION]
          --add-spot-instances=[id=ID],[machineType=MACHINETYPE],
          [terminationAction=TERMINATIONACTION],[zone=ZONE]
          --add-storage-buckets=[id=ID],[name=NAME] --description=DESCRIPTION
          --remove-filestore-instances=[REMOVE_FILESTORE_INSTANCES,...]
          --remove-flex-start-instances=[REMOVE_FLEX_START_INSTANCES,...]
          --remove-labels=[REMOVE_LABELS,...]
          --remove-lustre-instances=[REMOVE_LUSTRE_INSTANCES,...]
          --remove-on-demand-instances=[REMOVE_ON_DEMAND_INSTANCES,...]
          --remove-reserved-instances=[REMOVE_RESERVED_INSTANCES,...]
          --remove-spot-instances=[REMOVE_SPOT_INSTANCES,...]
          --remove-storage-buckets=[REMOVE_STORAGE_BUCKETS,...]
          --add-slurm-epilog-scripts=[ADD_SLURM_EPILOG_SCRIPTS,...]
          --add-slurm-node-sets=[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[id=ID],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [serviceAccount=SERVICEACCOUNT],
          [staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          --add-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]
          --add-slurm-prolog-scripts=[ADD_SLURM_PROLOG_SCRIPTS,...]
          --remove-slurm-epilog-scripts=[REMOVE_SLURM_EPILOG_SCRIPTS,...]
          --remove-slurm-node-sets=[REMOVE_SLURM_NODE_SETS,...]
          --remove-slurm-partitions=[REMOVE_SLURM_PARTITIONS,...]
          --remove-slurm-prolog-scripts=[REMOVE_SLURM_PROLOG_SCRIPTS,...]
          --slurm-default-partition=SLURM_DEFAULT_PARTITION
          --update-slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT]
          --update-slurm-node-sets=[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[id=ID],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          --update-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]) [--async]
        [GCLOUD_WIDE_FLAG ...]

DESCRIPTION
    gcloud cluster-director clusters update facilitates the updation of a
    cluster resource.

    There are following ways to update a cluster:
      o [Preferred] Use granular flags to update cluster specs, based on
        read-modify-update pattern.
        * Read the existing cluster specs through get cluster request.
        * Modify the cluster specs through granular flags.
        * Update the cluster specs through patch cluster request.

    Please refer to the examples below for more details.

EXAMPLES
    To update a cluster my-cluster in location us-central1-a with granular
    flags, run the following example:

    Add labels, compute instances, slurm node sets, slurm partitions and update
    description and default partition:

        $ gcloud cluster-director clusters update CLUSTER_ID \
            --location=us-central1-a \
            --description="My updated cluster description" \
            --add-labels=env=prod,client=gcloud-cli \
            --add-on-demand-instances=id=compute1,zone=us-central1-a,machineType=n2-standard-2 \
            --add-reserved-instances=id=compute2,reservation=zones/us-central1-a/reservations/{reservation} \
            --add-spot-instances=id=compute3,zone=us-central1-a,machineType=n2-standard-2 \
            --add-flex-start-instances=id=compute4,zone=us-central1-a,machineType=a4-highgpu-8g,maxDuration=10000s \
            --add-new-lustre-instances=lustre=locations/us-central1-a/instances/lustre1,capacityGb=1024,filesystem=lustre1 \
            --add-lustre-instances=locations/us-central1-a/instances/lustre0 --add-slurm-node-sets=id=nodeset1,computeId=compute1 \
            --add-slurm-node-sets=id=nodeset2,computeId=compute2 \
            --add-slurm-node-sets=id=nodeset3,computeId=compute3 \
            --add-slurm-node-sets=id=nodeset4,computeId=compute4 \
            --add-slurm-partitions=id=partition1,nodesetIds=[nodeset1] \
            --add-slurm-partitions=id=partition2,nodesetIds=[nodeset2,nodeset3,nodeset4] --slurm-default-partition=partition1 \
            --project=PROJECT_ID

    Update slurm node sets and slurm partitions:

        $ gcloud cluster-director clusters update CLUSTER_ID \
            --location=us-central1-a \
            --update-slurm-node-sets=id=nodeset1,staticNodeCount=2,maxDynamicNodeCount=10 \
            --update-slurm-partitions=id=partition1,nodesetIds=[nodeset0] \
            --project=PROJECT_ID

    Remove slurm node sets, slurm partitions and compute instances and update
    default partition:

        $ gcloud cluster-director clusters update CLUSTER_ID \
            --location=us-central1-a --slurm-default-partition=partition0 \
            --remove-labels=env,client \
            --remove-lustre-instances=locations/us-central1-a/instances/lustre0 --remove-slurm-partitions=partition1 \
            --remove-slurm-partitions=partition2 \
            --remove-slurm-node-sets=nodeset1 \
            --remove-slurm-node-sets=nodeset2 \
            --remove-slurm-node-sets=nodeset3 \
            --remove-slurm-node-sets=nodeset4 \
            --remove-on-demand-instances=compute1 \
            --remove-reserved-instances=compute2 \
            --remove-spot-instances=compute3 \
            --remove-flex-start-instances=compute4 \
            --project=PROJECT_ID

    Add and remove slurm prolog/epilog scripts:

        $ gcloud cluster-director clusters update CLUSTER_ID \
            --location=us-central1-a --add-slurm-prolog-scripts=script1.sh \
            --remove-slurm-epilog-scripts=script2.sh \
            --project=PROJECT_ID

POSITIONAL ARGUMENTS
     Cluster resource - Name of the cluster resource. Formats: cluster |
     projects/{project}/locations/{locations}/clusters/{cluster} The arguments
     in this group can be used to specify the attributes of this resource.
     (NOTE) Some attributes are not given arguments in this group but can be
     set in other ways.

     To set the project attribute:
      * provide the argument cluster on the command line with a fully
        specified name;
      * provide the argument --project on the command line;
      * set the property core/project.

     This must be specified.

       CLUSTER
          ID of the cluster or fully qualified identifier for the cluster.

          To set the cluster attribute:
          + provide the argument cluster on the command line.

          This positional argument must be specified if any of the other
          arguments in this group are specified.

       --location=LOCATION
          Location ID of the cluster resource.

          To set the location attribute:
          + provide the argument cluster on the command line with a fully
            specified name;
          + provide the argument --location on the command line.

REQUIRED FLAGS
     Flag Configurations to define cluster updates.

     At least one of these must be specified:

       --add-filestore-instances=[id=ID],[name=NAME]
          Reference of existing filestore instance.

          id: ID of the filestore resource, used to refer to this resource in
          storage-configs. name: Name of the existing filestore instance to
          import from your project in the format of
          locations/us-central1/instances/filestore-1.

          For example --add-filestore-instances
          id=my-fs,name=locations/us-central1/instances/filestore-1.

          Sets add_filestore_instances value.

          Shorthand Example:

              --add-filestore-instances=id=string,name=string --add-filestore-instances=id=string,name=string

          JSON Example:

              --add-filestore-instances='[{"id": "string", "name": "string"}]'

          File Example:

              --add-filestore-instances=path_to_file.(yaml|json)

       --add-flex-start-instances=[id=ID],[machineType=MACHINETYPE],[maxDuration=MAXDURATION],[zone=ZONE]
          Parameters to define cluster Flex Start instances.

          For example --add-flex-start-instances
          id=c1,zone=us-central1-a,machineType=n1-standard-1,maxDuration=10000s.

          Sets add_flex_start_instances value.

          Shorthand Example:

              --add-flex-start-instances=id=string,machineType=string,maxDuration=string,zone=string --add-flex-start-instances=id=string,machineType=string,maxDuration=string,zone=string

          JSON Example:

              --add-flex-start-instances='[{"id": "string", "machineType": "string", "maxDuration": "string", "zone": "string"}]'

          File Example:

              --add-flex-start-instances=path_to_file.(yaml|json)

       --add-labels=[ADD_LABELS,...]
          Cluster labels as key value pairs.

          For example --add-labels key1=value1,key2=value2.

          Sets add_labels value.

          Shorthand Example:

              --add-labels={string=string}

          JSON Example:

              --add-labels='{"string": "string"}'

          File Example:

              --add-labels=path_to_file.(yaml|json)

       --add-lustre-instances=[id=ID],[name=NAME]
          Reference of existing Lustre instance.

          id: ID of the lustre resource, used to refer to this resource in
          storage-configs. name: Name of the existing Managed Lustre instance
          to import from your project in the format of
          locations/us-central1/instances/lustre-1.

          For example --add-lustre-instances
          id=my-lustre,name=locations/us-central1/instances/lustre-1.

          Sets add_lustre_instances value.

          Shorthand Example:

              --add-lustre-instances=id=string,name=string --add-lustre-instances=id=string,name=string

          JSON Example:

              --add-lustre-instances='[{"id": "string", "name": "string"}]'

          File Example:

              --add-lustre-instances=path_to_file.(yaml|json)

       --add-new-filestore-instances=[capacityGb=CAPACITYGB],[description=DESCRIPTION],[fileshare=FILESHARE],[id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          Parameters to create a filestore instance.

          Required fields:
          + id
          + name
          + tier
          + capacityGb
          + fileshare

          For example --create-filestores
          id=my-fs,name=locations/us-central1/instances/filestore-1,tier=REGIONAL,capacityGb=1024,fileshare=share1

          id: Alphanumeric identifier of the filestore resource. Can be used to
          refer to this resource in storage-configs. name: Name of the
          filestore instance to create in your project in the format of
          locations/us-central1/instances/filestore-1.

          capacityGb: Size of the filestore in GiB. Must be between 1024 and
          102400, and must meet scalability requirements described at
          https://cloud.google.com/filestore/docs/service-tiers.

          fileshare: The directory on a Filestore instance where all shared
          files are stored. Must match the regex [a-z]([-a-z0-9]*[a-z0-9])?, be
          1-63 characters in length, and comply with RFC1035.

          Supported protocol values:
          + NFSV3
          + NFSV41
          + If not specified, defaults to NFSV3

          Defaults:
          + protocol: NFSV3.

          Sets add_new_filestore_instances value.

          Shorthand Example:

              --add-new-filestore-instances=capacityGb=int,description=string,fileshare=string,id=string,name=string,protocol=string,tier=string --add-new-filestore-instances=capacityGb=int,description=string,fileshare=string,id=string,name=string,protocol=string,tier=string

          JSON Example:

              --add-new-filestore-instances='[{"capacityGb": int, "description": "string", "fileshare": "string", "id": "string", "name": "string", "protocol": "string", "tier": "string"}]'

          File Example:

              --add-new-filestore-instances=path_to_file.(yaml|json)

       --add-new-lustre-instances=[capacityGb=CAPACITYGB],[description=DESCRIPTION],[filesystem=FILESYSTEM],[id=ID],[name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          Parameters to create a Lustre instance.

          Required fields:
          + id
          + name
          + capacityGb
          + filesystem.

          id: ID of the lustre resource, used to refer to this resource in
          storage-configs.

          name: Name of the Managed Lustre instance to create in your project
          in the format of locations/us-central1/instances/lustre-1.

          For example --add-new-lustre-instances
          id=my-lustre,name=locations/us-central1/instances/lustre-1,capacityGb=1024,filesystem=fs-1,perUnitStorageThroughput=1000

          Values for perUnitStorageThroughput: 125, 250, 500, 1000.

          Sets add_new_lustre_instances value.

          Shorthand Example:

              --add-new-lustre-instances=capacityGb=int,description=string,filesystem=string,id=string,name=string,perUnitStorageThroughput=int --add-new-lustre-instances=capacityGb=int,description=string,filesystem=string,id=string,name=string,perUnitStorageThroughput=int

          JSON Example:

              --add-new-lustre-instances='[{"capacityGb": int, "description": "string", "filesystem": "string", "id": "string", "name": "string", "perUnitStorageThroughput": int}]'

          File Example:

              --add-new-lustre-instances=path_to_file.(yaml|json)

       --add-new-storage-buckets=[enableAutoclass=ENABLEAUTOCLASS],[enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS]
          Parameters to create a Google Cloud Storage bucket.

          Required fields:
          + id
          + name

          For example --add-new-storage-buckets
          id=my-bucket,name=bucket-1,storageClass=STANDARD,enableHNS=true

          Supported storageClass values:
          + STANDARD
          + NEARLINE
          + COLDLINE
          + ARCHIVE

          Defaults:
          + storageClass: STANDARD

          Note:
          + Either storageClass or enableAutoclass can be set.
          + HNS: Hierarchical namespace. Hierarchical namespace buckets
            cannot use Autoclass.

          Sets add_new_storage_buckets value.

          Shorthand Example:

              --add-new-storage-buckets=enableAutoclass=boolean,enableHNS=boolean,id=string,name=string,storageClass=string --add-new-storage-buckets=enableAutoclass=boolean,enableHNS=boolean,id=string,name=string,storageClass=string

          JSON Example:

              --add-new-storage-buckets='[{"enableAutoclass": boolean, "enableHNS": boolean, "id": "string", "name": "string", "storageClass": "string"}]'

          File Example:

              --add-new-storage-buckets=path_to_file.(yaml|json)

       --add-on-demand-instances=[id=ID],[machineType=MACHINETYPE],[zone=ZONE]
          Parameters to define cluster on demand instances.

          For example --add-on-demand-instances
          id=c1,zone=us-central1-a,machineType=n1-standard-1.

          Sets add_on_demand_instances value.

          Shorthand Example:

              --add-on-demand-instances=id=string,machineType=string,zone=string --add-on-demand-instances=id=string,machineType=string,zone=string

          JSON Example:

              --add-on-demand-instances='[{"id": "string", "machineType": "string", "zone": "string"}]'

          File Example:

              --add-on-demand-instances=path_to_file.(yaml|json)

       --add-reserved-instances=[id=ID],[reservation=RESERVATION]
          Parameters to define cluster reserved instances.

          For example --add-reserved-instances
          id=c1,reservation=zones/us-central1-a/reservations/reservation-1.

          Sets add_reserved_instances value.

          Shorthand Example:

              --add-reserved-instances=id=string,reservation=string --add-reserved-instances=id=string,reservation=string

          JSON Example:

              --add-reserved-instances='[{"id": "string", "reservation": "string"}]'

          File Example:

              --add-reserved-instances=path_to_file.(yaml|json)

       --add-spot-instances=[id=ID],[machineType=MACHINETYPE],[terminationAction=TERMINATIONACTION],[zone=ZONE]
          Parameters to define cluster spot instances.

          For example --add-spot-instances
          id=c1,zone=us-central1-a,machineType=n1-standard-1.

          Sets add_spot_instances value.

          Shorthand Example:

              --add-spot-instances=id=string,machineType=string,terminationAction=string,zone=string --add-spot-instances=id=string,machineType=string,terminationAction=string,zone=string

          JSON Example:

              --add-spot-instances='[{"id": "string", "machineType": "string", "terminationAction": "string", "zone": "string"}]'

          File Example:

              --add-spot-instances=path_to_file.(yaml|json)

       --add-storage-buckets=[id=ID],[name=NAME]
          Reference of existing Google Cloud Storage bucket.

          id: ID of the bucket resource, used to refer to this resource in
          storage-configs. name: Name of the existing Cloud Storage bucket to
          import from your project in the format of bucket-name.

          For example --add-storage-buckets id=my-bucket,name=bucket-1.

          Sets add_storage_buckets value.

          Shorthand Example:

              --add-storage-buckets=id=string,name=string --add-storage-buckets=id=string,name=string

          JSON Example:

              --add-storage-buckets='[{"id": "string", "name": "string"}]'

          File Example:

              --add-storage-buckets=path_to_file.(yaml|json)

       --description=DESCRIPTION
          Description of the cluster.

          For example --description "My cluster"

       --remove-filestore-instances=[REMOVE_FILESTORE_INSTANCES,...]
          Parameters to remove filestore instance config by filestore name.

          For example --remove-filestore-instances
          locations/us-central1/instances/filestore-1,locations/us-central1/instances/filestore-2,...

       --remove-flex-start-instances=[REMOVE_FLEX_START_INSTANCES,...]
          Parameters to remove Flex Start instance config by compute id.

          For example --remove-flex-start-instances c1,c2,...

       --remove-labels=[REMOVE_LABELS,...]
          Parameters to remove cluster label by key.

          For example --remove-labels key1,key2,...

       --remove-lustre-instances=[REMOVE_LUSTRE_INSTANCES,...]
          Parameters to remove lustre instance config by lustre name.

          For example --remove-lustre-instances
          locations/us-central1/instances/lustre-1,locations/us-central1/instances/lustre-2,...

       --remove-on-demand-instances=[REMOVE_ON_DEMAND_INSTANCES,...]
          Parameters to remove on demand instances config by compute id.

          For example --remove-on-demand-instances c1,c2,...

       --remove-reserved-instances=[REMOVE_RESERVED_INSTANCES,...]
          Parameters to remove reserved instance config by compute id.

          For example --remove-reserved-instances c1,c2,...

       --remove-spot-instances=[REMOVE_SPOT_INSTANCES,...]
          Parameters to remove spot instance config by compute id.

          For example --remove-spot-instances c1,c2,...

       --remove-storage-buckets=[REMOVE_STORAGE_BUCKETS,...]
          Parameters to remove Google Cloud Storage bucket by bucket name.

          For example --remove-storage-buckets bucket-1,bucket-2,...

       Orchestrator configuration for the cluster.

       Slurm orchestrator configuration for the cluster.

       --add-slurm-epilog-scripts=[ADD_SLURM_EPILOG_SCRIPTS,...]
          Slurm epilog bash scripts.

          For example --add-slurm-epilog-scripts script1.sh,script2.sh

       --add-slurm-node-sets=[computeId=COMPUTEID],[computeInstance=COMPUTEINSTANCE],[id=ID],[maxDynamicNodeCount=MAXDYNAMICNODECOUNT],[serviceAccount=SERVICEACCOUNT],[staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          Parameters to define slurm cluster nodeset config.

          Required fields:
          + id

          For example --add-slurm-node-sets
          id=ns1,computeId=c1,staticNodeCount=1,maxDynamicNodeCount=2,computeInstance=[startupScript="echo
          hello",labels="k1=v1"]

          Defaults:
          + serviceAccount.email: the project's default Compute Engine
            service account
          + serviceAccount.scopes: the cloud-platform scope

          Note:
          + serviceAccount:
            - Cannot be changed after the nodeset is created.
          + startupScript:
            - Either str or file_path
            - For file_path, only bash file format (.sh or .bash) is
              supported.
            - For file_path, only absolute path is supported.

            Sets add_slurm_node_sets value.

          Shorthand Example:

              --add-slurm-node-sets=computeId=string,computeInstance={bootDisk={sizeGb=int,type=string},labels={string=string},startupScript=string},id=string,maxDynamicNodeCount=int,serviceAccount={email=string,scopes=[string]},staticNodeCount=int,storageConfigs=[{id=string,localMount=string}] --add-slurm-node-sets=computeId=string,computeInstance={bootDisk={sizeGb=int,type=string},labels={string=string},startupScript=string},id=string,maxDynamicNodeCount=int,serviceAccount={email=string,scopes=[string]},staticNodeCount=int,storageConfigs=[{id=string,localMount=string}]

          JSON Example:

              --add-slurm-node-sets='[{"computeId": "string", "computeInstance": {"bootDisk": {"sizeGb": int, "type": "string"}, "labels": {"string": "string"}, "startupScript": "string"}, "id": "string", "maxDynamicNodeCount": int, "serviceAccount": {"email": "string", "scopes": ["string"]}, "staticNodeCount": int, "storageConfigs": [{"id": "string", "localMount": "string"}]}]'

          File Example:

              --add-slurm-node-sets=path_to_file.(yaml|json)

       --add-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]
          Parameters to define slurm cluster partitions.

          For example --add-slurm-partitions id=p1,nodesetIds=[ns1,ns2].

          Sets add_slurm_partitions value.

          Shorthand Example:

              --add-slurm-partitions=id=string,nodeSetIds=[string] --add-slurm-partitions=id=string,nodeSetIds=[string]

          JSON Example:

              --add-slurm-partitions='[{"id": "string", "nodeSetIds": ["string"]}]'

          File Example:

              --add-slurm-partitions=path_to_file.(yaml|json)

       --add-slurm-prolog-scripts=[ADD_SLURM_PROLOG_SCRIPTS,...]
          Slurm prolog bash scripts.

          For example --add-slurm-prolog-scripts script1.sh,script2.sh

       --remove-slurm-epilog-scripts=[REMOVE_SLURM_EPILOG_SCRIPTS,...]
          Scripts to remove from Slurm epilog bash scripts.

          For example --remove-slurm-epilog-scripts script1.sh,script2.sh

       --remove-slurm-node-sets=[REMOVE_SLURM_NODE_SETS,...]
          Parameters to remove slurm nodeset config by nodeset id.

          For example --remove-slurm-node-sets ns1,ns2,...

       --remove-slurm-partitions=[REMOVE_SLURM_PARTITIONS,...]
          Parameters to remove slurm partition config by partition id.

          For example --remove-slurm-partitions p1,p2,...

       --remove-slurm-prolog-scripts=[REMOVE_SLURM_PROLOG_SCRIPTS,...]
          Scripts to remove from Slurm prolog bash scripts.

          For example --remove-slurm-prolog-scripts script1.sh,script2.sh

       --slurm-default-partition=SLURM_DEFAULT_PARTITION
          Parameters to define slurm cluster default partition.

          For example --slurm-default-partition p1

       --update-slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],[serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT]
          Parameters to update slurm cluster login node. Only bootDisk, count,
          serviceAccount, and startupScript can be updated.

          For example --update-slurm-login-node count=2,startupScript="echo
          hello"

          Note:
          + serviceAccount:
            - Changing the service account restarts the login nodes and
              changes their SSH host keys.

            Sets update_slurm_login_node value.

          Shorthand Example:

              --update-slurm-login-node=bootDisk={sizeGb=int,type=string},count=int,serviceAccount={email=string,scopes=[string]},startupScript=string

          JSON Example:

              --update-slurm-login-node='{"bootDisk": {"sizeGb": int, "type": "string"}, "count": int, "serviceAccount": {"email": "string", "scopes": ["string"]}, "startupScript": "string"}'

          File Example:

              --update-slurm-login-node=path_to_file.(yaml|json)

       --update-slurm-node-sets=[computeId=COMPUTEID],[computeInstance=COMPUTEINSTANCE],[id=ID],[maxDynamicNodeCount=MAXDYNAMICNODECOUNT],[staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          Parameters to define and update slurm cluster nodeset config.

          For example --update-slurm-node-sets
          id=ns1,staticNodeCount=1,maxDynamicNodeCount=2,computeInstance=[startupScript="echo
          hello"].

          Sets update_slurm_node_sets value.

          Shorthand Example:

              --update-slurm-node-sets=computeId=string,computeInstance={bootDisk={sizeGb=int,type=string},labels={string=string},startupScript=string},id=string,maxDynamicNodeCount=int,staticNodeCount=int,storageConfigs=[{id=string,localMount=string}] --update-slurm-node-sets=computeId=string,computeInstance={bootDisk={sizeGb=int,type=string},labels={string=string},startupScript=string},id=string,maxDynamicNodeCount=int,staticNodeCount=int,storageConfigs=[{id=string,localMount=string}]

          JSON Example:

              --update-slurm-node-sets='[{"computeId": "string", "computeInstance": {"bootDisk": {"sizeGb": int, "type": "string"}, "labels": {"string": "string"}, "startupScript": "string"}, "id": "string", "maxDynamicNodeCount": int, "staticNodeCount": int, "storageConfigs": [{"id": "string", "localMount": "string"}]}]'

          File Example:

              --update-slurm-node-sets=path_to_file.(yaml|json)

       --update-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]
          Parameters to define and update slurm cluster partition config.

          For example --update-slurm-partitions id=p1,nodesetIds=[ns1,ns2].

          Sets update_slurm_partitions value.

          Shorthand Example:

              --update-slurm-partitions=id=string,nodeSetIds=[string] --update-slurm-partitions=id=string,nodeSetIds=[string]

          JSON Example:

              --update-slurm-partitions='[{"id": "string", "nodeSetIds": ["string"]}]'

          File Example:

              --update-slurm-partitions=path_to_file.(yaml|json)

OPTIONAL FLAGS
     --async
        Return immediately, without waiting for the operation in progress to
        complete.

GCLOUD WIDE FLAGS
    These flags are available to all commands: --access-token-file, --account,
    --billing-project, --configuration, --flags-file, --flatten, --format,
    --help, --impersonate-service-account, --log-http, --project, --quiet,
    --trace-token, --user-output-enabled, --verbosity.

    Run $ gcloud help for details.

GUIDANCE
  Incremental updates
    Updates use a read-modify-write pattern: the command fetches the existing
    cluster configuration, applies the requested --add-*, --update-*, or
    --remove-* flag changes, and sends a patch request for only the modified
    fields so existing resources are not unintentionally overwritten.

  Using flags files
    Store reusable cluster update flags in a YAML or JSON file and pass
    --flags-file=FILE to apply repeatable modifications across clusters.

  Imported clusters
    The --add-existing-instances and --remove-existing-instances flags (in
    ALPHA and BETA) correspond to the Imported Clusters feature of Cluster
    Director, allowing you to attach or remove existing Compute Engine
    instances (by project, zonal or regional managed instance group,
    reservation, reservation block, or reservation sub-block, optionally
    filtered by labels) on an imported cluster.

NOTES
    These variants are also available:

        $ gcloud alpha cluster-director clusters update

        $ gcloud beta cluster-director clusters update
```

Adapted (not in the official docs): runnable form of the example(s) above: lines wrapped by `gcloud help` are joined and the corrections listed in Notes are applied.

```bash
gcloud cluster-director clusters update CLUSTER_ID \
    --location=us-central1-a \
    --description="My updated cluster description" \
    --add-labels=env=prod,client=gcloud-cli \
    --add-on-demand-instances=id=compute1,zone=us-central1-a,machineType=n2-standard-2 \
    --add-reserved-instances=id=compute2,reservation=zones/us-central1-a/reservations/{reservation} \
    --add-spot-instances=id=compute3,zone=us-central1-a,machineType=n2-standard-2 \
    --add-flex-start-instances=id=compute4,zone=us-central1-a,machineType=a4-highgpu-8g,maxDuration=10000s \
    --add-new-lustre-instances=id=lustre1,name=locations/us-central1-a/instances/lustre1,capacityGb=1024,filesystem=lustre1 \
    --add-lustre-instances=id=lustre0,name=locations/us-central1-a/instances/lustre0 \
    --add-slurm-node-sets=id=nodeset1,computeId=compute1 \
    --add-slurm-node-sets=id=nodeset2,computeId=compute2 \
    --add-slurm-node-sets=id=nodeset3,computeId=compute3 \
    --add-slurm-node-sets=id=nodeset4,computeId=compute4 \
    --add-slurm-partitions=id=partition1,nodeSetIds=[nodeset1] \
    --add-slurm-partitions=id=partition2,nodeSetIds=[nodeset2,nodeset3,nodeset4] \
    --slurm-default-partition=partition1 \
    --project=PROJECT_ID

gcloud cluster-director clusters update CLUSTER_ID \
    --location=us-central1-a \
    --update-slurm-node-sets=id=nodeset1,staticNodeCount=2,maxDynamicNodeCount=10 \
    --update-slurm-partitions=id=partition1,nodeSetIds=[nodeset0] \
    --project=PROJECT_ID

gcloud cluster-director clusters update CLUSTER_ID \
    --location=us-central1-a \
    --slurm-default-partition=partition0 \
    --remove-labels=env,client \
    --remove-lustre-instances=locations/us-central1-a/instances/lustre0 \
    --remove-slurm-partitions=partition1 \
    --remove-slurm-partitions=partition2 \
    --remove-slurm-node-sets=nodeset1 \
    --remove-slurm-node-sets=nodeset2 \
    --remove-slurm-node-sets=nodeset3 \
    --remove-slurm-node-sets=nodeset4 \
    --remove-on-demand-instances=compute1 \
    --remove-reserved-instances=compute2 \
    --remove-spot-instances=compute3 \
    --remove-flex-start-instances=compute4 \
    --project=PROJECT_ID
```

### gcloud beta cluster-director clusters create

```text
NAME
    gcloud beta cluster-director clusters create - creates a Cluster Director
        resource

SYNOPSIS
    gcloud beta cluster-director clusters create
        (CLUSTER : --location=LOCATION)
        (--buckets=[id=ID],[name=NAME]
          --create-buckets=[enableAutoclass=ENABLEAUTOCLASS],
          [enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS]
          --create-filestores=[capacityGb=CAPACITYGB],[description=DESCRIPTION],
          [fileshare=FILESHARE],
          [id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          --create-lustres=[capacityGb=CAPACITYGB],[description=DESCRIPTION],
          [filesystem=FILESYSTEM],[id=ID],
          [name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          --description=DESCRIPTION --filestores=[id=ID],[name=NAME]
          --flex-start-instances=[id=ID],[machineType=MACHINETYPE],
          [maxDuration=MAXDURATION],[networkTags=NETWORKTAGS],[zone=ZONE]
          --labels=[LABELS,...] --lustres=[id=ID],[name=NAME]
          --nfs=[id=ID],[mountOptions=MOUNTOPTIONS],
          [remoteMount=REMOTEMOUNT],[serverIpAddress=SERVERIPADDRESS]
          --on-demand-instances=[id=ID],
          [machineType=MACHINETYPE],[networkTags=NETWORKTAGS],[zone=ZONE]
          --reference-architecture=REFERENCE_ARCHITECTURE
          --reserved-instances=[id=ID],
          [networkTags=NETWORKTAGS],[reservation=RESERVATION]
          --spot-instances=[id=ID],[machineType=MACHINETYPE],
          [networkTags=NETWORKTAGS],
          [terminationAction=TERMINATIONACTION],[zone=ZONE]
          --create-network=[description=DESCRIPTION],[name=NAME]
          | [--network=NETWORK --subnet=SUBNET
          : --network-project=NETWORK_PROJECT]
          --existing-instances=[id=ID],
          [instanceGroupManager=INSTANCEGROUPMANAGER],[labels=LABELS],
          [project=PROJECT],
          [regionInstanceGroupManager=REGIONINSTANCEGROUPMANAGER],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          | --managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [additionalDisks=ADDITIONALDISKS],[bootDisk=BOOTDISK],
          [computeId=COMPUTEID],[enableOsLogin=ENABLEOSLOGIN],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [metadata=METADATA],[serviceAccount=SERVICEACCOUNT],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          | --slurm-default-partition=SLURM_DEFAULT_PARTITION
          --slurm-epilog-scripts=[SLURM_EPILOG_SCRIPTS,...]
          --slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],
          [enableOsLogin=ENABLEOSLOGIN],[enablePublicIps=ENABLEPUBLICIPS],
          [labels=LABELS],[machineType=MACHINETYPE],[networkTags=NETWORKTAGS],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT],
          [storageConfigs=STORAGECONFIGS],[zone=ZONE]
          --slurm-node-sets=[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[id=ID],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [serviceAccount=SERVICEACCOUNT],
          [staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          --slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]
          --slurm-prolog-scripts=[SLURM_PROLOG_SCRIPTS,...]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters delete

```text
NAME
    gcloud beta cluster-director clusters delete - deletes a Cluster Director
        resource

SYNOPSIS
    gcloud beta cluster-director clusters delete
        (CLUSTER : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters describe

```text
NAME
    gcloud beta cluster-director clusters describe - gets details of a Cluster
        Director resource

SYNOPSIS
    gcloud beta cluster-director clusters describe
        (CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters export

```text
NAME
    gcloud beta cluster-director clusters export - exports a Cluster Director
        resource

SYNOPSIS
    gcloud beta cluster-director clusters export
        (CLUSTER : --location=LOCATION) [--destination=DESTINATION]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters import

```text
NAME
    gcloud beta cluster-director clusters import - imports a Cluster Director
        resource

SYNOPSIS
    gcloud beta cluster-director clusters import
        (CLUSTER : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters list

```text
NAME
    gcloud beta cluster-director clusters list - list Cluster Director
        resources

SYNOPSIS
    gcloud beta cluster-director clusters list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud beta cluster-director clusters update

```text
NAME
    gcloud beta cluster-director clusters update - updates a Cluster Director
        resource

SYNOPSIS
    gcloud beta cluster-director clusters update
        (CLUSTER : --location=LOCATION)
        (--add-filestore-instances=[id=ID],[name=NAME]
          --add-flex-start-instances=[id=ID],[machineType=MACHINETYPE],
          [maxDuration=MAXDURATION],[networkTags=NETWORKTAGS],[zone=ZONE]
          --add-labels=[ADD_LABELS,...]
          --add-lustre-instances=[id=ID],[name=NAME]
          --add-new-filestore-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],[fileshare=FILESHARE],
          [id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          --add-new-lustre-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],[filesystem=FILESYSTEM],[id=ID],
          [name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          --add-new-storage-buckets=[enableAutoclass=ENABLEAUTOCLASS],
          [enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS]
          --add-nfs=[id=ID],[mountOptions=MOUNTOPTIONS],
          [remoteMount=REMOTEMOUNT],[serverIpAddress=SERVERIPADDRESS]
          --add-on-demand-instances=[id=ID],
          [machineType=MACHINETYPE],[networkTags=NETWORKTAGS],[zone=ZONE]
          --add-reserved-instances=[id=ID],
          [networkTags=NETWORKTAGS],[reservation=RESERVATION]
          --add-spot-instances=[id=ID],[machineType=MACHINETYPE],
          [networkTags=NETWORKTAGS],
          [terminationAction=TERMINATIONACTION],[zone=ZONE]
          --add-storage-buckets=[id=ID],[name=NAME] --description=DESCRIPTION
          --remove-filestore-instances=[REMOVE_FILESTORE_INSTANCES,...]
          --remove-flex-start-instances=[REMOVE_FLEX_START_INSTANCES,...]
          --remove-labels=[REMOVE_LABELS,...]
          --remove-lustre-instances=[REMOVE_LUSTRE_INSTANCES,...]
          --remove-nfs=[REMOVE_NFS,...]
          --remove-on-demand-instances=[REMOVE_ON_DEMAND_INSTANCES,...]
          --remove-reserved-instances=[REMOVE_RESERVED_INSTANCES,...]
          --remove-spot-instances=[REMOVE_SPOT_INSTANCES,...]
          --remove-storage-buckets=[REMOVE_STORAGE_BUCKETS,...]
          --add-existing-instances=[id=ID],
          [instanceGroupManager=INSTANCEGROUPMANAGER],[labels=LABELS],
          [project=PROJECT],
          [regionInstanceGroupManager=REGIONINSTANCEGROUPMANAGER],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          --remove-existing-instances=[REMOVE_EXISTING_INSTANCES,...]
          | --add-managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [additionalDisks=ADDITIONALDISKS],[bootDisk=BOOTDISK],
          [computeId=COMPUTEID],[enableOsLogin=ENABLEOSLOGIN],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [metadata=METADATA],[serviceAccount=SERVICEACCOUNT],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          --remove-managed-instance-groups=[REMOVE_MANAGED_INSTANCE_GROUPS,...]
          --update-managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [bootDisk=BOOTDISK],[computeId=COMPUTEID],
          [enableOsLogin=ENABLEOSLOGIN],[enablePublicIps=ENABLEPUBLICIPS],
          [id=ID],[labels=LABELS],[metadata=METADATA],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          | --add-slurm-epilog-scripts=[ADD_SLURM_EPILOG_SCRIPTS,...]
          --add-slurm-node-sets=[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[id=ID],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [serviceAccount=SERVICEACCOUNT],
          [staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          --add-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]
          --add-slurm-prolog-scripts=[ADD_SLURM_PROLOG_SCRIPTS,...]
          --remove-slurm-epilog-scripts=[REMOVE_SLURM_EPILOG_SCRIPTS,...]
          --remove-slurm-node-sets=[REMOVE_SLURM_NODE_SETS,...]
          --remove-slurm-partitions=[REMOVE_SLURM_PARTITIONS,...]
          --remove-slurm-prolog-scripts=[REMOVE_SLURM_PROLOG_SCRIPTS,...]
          --slurm-default-partition=SLURM_DEFAULT_PARTITION
          --update-slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT]
          --update-slurm-node-sets=[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[id=ID],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]
          --update-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters create

```text
NAME
    gcloud alpha cluster-director clusters create - creates a Cluster Director
        resource

SYNOPSIS
    gcloud alpha cluster-director clusters create
        (CLUSTER : --location=LOCATION)
        (--buckets=[id=ID],[name=NAME]
          --create-buckets=[enableAutoclass=ENABLEAUTOCLASS],
          [enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS],
          [terminalStorageClass=TERMINALSTORAGECLASS]
          --create-filestores=[capacityGb=CAPACITYGB],[description=DESCRIPTION],
          [fileshare=FILESHARE],
          [id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          --create-lustres=[capacityGb=CAPACITYGB],[description=DESCRIPTION],
          [dynamicTierOptionsMode=DYNAMICTIEROPTIONSMODE],
          [filesystem=FILESYSTEM],[id=ID],
          [name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          --description=DESCRIPTION --filestores=[id=ID],[name=NAME]
          --flex-start-instances=[id=ID],[machineType=MACHINETYPE],
          [maxDuration=MAXDURATION],[networkTags=NETWORKTAGS],[zone=ZONE]
          --labels=[LABELS,...] --lustres=[id=ID],[name=NAME]
          --nfs=[id=ID],[mountOptions=MOUNTOPTIONS],
          [remoteMount=REMOTEMOUNT],[serverIpAddress=SERVERIPADDRESS]
          --on-demand-instances=[id=ID],
          [machineType=MACHINETYPE],[networkTags=NETWORKTAGS],[zone=ZONE]
          --reference-architecture=REFERENCE_ARCHITECTURE
          --reserved-instances=[id=ID],[networkTags=NETWORKTAGS],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          --spot-instances=[id=ID],[machineType=MACHINETYPE],
          [networkTags=NETWORKTAGS],
          [terminationAction=TERMINATIONACTION],[zone=ZONE]
          --controller-version=CONTROLLER_VERSION
          --no-enable-slurm-health-check --slurm-config=[SLURM_CONFIG,...]
          --slurm-default-partition=SLURM_DEFAULT_PARTITION
          --slurm-epilog-scripts=[SLURM_EPILOG_SCRIPTS,...]
          --slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],
          [enableOsLogin=ENABLEOSLOGIN],[enablePublicIps=ENABLEPUBLICIPS],
          [labels=LABELS],[machineType=MACHINETYPE],[networkTags=NETWORKTAGS],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT],
          [storageConfigs=STORAGECONFIGS],[zone=ZONE]
          --slurm-node-sets=[bootDisk=BOOTDISK],[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[config=CONFIG],
          [container-resource-labels=CONTAINER-RESOURCE-LABELS],
          [container-startup-script=CONTAINER-STARTUP-SCRIPT],
          [containerNodePool=CONTAINERNODEPOOL],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [staticNodeCount=STATICNODECOUNT],
          [storageConfigs=STORAGECONFIGS],[type=TYPE]
          --slurm-partitions=[config=CONFIG],[id=ID],[nodeSetIds=NODESETIDS]
          --slurm-prolog-scripts=[SLURM_PROLOG_SCRIPTS,...]
          --slurm-task-epilog-scripts=[SLURM_TASK_EPILOG_SCRIPTS,...]
          --slurm-task-prolog-scripts=[SLURM_TASK_PROLOG_SCRIPTS,...]
          | --existing-instances=[id=ID],
          [instanceGroupManager=INSTANCEGROUPMANAGER],[labels=LABELS],
          [project=PROJECT],
          [regionInstanceGroupManager=REGIONINSTANCEGROUPMANAGER],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          | --managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [additionalDisks=ADDITIONALDISKS],[bootDisk=BOOTDISK],
          [computeId=COMPUTEID],[enableOsLogin=ENABLEOSLOGIN],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [metadata=METADATA],[serviceAccount=SERVICEACCOUNT],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          --create-network=[description=DESCRIPTION],[name=NAME]
          | [--network=NETWORK --subnet=SUBNET
          : --network-project=NETWORK_PROJECT]) [--async]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters delete

```text
NAME
    gcloud alpha cluster-director clusters delete - deletes a Cluster Director
        resource

SYNOPSIS
    gcloud alpha cluster-director clusters delete
        (CLUSTER : --location=LOCATION) [--async] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters describe

```text
NAME
    gcloud alpha cluster-director clusters describe - gets details of a Cluster
        Director resource

SYNOPSIS
    gcloud alpha cluster-director clusters describe
        (CLUSTER : --location=LOCATION) [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters export

```text
NAME
    gcloud alpha cluster-director clusters export - exports a Cluster Director
        resource

SYNOPSIS
    gcloud alpha cluster-director clusters export
        (CLUSTER : --location=LOCATION) [--destination=DESTINATION]
        [--endpoint-mode=ENDPOINT_MODE] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters import

```text
NAME
    gcloud alpha cluster-director clusters import - imports a Cluster Director
        resource

SYNOPSIS
    gcloud alpha cluster-director clusters import
        (CLUSTER : --location=LOCATION) [--async]
        [--endpoint-mode=ENDPOINT_MODE] [--source=SOURCE]
        [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters list

```text
NAME
    gcloud alpha cluster-director clusters list - list Cluster Director
        resources

SYNOPSIS
    gcloud alpha cluster-director clusters list --location=LOCATION
        [--filter=EXPRESSION] [--limit=LIMIT] [--page-size=PAGE_SIZE]
        [--sort-by=[FIELD,...]] [--uri] [GCLOUD_WIDE_FLAG ...]
```

### gcloud alpha cluster-director clusters ssh

Adapted (not in the official docs): in this help text, the `ssh` example names the target project with the `PROJECT_ID` placeholder and the existing resources with placeholders (`CLUSTER_ID`), also in its description; the rest of the help text is verbatim (see Notes).

```text
NAME
    gcloud alpha cluster-director clusters ssh - SSH into instances of a
        Cluster Director cluster

SYNOPSIS
    gcloud alpha cluster-director clusters ssh (CLUSTER : --location=LOCATION)
        --command=COMMAND
        --managed-instance-groups=[MANAGED_INSTANCE_GROUP,...]
        [--batch-size=BATCH_SIZE; default="all"] [--container=CONTAINER]
        [--dry-run] [--endpoint-mode=ENDPOINT_MODE]
        [--force-key-file-overwrite] [--output-directory=OUTPUT_DIRECTORY]
        [--plain] [--ssh-flag=SSH_FLAG] [--ssh-key-file=SSH_KEY_FILE]
        [--strict-host-key-checking=STRICT_HOST_KEY_CHECKING] [--user=USER]
        [--internal-ip | --tunnel-through-iap]
        [--ssh-key-expiration=SSH_KEY_EXPIRATION
          | --ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER] [GCLOUD_WIDE_FLAG ...]

EXAMPLES
    To run an SSH command concurrently on all active instances in Managed
    Instance Group mig1 of cluster CLUSTER_ID in location us-central1-a, run:

        $ gcloud alpha cluster-director clusters ssh CLUSTER_ID \
            --location=us-central1-a --managed-instance-groups=mig1 \
            --command="hostname" \
            --project=PROJECT_ID

    To run an SSH command on all active instances across multiple Managed
    Instance Groups mig1 and mig2 in batches of 4 concurrent connections, run:

        $ gcloud alpha cluster-director clusters ssh CLUSTER_ID \
            --location=us-central1-a --managed-instance-groups=mig1,mig2 \
            --command="uptime" --batch-size=4 \
            --project=PROJECT_ID
```

### gcloud alpha cluster-director clusters update

```text
NAME
    gcloud alpha cluster-director clusters update - updates a Cluster Director
        resource

SYNOPSIS
    gcloud alpha cluster-director clusters update
        (CLUSTER : --location=LOCATION)
        (--add-filestore-instances=[id=ID],[name=NAME]
          --add-flex-start-instances=[id=ID],[machineType=MACHINETYPE],
          [maxDuration=MAXDURATION],[networkTags=NETWORKTAGS],[zone=ZONE]
          --add-labels=[ADD_LABELS,...]
          --add-lustre-instances=[id=ID],[name=NAME]
          --add-new-filestore-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],[fileshare=FILESHARE],
          [id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]
          --add-new-lustre-instances=[capacityGb=CAPACITYGB],
          [description=DESCRIPTION],
          [dynamicTierOptionsMode=DYNAMICTIEROPTIONSMODE],
          [filesystem=FILESYSTEM],[id=ID],
          [name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]
          --add-new-storage-buckets=[enableAutoclass=ENABLEAUTOCLASS],
          [enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS],
          [terminalStorageClass=TERMINALSTORAGECLASS]
          --add-nfs=[id=ID],[mountOptions=MOUNTOPTIONS],
          [remoteMount=REMOTEMOUNT],[serverIpAddress=SERVERIPADDRESS]
          --add-on-demand-instances=[id=ID],
          [machineType=MACHINETYPE],[networkTags=NETWORKTAGS],[zone=ZONE]
          --add-reserved-instances=[id=ID],[networkTags=NETWORKTAGS],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          --add-spot-instances=[id=ID],[machineType=MACHINETYPE],
          [networkTags=NETWORKTAGS],
          [terminationAction=TERMINATIONACTION],[zone=ZONE]
          --add-storage-buckets=[id=ID],[name=NAME] --description=DESCRIPTION
          --remove-filestore-instances=[REMOVE_FILESTORE_INSTANCES,...]
          --remove-flex-start-instances=[REMOVE_FLEX_START_INSTANCES,...]
          --remove-labels=[REMOVE_LABELS,...]
          --remove-lustre-instances=[REMOVE_LUSTRE_INSTANCES,...]
          --remove-nfs=[REMOVE_NFS,...]
          --remove-on-demand-instances=[REMOVE_ON_DEMAND_INSTANCES,...]
          --remove-reserved-instances=[REMOVE_RESERVED_INSTANCES,...]
          --remove-spot-instances=[REMOVE_SPOT_INSTANCES,...]
          --remove-storage-buckets=[REMOVE_STORAGE_BUCKETS,...]
          --add-existing-instances=[id=ID],
          [instanceGroupManager=INSTANCEGROUPMANAGER],[labels=LABELS],
          [project=PROJECT],
          [regionInstanceGroupManager=REGIONINSTANCEGROUPMANAGER],
          [reservation=RESERVATION],[reservationBlock=RESERVATIONBLOCK],
          [reservationSubBlock=RESERVATIONSUBBLOCK]
          --remove-existing-instances=[REMOVE_EXISTING_INSTANCES,...]
          | --add-managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [additionalDisks=ADDITIONALDISKS],[bootDisk=BOOTDISK],
          [computeId=COMPUTEID],[enableOsLogin=ENABLEOSLOGIN],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [metadata=METADATA],[serviceAccount=SERVICEACCOUNT],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          --remove-managed-instance-groups=[REMOVE_MANAGED_INSTANCE_GROUPS,...]
          --update-managed-instance-groups=[acceleratorTopology=ACCELERATORTOPOLOGY],
          [bootDisk=BOOTDISK],[computeId=COMPUTEID],
          [enableOsLogin=ENABLEOSLOGIN],[enablePublicIps=ENABLEPUBLICIPS],
          [id=ID],[labels=LABELS],[metadata=METADATA],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [storageConfigs=STORAGECONFIGS],[targetSize=TARGETSIZE]
          | --add-slurm-epilog-scripts=[ADD_SLURM_EPILOG_SCRIPTS,...]
          --add-slurm-node-sets=[bootDisk=BOOTDISK],[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[config=CONFIG],
          [container-resource-labels=CONTAINER-RESOURCE-LABELS],
          [container-startup-script=CONTAINER-STARTUP-SCRIPT],
          [containerNodePool=CONTAINERNODEPOOL],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [staticNodeCount=STATICNODECOUNT],
          [storageConfigs=STORAGECONFIGS],[type=TYPE]
          --add-slurm-partitions=[config=CONFIG],
          [id=ID],[nodeSetIds=NODESETIDS]
          --add-slurm-prolog-scripts=[ADD_SLURM_PROLOG_SCRIPTS,...]
          --add-slurm-task-epilog-scripts=[ADD_SLURM_TASK_EPILOG_SCRIPTS,...]
          --add-slurm-task-prolog-scripts=[ADD_SLURM_TASK_PROLOG_SCRIPTS,...]
          --controller-version=CONTROLLER_VERSION
          --no-enable-slurm-health-check
          --remove-slurm-epilog-scripts=[REMOVE_SLURM_EPILOG_SCRIPTS,...]
          --remove-slurm-node-sets=[REMOVE_SLURM_NODE_SETS,...]
          --remove-slurm-partitions=[REMOVE_SLURM_PARTITIONS,...]
          --remove-slurm-prolog-scripts=[REMOVE_SLURM_PROLOG_SCRIPTS,...]
          --remove-slurm-task-epilog-scripts=[REMOVE_SLURM_TASK_EPILOG_SCRIPTS,
          ...]
          --remove-slurm-task-prolog-scripts=[REMOVE_SLURM_TASK_PROLOG_SCRIPTS,
          ...] --slurm-default-partition=SLURM_DEFAULT_PARTITION
          --update-slurm-config=[SLURM_CONFIG,...]
          --update-slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],
          [serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT]
          --update-slurm-node-sets=[bootDisk=BOOTDISK],[computeId=COMPUTEID],
          [computeInstance=COMPUTEINSTANCE],[config=CONFIG],
          [container-resource-labels=CONTAINER-RESOURCE-LABELS],
          [container-startup-script=CONTAINER-STARTUP-SCRIPT],
          [containerNodePool=CONTAINERNODEPOOL],
          [enablePublicIps=ENABLEPUBLICIPS],[id=ID],[labels=LABELS],
          [maxDynamicNodeCount=MAXDYNAMICNODECOUNT],
          [resourcePolicyConfig=RESOURCEPOLICYCONFIG],
          [startupScript=STARTUPSCRIPT],
          [startupScriptTimeout=STARTUPSCRIPTTIMEOUT],
          [staticNodeCount=STATICNODECOUNT],
          [storageConfigs=STORAGECONFIGS],[type=TYPE]
          --update-slurm-partitions=[config=CONFIG],
          [id=ID],[nodeSetIds=NODESETIDS]) [--async] [GCLOUD_WIDE_FLAG ...]
```

## Options / Props

| Command | Argument | Help section | Description |
| --- | --- | --- | --- |
| `gcloud cluster-director clusters update` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud cluster-director clusters update` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the cluster resource. |
| `gcloud cluster-director clusters update` | `--add-filestore-instances=[id=ID],[name=NAME]` | REQUIRED FLAGS | Reference of existing filestore instance. |
| `gcloud cluster-director clusters update` | `--add-flex-start-instances=[id=ID],[machineType=MACHINETYPE],[maxDuration=MAXDURATION],[zone=ZONE]` | REQUIRED FLAGS | Parameters to define cluster Flex Start instances. |
| `gcloud cluster-director clusters update` | `--add-labels=[ADD_LABELS,...]` | REQUIRED FLAGS | Cluster labels as key value pairs. |
| `gcloud cluster-director clusters update` | `--add-lustre-instances=[id=ID],[name=NAME]` | REQUIRED FLAGS | Reference of existing Lustre instance. |
| `gcloud cluster-director clusters update` | `--add-new-filestore-instances=[capacityGb=CAPACITYGB],[description=DESCRIPTION],[fileshare=FILESHARE],[id=ID],[name=NAME],[protocol=PROTOCOL],[tier=TIER]` | REQUIRED FLAGS | Parameters to create a filestore instance. |
| `gcloud cluster-director clusters update` | `--add-new-lustre-instances=[capacityGb=CAPACITYGB],[description=DESCRIPTION],[filesystem=FILESYSTEM],[id=ID],[name=NAME],[perUnitStorageThroughput=PERUNITSTORAGETHROUGHPUT]` | REQUIRED FLAGS | Parameters to create a Lustre instance. |
| `gcloud cluster-director clusters update` | `--add-new-storage-buckets=[enableAutoclass=ENABLEAUTOCLASS],[enableHNS=ENABLEHNS],[id=ID],[name=NAME],[storageClass=STORAGECLASS]` | REQUIRED FLAGS | Parameters to create a Google Cloud Storage bucket. |
| `gcloud cluster-director clusters update` | `--add-on-demand-instances=[id=ID],[machineType=MACHINETYPE],[zone=ZONE]` | REQUIRED FLAGS | Parameters to define cluster on demand instances. |
| `gcloud cluster-director clusters update` | `--add-reserved-instances=[id=ID],[reservation=RESERVATION]` | REQUIRED FLAGS | Parameters to define cluster reserved instances. |
| `gcloud cluster-director clusters update` | `--add-spot-instances=[id=ID],[machineType=MACHINETYPE],[terminationAction=TERMINATIONACTION],[zone=ZONE]` | REQUIRED FLAGS | Parameters to define cluster spot instances. |
| `gcloud cluster-director clusters update` | `--add-storage-buckets=[id=ID],[name=NAME]` | REQUIRED FLAGS | Reference of existing Google Cloud Storage bucket. |
| `gcloud cluster-director clusters update` | `--description=DESCRIPTION` | REQUIRED FLAGS | Description of the cluster. |
| `gcloud cluster-director clusters update` | `--remove-filestore-instances=[REMOVE_FILESTORE_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove filestore instance config by filestore name. |
| `gcloud cluster-director clusters update` | `--remove-flex-start-instances=[REMOVE_FLEX_START_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove Flex Start instance config by compute id. |
| `gcloud cluster-director clusters update` | `--remove-labels=[REMOVE_LABELS,...]` | REQUIRED FLAGS | Parameters to remove cluster label by key. |
| `gcloud cluster-director clusters update` | `--remove-lustre-instances=[REMOVE_LUSTRE_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove lustre instance config by lustre name. |
| `gcloud cluster-director clusters update` | `--remove-on-demand-instances=[REMOVE_ON_DEMAND_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove on demand instances config by compute id. |
| `gcloud cluster-director clusters update` | `--remove-reserved-instances=[REMOVE_RESERVED_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove reserved instance config by compute id. |
| `gcloud cluster-director clusters update` | `--remove-spot-instances=[REMOVE_SPOT_INSTANCES,...]` | REQUIRED FLAGS | Parameters to remove spot instance config by compute id. |
| `gcloud cluster-director clusters update` | `--remove-storage-buckets=[REMOVE_STORAGE_BUCKETS,...]` | REQUIRED FLAGS | Parameters to remove Google Cloud Storage bucket by bucket name. |
| `gcloud cluster-director clusters update` | `--add-slurm-epilog-scripts=[ADD_SLURM_EPILOG_SCRIPTS,...]` | REQUIRED FLAGS | Slurm epilog bash scripts. |
| `gcloud cluster-director clusters update` | `--add-slurm-node-sets=[computeId=COMPUTEID],[computeInstance=COMPUTEINSTANCE],[id=ID],[maxDynamicNodeCount=MAXDYNAMICNODECOUNT],[serviceAccount=SERVICEACCOUNT],[staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]` | REQUIRED FLAGS | Parameters to define slurm cluster nodeset config. |
| `gcloud cluster-director clusters update` | `--add-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]` | REQUIRED FLAGS | Parameters to define slurm cluster partitions. |
| `gcloud cluster-director clusters update` | `--add-slurm-prolog-scripts=[ADD_SLURM_PROLOG_SCRIPTS,...]` | REQUIRED FLAGS | Slurm prolog bash scripts. |
| `gcloud cluster-director clusters update` | `--remove-slurm-epilog-scripts=[REMOVE_SLURM_EPILOG_SCRIPTS,...]` | REQUIRED FLAGS | Scripts to remove from Slurm epilog bash scripts. |
| `gcloud cluster-director clusters update` | `--remove-slurm-node-sets=[REMOVE_SLURM_NODE_SETS,...]` | REQUIRED FLAGS | Parameters to remove slurm nodeset config by nodeset id. |
| `gcloud cluster-director clusters update` | `--remove-slurm-partitions=[REMOVE_SLURM_PARTITIONS,...]` | REQUIRED FLAGS | Parameters to remove slurm partition config by partition id. |
| `gcloud cluster-director clusters update` | `--remove-slurm-prolog-scripts=[REMOVE_SLURM_PROLOG_SCRIPTS,...]` | REQUIRED FLAGS | Scripts to remove from Slurm prolog bash scripts. |
| `gcloud cluster-director clusters update` | `--slurm-default-partition=SLURM_DEFAULT_PARTITION` | REQUIRED FLAGS | Parameters to define slurm cluster default partition. |
| `gcloud cluster-director clusters update` | `--update-slurm-login-node=[bootDisk=BOOTDISK],[count=COUNT],[serviceAccount=SERVICEACCOUNT],[startupScript=STARTUPSCRIPT]` | REQUIRED FLAGS | Parameters to update slurm cluster login node. |
| `gcloud cluster-director clusters update` | `--update-slurm-node-sets=[computeId=COMPUTEID],[computeInstance=COMPUTEINSTANCE],[id=ID],[maxDynamicNodeCount=MAXDYNAMICNODECOUNT],[staticNodeCount=STATICNODECOUNT],[storageConfigs=STORAGECONFIGS]` | REQUIRED FLAGS | Parameters to define and update slurm cluster nodeset config. |
| `gcloud cluster-director clusters update` | `--update-slurm-partitions=[id=ID],[nodeSetIds=NODESETIDS]` | REQUIRED FLAGS | Parameters to define and update slurm cluster partition config. |
| `gcloud cluster-director clusters update` | `--async` | OPTIONAL FLAGS | Return immediately, without waiting for the operation in progress to complete. |
| `gcloud alpha cluster-director clusters ssh` | `CLUSTER` | POSITIONAL ARGUMENTS | ID of the cluster or fully qualified identifier for the cluster. |
| `gcloud alpha cluster-director clusters ssh` | `--location=LOCATION` | POSITIONAL ARGUMENTS | Location ID of the cluster resource. |
| `gcloud alpha cluster-director clusters ssh` | `--command=COMMAND` | REQUIRED FLAGS | Command to run concurrently on all instances in the specified Instance Group (unless --batch-size is specified). |
| `gcloud alpha cluster-director clusters ssh` | `--managed-instance-groups=[MANAGED_INSTANCE_GROUP,...]` | REQUIRED FLAGS | Comma-separated list of Compute Engine Managed Instance Group IDs or resource names to run the SSH command on. |
| `gcloud alpha cluster-director clusters ssh` | `--batch-size=BATCH_SIZE` | OPTIONAL FLAGS | Batch size for simultaneous command execution on the client's side. Default: "all". |
| `gcloud alpha cluster-director clusters ssh` | `--container=CONTAINER` | OPTIONAL FLAGS | The name or ID of a container inside of the virtual machine instance to connect to. |
| `gcloud alpha cluster-director clusters ssh` | `--dry-run` | OPTIONAL FLAGS | Print the equivalent scp/ssh command that would be run to stdout, instead of executing it. |
| `gcloud alpha cluster-director clusters ssh` | `--endpoint-mode=ENDPOINT_MODE` | OPTIONAL FLAGS | Specifies endpoint mode for a given command. |
| `gcloud alpha cluster-director clusters ssh` | `--force-key-file-overwrite` | OPTIONAL FLAGS | If set, regenerates and overwrites the files associated with a broken SSH key without asking for confirmation in both interactive and non-interactive environments. |
| `gcloud alpha cluster-director clusters ssh` | `--output-directory=OUTPUT_DIRECTORY` | OPTIONAL FLAGS | Path to the directory to output the logs of the commands. |
| `gcloud alpha cluster-director clusters ssh` | `--plain` | OPTIONAL FLAGS | Suppress the automatic addition of ssh(1)/scp(1) flags. |
| `gcloud alpha cluster-director clusters ssh` | `--ssh-flag=SSH_FLAG` | OPTIONAL FLAGS | Additional flags to be passed to ssh(1). |
| `gcloud alpha cluster-director clusters ssh` | `--ssh-key-file=SSH_KEY_FILE` | OPTIONAL FLAGS | The path to the SSH key file. |
| `gcloud alpha cluster-director clusters ssh` | `--strict-host-key-checking=STRICT_HOST_KEY_CHECKING` | OPTIONAL FLAGS | Override the default behavior of StrictHostKeyChecking for the connection. |
| `gcloud alpha cluster-director clusters ssh` | `--user=USER` | OPTIONAL FLAGS | Username with which to SSH into the instances. |
| `gcloud alpha cluster-director clusters ssh` | `--internal-ip` | OPTIONAL FLAGS | Connect to instances using their internal IP addresses rather than their external IP addresses. |
| `gcloud alpha cluster-director clusters ssh` | `--tunnel-through-iap` | OPTIONAL FLAGS | Tunnel the ssh connection through Cloud Identity-Aware Proxy for TCP forwarding. |
| `gcloud alpha cluster-director clusters ssh` | `--ssh-key-expiration=SSH_KEY_EXPIRATION` | OPTIONAL FLAGS | The time when the ssh key will be valid until, such as "2017-08-29T18:52:51.142Z." This is only valid if the instance is not using OS Login. |
| `gcloud alpha cluster-director clusters ssh` | `--ssh-key-expire-after=SSH_KEY_EXPIRE_AFTER` | OPTIONAL FLAGS | The maximum length of time an SSH key is valid for once created and installed, e.g. 2m for 2 minutes. |

## Notes

- The `## Options / Props` table lists the positional arguments and flags of each command as the `gcloud help` text of Google Cloud CLI 596.0.1 gives them: for GA commands, the help text above (`gcloud meta generate-help-docs`, retrieved 2026-12-23); for a command that has no GA version, `gcloud alpha|beta <command> --help` (retrieved 2026-12-23) of the track that carries the EXAMPLES on this page; each description is the first sentence of the help description (as adapted where the help text is marked Adapted), with "Default: ..." moved from `; default=` in the argument heading and, in parentheses, notes from the Corrected lines or a Note in the help. The table does not show which flags are required or mutually exclusive: follow the SYNOPSIS and the group conditions in the help text above (a flag in REQUIRED FLAGS is required only as they say). Defaults, choices and the rest of each description are in the help text above, or in `gcloud alpha|beta <command> --help` for alpha and beta commands.
- Corrected from the official docs (examples of commands other than read-only ones such as `describe` and `list`): the `ssh` / `update` examples in `gcloud help` name a project with a valid-looking project ID (such as `my-project`) or leave it to the `core/project` property, so a copied command could act on a same-named resource in a project you can access; the examples here use `--project=PROJECT_ID`. Replace it and the resource IDs in the example with your values, and check the target first with the `describe` command of the same group where it exists, with the same project, location and ID as the change. Existing resources that the examples name with fixed numeric IDs (such as `123`) or fixed names (such as `my-policy`; a name that the example creates is left as it is) are written as placeholders (`CLUSTER_ID`), also in their descriptions.
- Corrected from the official docs: `gcloud help` wraps some example lines inside an argument, with a trailing backslash right after a character such as `/`, `,` or `=` and the rest of the argument indented on the next line. A shell removes the backslash and the line break but keeps that indentation, which splits the argument in two (inside single quotes, the backslash and the line break stay in the value), so this page joins those lines and wraps only between arguments (Adapted).
- Adapted from the official docs: where `gcloud help` wraps an example inside a value or leaves `$VARIABLE` placeholders unquoted, a runnable form with the lines joined and the variables quoted follows the help text.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the partition examples write the key as `nodesetIds`, while the SYNOPSIS, the Shorthand Example and the JSON Example of the partition flags use `nodeSetIds`; the runnable form uses `nodeSetIds`.
- Corrected from the official docs (runnable form only; the help text above differs only where marked Adapted): the update example passes `--add-new-lustre-instances=lustre=...`, a key the flag does not define (`[capacityGb=...],[description=...],[filesystem=...],[id=ID],[name=NAME],[perUnitStorageThroughput=...]`, "Required fields: + id + name + capacityGb + filesystem"), and passes only a name to `--add-lustre-instances` (`[id=ID],[name=NAME]`); the runnable form uses `id=lustre1,name=...` and `id=lustre0,name=...`.
- The EXAMPLES of alpha / beta commands that have no GA version (under the beta command when it exists, otherwise under the alpha command) are verbatim from `gcloud alpha|beta <command> --help` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23), except the examples marked Adapted (see the Corrected lines above).
- Text taken verbatim (except the examples marked Adapted (see the Corrected lines above)) from `gcloud meta generate-help-docs` of Google Cloud CLI 596.0.1 (retrieved 2026-12-23): the NAME and SYNOPSIS of every command and the full help text of GA commands; the EXAMPLES of alpha / beta commands that have no GA version come from their `--help` (see the EXAMPLES line). Release tracks on this page: alpha, beta, ga.
- Examples are verbatim from `gcloud help`, except the examples marked Adapted (see the Corrected lines above). Some wrap a long value with a trailing backslash and indentation (join the lines when running them), and some omit positional arguments that the SYNOPSIS requires; follow the SYNOPSIS.
- GCLOUD_WIDE_FLAG stands for the global flags (`--help`, `--project`, `--format`, `--quiet`, `--verbosity`, ...); see the gcloud-wide flags in the `gcp-cli` skill.
- Source: https://docs.cloud.google.com/sdk/gcloud/reference/cluster-director/clusters (CC BY 4.0, code samples Apache 2.0; https://developers.google.com/site-policies)

## Related

- [README.md](./README.md)
