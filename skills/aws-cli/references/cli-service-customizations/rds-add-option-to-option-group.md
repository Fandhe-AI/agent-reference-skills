---
source: https://docs.aws.amazon.com/cli/latest/reference/rds/add-option-to-option-group.html
---

# add-option-to-option-group

## Signature / Usage

### Description

Modifies an existing option group.

See also: [AWS API Documentation](https://docs.aws.amazon.com/goto/WebAPI/rds-2014-10-31/ModifyOptionGroup)

### Synopsis

```
  add-option-to-option-group
--option-group-name <value>
[--apply-immediately | --no-apply-immediately]
[--options <value>]
[--cli-input-json | --cli-input-yaml]
[--generate-cli-skeleton <value>]
[--debug]
[--endpoint-url <value>]
[--no-verify-ssl]
[--no-paginate]
[--output <value>]
[--query <value>]
[--profile <value>]
[--region <value>]
[--version <value>]
[--color <value>]
[--no-sign-request]
[--ca-bundle <value>]
[--cli-read-timeout <value>]
[--cli-connect-timeout <value>]
[--cli-binary-format <value>]
[--no-cli-pager]
[--cli-auto-prompt]
[--no-cli-auto-prompt]
[--cli-error-format <value>]
[--help]
```

### Options

`--option-group-name` (string) [required]

> The name of the option group to be modified.

> Permanent options, such as the TDE option for Oracle Advanced Security TDE, can’t be removed from an option group, and that option group can’t be removed from a DB instance once it is associated with a DB instance

`--apply-immediately` | `--no-apply-immediately` (boolean)

> Specifies whether to apply the change immediately or during the next maintenance window for each instance associated with the option group.

`--options` (list)

> Options in this list are added to the option group or, if already present, the specified configuration is used to update the existing configuration.

> (structure)

> > A list of all available options for an option group.

> > OptionName -> (string) [required]

> > > The configuration of options to include in a group.

> > Port -> (integer)

> > > The optional port for the option.

> > OptionVersion -> (string)

> > > The version for the option.

> > DBSecurityGroupMemberships -> (list)

> > > A list of DB security groups used for this option.

> > > (string)

> > VpcSecurityGroupMemberships -> (list)

> > > A list of VPC security group names used for this option.

> > > (string)

> > OptionSettings -> (list)

> > > The option settings to include in an option group.

> > > (structure)

> > > > Option settings are the actual settings being applied or configured for that option. It is used when you modify an option group or describe option groups. For example, the NATIVE_NETWORK_ENCRYPTION option has a setting called SQLNET.ENCRYPTION_SERVER that can have several different values.

> > > > Name -> (string)

> > > > > The name of the option that has settings that you can set.

> > > > Value -> (string)

> > > > > The current value of the option setting.

> > > > DefaultValue -> (string)

> > > > > The default value of the option setting.

> > > > Description -> (string)

> > > > > The description of the option setting.

> > > > ApplyType -> (string)

> > > > > The DB engine specific parameter type.

> > > > DataType -> (string)

> > > > > The data type of the option setting.

> > > > AllowedValues -> (string)

> > > > > The allowed values of the option setting.

> > > > IsModifiable -> (boolean)

> > > > > Indicates whether the option setting can be modified from the default.

> > > > IsCollection -> (boolean)

> > > > > Indicates whether the option setting is part of a collection.

Shorthand Syntax:

```
OptionName=string,Port=integer,OptionVersion=string,DBSecurityGroupMemberships=string,string,VpcSecurityGroupMemberships=string,string,OptionSettings=[{Name=string,Value=string,DefaultValue=string,Description=string,ApplyType=string,DataType=string,AllowedValues=string,IsModifiable=boolean,IsCollection=boolean},{Name=string,Value=string,DefaultValue=string,Description=string,ApplyType=string,DataType=string,AllowedValues=string,IsModifiable=boolean,IsCollection=boolean}] ...
```

JSON Syntax:

```json
[
  {
    "OptionName": "string",
    "Port": integer,
    "OptionVersion": "string",
    "DBSecurityGroupMemberships": ["string", ...],
    "VpcSecurityGroupMemberships": ["string", ...],
    "OptionSettings": [
      {
        "Name": "string",
        "Value": "string",
        "DefaultValue": "string",
        "Description": "string",
        "ApplyType": "string",
        "DataType": "string",
        "AllowedValues": "string",
        "IsModifiable": true|false,
        "IsCollection": true|false
      }
      ...
    ]
  }
  ...
]
```

### Examples

**To add an option to an option group**

The following `add-option-to-option-group` example adds an option to the specified option group.

```bash
aws rds add-option-to-option-group \
    --option-group-name myoptiongroup \
    --options OptionName=OEM,Port=5500,DBSecurityGroupMemberships=default \
    --apply-immediately
```

Output:

```json
{
    "OptionGroup": {
        "OptionGroupName": "myoptiongroup",
        "OptionGroupDescription": "Test Option Group",
        "EngineName": "oracle-ee",
        "MajorEngineVersion": "12.1",
        "Options": [
            {
                "OptionName": "Timezone",
                "OptionDescription": "Change time zone",
                "Persistent": true,
                "Permanent": false,
                "OptionSettings": [
                    {
                        "Name": "TIME_ZONE",
                        "Value": "Australia/Sydney",
                        "DefaultValue": "UTC",
                        "Description": "Specifies the timezone the user wants to change the system time to",
                        "ApplyType": "DYNAMIC",
                        "DataType": "STRING",
                        "AllowedValues": "Africa/Cairo,Africa/Casablanca,Africa/Harare,Africa/Lagos,Africa/Luanda,Africa/Monrovia,Africa/Nairobi,Africa/Tripoli,Africa/Windhoek,America/Araguaina,America/Argentina/Buenos_Aires,America/Asuncion,America/Bogota,America/Caracas,America/Chicago,America/Chihuahua,America/Cuiaba,America/Denver,America/Detroit,America/Fortaleza,America/Godthab,America/Guatemala,America/Halifax,America/Lima,America/Los_Angeles,America/Manaus,America/Matamoros,America/Mexico_City,America/Monterrey,America/Montevideo,America/New_York,America/Phoenix,America/Santiago,America/Sao_Paulo,America/Tijuana,America/Toronto,Asia/Amman,Asia/Ashgabat,Asia/Baghdad,Asia/Baku,Asia/Bangkok,Asia/Beirut,Asia/Calcutta,Asia/Damascus,Asia/Dhaka,Asia/Hong_Kong,Asia/Irkutsk,Asia/Jakarta,Asia/Jerusalem,Asia/Kabul,Asia/Karachi,Asia/Kathmandu,Asia/Kolkata,Asia/Krasnoyarsk,Asia/Magadan,Asia/Manila,Asia/Muscat,Asia/Novosibirsk,Asia/Rangoon,Asia/Riyadh,Asia/Seoul,Asia/Shanghai,Asia/Singapore,Asia/Taipei,Asia/Tehran,Asia/Tokyo,Asia/Ulaanbaatar,Asia/Vladivostok,Asia/Yakutsk,Asia/Yerevan,Atlantic/Azores,Atlantic/Cape_Verde,Australia/Adelaide,Australia/Brisbane,Australia/Darwin,Australia/Eucla,Australia/Hobart,Australia/Lord_Howe,Australia/Perth,Australia/Sydney,Brazil/DeNoronha,Brazil/East,Canada/Newfoundland,Canada/Saskatchewan,Etc/GMT-3,Europe/Amsterdam,Europe/Athens,Europe/Berlin,Europe/Dublin,Europe/Helsinki,Europe/Kaliningrad,Europe/London,Europe/Madrid,Europe/Moscow,Europe/Paris,Europe/Prague,Europe/Rome,Europe/Sarajevo,Pacific/Apia,Pacific/Auckland,Pacific/Chatham,Pacific/Fiji,Pacific/Guam,Pacific/Honolulu,Pacific/Kiritimati,Pacific/Marquesas,Pacific/Samoa,Pacific/Tongatapu,Pacific/Wake,US/Alaska,US/Central,US/East-Indiana,US/Eastern,US/Pacific,UTC",
                        "IsModifiable": true,
                        "IsCollection": false
                    }
                ],
                "DBSecurityGroupMemberships": [],
                "VpcSecurityGroupMemberships": []
            },
            {
                "OptionName": "OEM",
                "OptionDescription": "Oracle 12c EM Express",
                "Persistent": false,
                "Permanent": false,
                "Port": 5500,
                "OptionSettings": [],
                "DBSecurityGroupMemberships": [
                    {
                        "DBSecurityGroupName": "default",
                        "Status": "authorized"
                    }
                ],
                "VpcSecurityGroupMemberships": []
            }
        ],
        "AllowsVpcAndNonVpcInstanceMemberships": false,
        "OptionGroupArn": "arn:aws:rds:us-west-2:123456789012:og:myoptiongroup"
    }
}
```

For more information, see [Adding an Option to an Option Group](https://docs.aws.amazon.com/AmazonRDS/latest/UserGuide/USER_WorkingWithOptionGroups.html#USER_WorkingWithOptionGroups.AddOption) in the *Amazon RDS User Guide*.

### Output

OptionGroup -> (structure)

> OptionGroupName -> (string)

> > Specifies the name of the option group.

> OptionGroupDescription -> (string)

> > Provides a description of the option group.

> EngineName -> (string)

> > Indicates the name of the engine that this option group can be applied to.

> MajorEngineVersion -> (string)

> > Indicates the major engine version associated with this option group.

> Options -> (list)

> > Indicates what options are available in the option group.

> > (structure)

> > > The details of an option.

> > > OptionName -> (string)

> > > > The name of the option.

> > > OptionDescription -> (string)

> > > > The description of the option.

> > > Persistent -> (boolean)

> > > > Indicates whether this option is persistent.

> > > Permanent -> (boolean)

> > > > Indicates whether this option is permanent.

> > > Port -> (integer)

> > > > If required, the port configured for this option to use.

> > > OptionVersion -> (string)

> > > > The version of the option.

> > > OptionSettings -> (list)

> > > > The option settings for this option.

> > > > (structure)

> > > > > Option settings are the actual settings being applied or configured for that option. It is used when you modify an option group or describe option groups. For example, the NATIVE_NETWORK_ENCRYPTION option has a setting called SQLNET.ENCRYPTION_SERVER that can have several different values.

> > > > > Name -> (string)

> > > > > > The name of the option that has settings that you can set.

> > > > > Value -> (string)

> > > > > > The current value of the option setting.

> > > > > DefaultValue -> (string)

> > > > > > The default value of the option setting.

> > > > > Description -> (string)

> > > > > > The description of the option setting.

> > > > > ApplyType -> (string)

> > > > > > The DB engine specific parameter type.

> > > > > DataType -> (string)

> > > > > > The data type of the option setting.

> > > > > AllowedValues -> (string)

> > > > > > The allowed values of the option setting.

> > > > > IsModifiable -> (boolean)

> > > > > > Indicates whether the option setting can be modified from the default.

> > > > > IsCollection -> (boolean)

> > > > > > Indicates whether the option setting is part of a collection.

> > > DBSecurityGroupMemberships -> (list)

> > > > If the option requires access to a port, then this DB security group allows access to the port.

> > > > (structure)

> > > > > This data type is used as a response element in the following actions:

> > > > > - `ModifyDBInstance`
> > > > > - `RebootDBInstance`
> > > > > - `RestoreDBInstanceFromDBSnapshot`
> > > > > - `RestoreDBInstanceToPointInTime`

> > > > > DBSecurityGroupName -> (string)

> > > > > > The name of the DB security group.

> > > > > Status -> (string)

> > > > > > The status of the DB security group.

> > > VpcSecurityGroupMemberships -> (list)

> > > > If the option requires access to a port, then this VPC security group allows access to the port.

> > > > (structure)

> > > > > This data type is used as a response element for queries on VPC security group membership.

> > > > > VpcSecurityGroupId -> (string)

> > > > > > The name of the VPC security group.

> > > > > Status -> (string)

> > > > > > The membership status of the VPC security group.

> > > > > > Currently, the only valid status is `active` .

> AllowsVpcAndNonVpcInstanceMemberships -> (boolean)

> > Indicates whether this option group can be applied to both VPC and non-VPC instances. The value `true` indicates the option group can be applied to both VPC and non-VPC instances.

> VpcId -> (string)

> > If **AllowsVpcAndNonVpcInstanceMemberships** is `false` , this field is blank. If **AllowsVpcAndNonVpcInstanceMemberships** is `true` and this field is blank, then this option group can be applied to both VPC and non-VPC instances. If this field contains a value, then this option group can only be applied to instances that are in the VPC indicated by this field.

> OptionGroupArn -> (string)

> > Specifies the Amazon Resource Name (ARN) for the option group.

> SourceOptionGroup -> (string)

> > Specifies the name of the option group from which this option group is copied.

> SourceAccountId -> (string)

> > Specifies the Amazon Web Services account ID for the option group from which this option group is copied.

> CopyTimestamp -> (timestamp)

> > Indicates when the option group was copied.

> SourceRegion -> (string)

> > Specifies the Amazon Web Services Region for the option group from which this option group is copied.

## Notes

- Source: https://docs.aws.amazon.com/cli/latest/reference/rds/add-option-to-option-group.html (Markdown twin https://docs.aws.amazon.com/cli/latest/reference/rds/add-option-to-option-group.md; AWS CLI v2 command reference; retrieved 2026-12-02)
- The Global Options section and the shared note at the top of the Examples section, and the shared `--cli-input-json` / `--cli-input-yaml` / `--generate-cli-skeleton` options, are omitted because they are the same on every command page.
- The command's own options are kept verbatim under `### Options` in Signature / Usage because the source lists them as prose, not as a table.
- Caution: this command modifies the option group given by `--option-group-name` (ModifyOptionGroup); check the target before running it.

## Related

- [cli-service-customizations](./README.md)
- [rds-remove-option-from-option-group](./rds-remove-option-from-option-group.md)
