#!/usr/bin/env python3
"""#1758 の Codex P0 6 件をピン留めした Smithy モデルで確かめる（2026-12-03、読むだけ）。
使い方: python3 -I cfn_1758_verify.py <cloudformation-2010-05-15.json>"""
import json, re, sys
m = json.load(open(sys.argv[1], encoding="utf-8"))["shapes"]
P = "com.amazonaws.cloudformation#"


def doc(s, mem=None):
    sh = m[P + s]
    t = (sh["members"][mem] if mem else sh).get("traits", {}).get("smithy.api#documentation", "")
    return re.sub(r"\s+", " ", t)


def members(s):
    return sorted(m[P + s].get("members", {}))


def enum(s):
    sh = m[P + s]
    return sorted((k, v.get("traits", {}).get("smithy.api#enumValue")) for k, v in sh.get("members", {}).items())


print("1 CancelUpdateStackInput.StackName:", doc("CancelUpdateStackInput", "StackName")[:400])
print("  DescribeStacksInput.StackName starts:", doc("DescribeStacksInput", "StackName")[:200])
for s in ("CreateChangeSetInput", "CreateStackInput", "UpdateStackInput"):
    d = doc(s, "Capabilities")
    print("2", s, "has ResourceType:", "ResourceType" in members(s), "ResourceTypes:", "ResourceTypes" in members(s),
          "| doc names `ResourceType`:", "`ResourceType`" in d or "<code>ResourceType</code>" in d)
print("3 PermissionModels enum:", enum("PermissionModels"))
for s in ("CreateStackSetInput", "UpdateStackSetInput"):
    print("  ", s, "PermissionModel doc has SELF-MANAGED:", "SELF-MANAGED" in doc(s, "PermissionModel"))
print("4 GetGeneratedTemplate doc:", doc("GetGeneratedTemplate")[:400])
print("  GeneratedTemplateStatus enum:", enum("GeneratedTemplateStatus"))
print("5 GetGeneratedTemplateInput members:", members("GetGeneratedTemplateInput"), "Output:", members("GetGeneratedTemplateOutput"))
print("  Output.TemplateBody:", doc("GetGeneratedTemplateOutput", "TemplateBody"))
print("6 GetTemplateSummaryOutput.ResourceTypes:", doc("GetTemplateSummaryOutput", "ResourceTypes"))
