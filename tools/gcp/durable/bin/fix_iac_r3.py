import sys
H = sys.argv[1]


def ed(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:90])
        s = s.replace(a, b)
    open(p, 'w').write(s)


s1 = H + '/terraform-basics-state-import/store-state.md'
ed(s1, [
    ("| `storage.objects.update` |\n\n## Notes",
     "| `storage.objects.update` |\n| `storage.buckets.get` (added; see Notes) |\n| `storage.buckets.update` (added; see Notes) |\n| `storage.buckets.delete` (added; see Notes) |\n\n## Notes"),
    ("- Source inconsistency: the source labels `rm backend.tf`",
     "- Corrected from the official docs: the source's custom role lists `storage.buckets.create` and `storage.buckets.list` but no other bucket permission. This page manages the bucket itself with Terraform: reading it back, changing it (`force_destroy = true` in the clean-up) and `terraform destroy` call the JSON API methods `buckets.get`, `buckets.update` / `buckets.patch` and `buckets.delete`, which need `storage.buckets.get`, `storage.buckets.update` and `storage.buckets.delete` (https://docs.cloud.google.com/storage/docs/access-control/iam-json, retrieved 2026-11-19). The three rows are added for that reason.\n- Source inconsistency: the source labels `rm backend.tf`"),
])

c = H + '/terraform-policy-validation/create-terraform-constraints.md'
ed(c, [
    ("the directory the test below reads (`data.test.fixtures` + the test file name + `resource_changes`). Use non-sensitive data",
     "the directory the test below reads (`data.test.fixtures` + the test file name + `resource_changes`). The file holds the value of the plan's `resource_changes` key (the array of resource changes), not the whole plan JSON, so that `resource_changes[_]` in the test is one resource change. Use non-sensitive data"),
])
s = open(c).read()
old = [l for l in s.split('\n') if l.startswith('- Corrected from the official docs: the source puts sample data in `validator/test/fixtures/<constraint filename>')]
assert len(old) == 1
s = s.replace(old[0], old[0] + " The page also says that `data.json` holds only the `resource_changes` array: the source's sample data is a whole plan JSON object, which, stored as is, would make `data.test.fixtures[...].resource_changes` the plan object and `resource_changes[_]` iterate over `format_version`, `terraform_version` and the array instead of individual resource changes.")
open(c, 'w').write(s)
print('ok')
