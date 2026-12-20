---
source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html
---

# Amazon Polly IAM actions, resources and condition keys (`polly`)

## Signature / Usage

Use `polly:<Action>` in the `Action` element of an IAM policy. The tables below list the actions, resource types, condition keys and API operations of `polly` from the Service Authorization Reference.

Snippet taken from https://docs.aws.amazon.com/polly/latest/dg/security_iam_id-based-policy-examples.html (lines 298-308 of its Markdown twin https://docs.aws.amazon.com/polly/latest/dg/security_iam_id-based-policy-examples.md, retrieved 2026-12-01, verbatim: a policy example from the service's own documentation):

```json
{
  "Version":"2012-10-17",
  "Statement": [{
      "Sid": "AllowDeleteLexicon",
      "Effect": "Allow",
      "Action": [
         "polly:DeleteLexicon"],
      "Resource": "*"
      }
   ]
}
```

## Options / Props

### Actions

| Action | Description | Access level | Resource types (*required) | Condition keys |
|---|---|---|---|---|
| `polly:CreateVoice` | Grants permission to create a custom voice from your recordings | Write | voice\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `polly:DeleteLexicon` | Grants permission to delete the specified pronunciation lexicon stored in an AWS Region | Write | lexicon\* | `aws:ResourceTag/${TagKey}` |
| `polly:DeleteVoice` | Grants permission to delete a custom voice | Write | voice\* | `aws:ResourceTag/${TagKey}` |
| `polly:DescribeVoices` | Grants permission to describe the list of voices that are available for use when requesting speech synthesis | List | not listed | not listed |
| `polly:GetLexicon` | Grants permission to retrieve the content of the specified pronunciation lexicon stored in an AWS Region | Read | lexicon\* | `aws:ResourceTag/${TagKey}` |
| `polly:GetSpeechSynthesisTask` | Grants permission to get information about specific speech synthesis task | Read | not listed | not listed |
| `polly:GetVoice` | Grants permission to get information about a custom voice | Read | voice\* | `aws:ResourceTag/${TagKey}` |
| `polly:ListLexicons` | Grants permission to list the pronunciation lexicons stored in an AWS Region | List | not listed | not listed |
| `polly:ListSpeechSynthesisTasks` | Grants permission to list requested speech synthesis tasks | List | not listed | not listed |
| `polly:ListTagsForResource` | Grants permission to list the tags of a resource | Read | lexicon\*, voice\* | `aws:ResourceTag/${TagKey}` |
| `polly:PutLexicon` | Grants permission to store a pronunciation lexicon in an AWS Region | Write | lexicon\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `polly:StartSpeechSynthesisStream` | Grants permission to perform synthesis with bidirectional streaming | Read | lexicon, voice | `aws:ResourceTag/${TagKey}` |
| `polly:StartSpeechSynthesisTask` | Grants permission to synthesize long inputs to the provided S3 location | Write | lexicon, voice | `aws:ResourceTag/${TagKey}` |
| `polly:SynthesizeSpeech` | Grants permission to synthesize speech | Read | lexicon, voice | `aws:ResourceTag/${TagKey}` |
| `polly:TagResource` | Grants permission to add tags to a resource | Tagging, Write | lexicon\*, voice\* | `aws:RequestTag/${TagKey}`, `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |
| `polly:UntagResource` | Grants permission to remove tags from a resource | Tagging, Write | lexicon\*, voice\* | `aws:ResourceTag/${TagKey}`, `aws:TagKeys` |

### Resource types

| Resource type | ARN | Condition keys |
|---|---|---|
| `lexicon` | `arn:${Partition}:polly:${Region}:${Account}:lexicon/${LexiconName}` | `aws:ResourceTag/${TagKey}` |
| `voice` | `arn:${Partition}:polly:${Region}:${Account}:voice/${VoiceId}` | `aws:ResourceTag/${TagKey}` |

### Condition keys

| Condition key | Description | Type |
|---|---|---|
| `aws:RequestTag/${TagKey}` | Filters access by a tag's key and value in a request | String |
| `aws:ResourceTag/${TagKey}` | Filters access by the tag key-value pairs attached to the resource | String |
| `aws:TagKeys` | Filters access by the tag keys in a request | ArrayOfString |

### API operations and the actions they authorize

| Operation | SDK client | IAM actions |
|---|---|---|
| `CreateVoice` | not listed | `polly:CreateVoice`, `polly:TagResource` |
| `DeleteLexicon` | not listed | `polly:DeleteLexicon` |
| `DeleteVoice` | not listed | `polly:DeleteVoice` |
| `DescribeVoices` | not listed | `polly:DescribeVoices` |
| `GetLexicon` | not listed | `polly:GetLexicon` |
| `GetSpeechSynthesisTask` | not listed | `polly:GetSpeechSynthesisTask` |
| `GetVoice` | not listed | `polly:GetVoice` |
| `ListLexicons` | not listed | `polly:ListLexicons` |
| `ListSpeechSynthesisTasks` | not listed | `polly:ListSpeechSynthesisTasks` |
| `ListTagsForResource` | not listed | `polly:ListTagsForResource` |
| `PutLexicon` | not listed | `polly:PutLexicon`, `polly:TagResource` |
| `StartSpeechSynthesisStream` | not listed | `polly:StartSpeechSynthesisStream` |
| `StartSpeechSynthesisTask` | not listed | `polly:StartSpeechSynthesisTask` |
| `SynthesizeSpeech` | not listed | `polly:SynthesizeSpeech` |
| `TagResource` | not listed | `polly:TagResource` |
| `UntagResource` | not listed | `polly:UntagResource` |

## Notes

- Source: https://docs.aws.amazon.com/service-authorization/latest/reference/list_polly.html (Service Authorization Reference, retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/service-authorization/latest/reference/full.md; CC BY-SA 4.0). All names, descriptions, access levels, ARN formats, condition-key types and the operation-to-action mapping are as written there. "not listed" means the documentation has no value.
- Source: https://docs.aws.amazon.com/polly/latest/dg/security_iam_id-based-policy-examples.html (retrieved 2026-12-01 as the Markdown twin https://docs.aws.amazon.com/polly/latest/dg/security_iam_id-based-policy-examples.md). The policy example in Signature / Usage is copied from this page of the service's own documentation (code in the AWS documentation: MIT-0).
- Not published: none. The Service Authorization Reference JSON (used only for a local cross-check, not published) lists nothing for this prefix that the documentation page lacks.

## Related

- [README](README.md)
