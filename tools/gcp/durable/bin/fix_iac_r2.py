import sys
H = sys.argv[1]


def ed(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:90])
        s = s.replace(a, b)
    open(p, 'w').write(s)


def note(p, anchor, lines):
    s = open(p).read()
    k = s.index(anchor)
    s = s[:k] + ''.join(l + '\n' for l in lines) + s[k:]
    open(p, 'w').write(s)


def note_before_related(p, lines):
    s = open(p).read()
    k = s.index('\n## Related')
    s = s[:k] + '\n' + '\n'.join(lines) + s[k:]
    open(p, 'w').write(s)


TP = H + '/terraform-best-practices-cicd/'
PV = H + '/terraform-policy-validation/'

# 1 + 5. CI/CD: checkout failure stops, relative cd into the clone
c = TP + 'configure-cicd-terraform-config-as-code.md'
ed(c, [
    ('      git checkout "$${branch}"\n', '      git checkout "$${branch}" || exit 1\n'),
    ("and only the full refs `refs/heads/dev` and `refs/heads/prod` select an environment directory (see Notes).",
     "only the full refs `refs/heads/dev` and `refs/heads/prod` select an environment directory, and a failed `git checkout` stops the build (see Notes)."),
    ("Adapted (not in the official docs): `cd ~/solutions-terraform-cloudbuild-gitops` is added so `git remote add` runs inside the clone.\n\n```bash\ncd ~/solutions-terraform-cloudbuild-gitops\n",
     "Adapted (not in the official docs): `cd solutions-terraform-cloudbuild-gitops || exit 1` is added so `git remote add` runs inside the clone that `git clone` created in the current directory.\n\n```bash\ncd solutions-terraform-cloudbuild-gitops || exit 1\n"),
    ("the page adds that `cd` before `git remote add`.",
     "the page adds `cd solutions-terraform-cloudbuild-gitops || exit 1` (relative to the directory where `git clone` ran) before `git remote add`."),
    ("other refs plan every environment and skip apply, as the source intends.",
     "other refs plan every environment and skip apply, as the source intends. The source's checkout step ends with `echo`, so a failed `git checkout` (for example a deleted branch) still succeeds and later steps run on the default branch of the clone; `|| exit 1` stops the build instead."),
])

# 2. dependency-management: depends_on does not make file() wait
d = TP + 'dependency-management.md'
note(d, "- Use `depends_on` only as a last resort", [
    "- Caution: the `depends_on` fix covers only what takes part in the dependency graph. If `module_a` reads the path with a function such as `file()` or `templatefile()`, the error remains: \"This function can be used only with files that already exist on disk at the beginning of a Terraform run. Functions do not participate in the dependency graph, so this function cannot be used with files that are generated dynamically during a Terraform operation. We do not recommend using dynamic local files in Terraform configurations, but in rare situations where this is necessary you can use the local_file data source to read files while respecting resource dependencies.\" (https://developer.hashicorp.com/terraform/language/functions/file, retrieved 2026-11-19). Prefer passing the generated value itself to the module instead of a file name.",
])

# 3. reusable-modules: legacy quoted type
m = TP + 'reusable-modules.md'
s = open(m).read()
a = '### Expose labels as a variable\n\n```hcl\n'
assert s.count(a) == 1
s = s.replace(a, '### Expose labels as a variable\n\nAdapted (not in the official docs): `type        = "map"` is written as `type        = map(string)`.\n\n```hcl\n')
a = '  type        = "map"\n'
assert s.count(a) == 1
s = s.replace(a, '  type        = map(string)\n')
old = [l for l in s.split('\n') if l.startswith('- Source inconsistency: the `labels` sample quotes the type constraint')]
assert len(old) == 1
s = s.replace(old[0], '- Corrected from the official docs: the `labels` sample has `type        = "map"`, a quoted type constraint. Terraform\'s v0.15 upgrade guide: "In variable declaration blocks, the type argument previously accepted v0.11-style type constraints given as quoted strings. This legacy syntax is removed in Terraform v0.15." It also says to give `list` and `map` an element type, usually `string` (`type = map(string)`) (https://developer.hashicorp.com/terraform/language/v1.1.x/upgrade-guides/0-15, retrieved 2026-11-19). The general style and structure page writes unquoted types (`type        = list`).')
open(m, 'w').write(s)

# 4. basic-commands: one directory per root module
b = H + '/terraform-basics-state-import/basic-commands.md'
ed(b, [("Each Terraform configuration file must have its own directory (a root module). The filename must have the `.tf` extension.",
        "Each Terraform configuration needs its own directory (a root module); Terraform reads all `.tf` files in that directory together, so `variables.tf` and `outputs.tf` sit next to `main.tf`. The filename must have the `.tf` extension.")])
note_before_related(b, ["- Corrected from the official docs: the source says \"Each Terraform configuration file must have its own directory (also called a root module)\". A root module is a directory, and Terraform loads every `.tf` file in it as one configuration; the page therefore says each configuration (root module) needs its own directory, not each file."])

# 6. quickstart: get the policy library first
q = PV + 'quickstart.md'
ed(q, [("## Signature / Usage\n\n### Copy and inspect the sample constraint\n",
        "## Signature / Usage\n\n### Get the policy library\n\nThe source opens Cloud Shell with a \"Clone policy library\" link (`https://console.cloud.google.com/cloudshell/open?cloudshell_git_repo=https://github.com/GoogleCloudPlatform/policy-library.git`), which clones the repository and opens it. Without the link, clone it and run every later command from its root.\n\nSnippet taken from https://docs.cloud.google.com/docs/terraform/policy-validation/create-policy-library (retrieved 2026-11-19).\n\n```bash\ngit clone https://github.com/GoogleCloudPlatform/policy-library.git\ncd policy-library\n```\n\n### Copy and inspect the sample constraint\n")])

# 7. fixtures directory matches the Rego key (both pages)
for fn, kind, key in [('create-cai-constraints.md', 'assets', 'gcp_compute_address_address_type_allowlist_constraint_v1_test'),
                      ('create-terraform-constraints.md', 'resource_changes', 'tf-compute-address-address-type-allowlist-constraint-v1-test')]:
    p = PV + fn
    s = open(p).read()
    a = "Put sample data in `validator/test/fixtures/<constraint filename>/%s/data.json`." % kind
    assert s.count(a) == 1, (fn, a)
    s = s.replace(a, "Put sample data in `validator/test/fixtures/%s/%s/data.json`, the directory the test below reads (`data.test.fixtures` + the test file name + `%s`)." % (key, kind, kind))
    old = [l for l in s.split('\n') if l.startswith('- Source inconsistency: the prose puts sample data in `validator/test/fixtures/<constraint filename>')]
    assert len(old) == 1, fn
    s = s.replace(old[0], "- Corrected from the official docs: the source puts sample data in `validator/test/fixtures/<constraint filename>/%s/data.json`, while its test reads `data.test.fixtures.%s.%s` (the test file name), so data placed as the prose says is not found. The page names the fixture directory after the test file, `validator/test/fixtures/%s/%s/data.json`, to match the test." % (kind, key, kind, key, kind))
    open(p, 'w').write(s)

# 8. validate-policies: stop when plan / show / clone fail
v = PV + 'validate-policies.md'
ed(v, [
    ("terraform plan -out=tfplan.tfplan\nterraform show -json ./tfplan.tfplan > ./tfplan.json\ngit clone POLICY_LIBRARY_REPO POLICY_LIBRARY_DIR\n",
     "terraform plan -out=tfplan.tfplan || exit 1\nterraform show -json ./tfplan.tfplan > ./tfplan.json || exit 1\ngit clone POLICY_LIBRARY_REPO POLICY_LIBRARY_DIR || exit 1\n"),
    ("the last line applies the vetted saved plan (`terraform apply tfplan.tfplan`).",
     "the last line applies the vetted saved plan (`terraform apply tfplan.tfplan`); `terraform plan`, `terraform show` and `git clone` stop the script when they fail."),
    ("so what is applied is what was vetted.",
     "so what is applied is what was vetted. The source also continues after a failed `terraform plan`, `terraform show` or `git clone`; in a reused working directory that would vet and apply an earlier `tfplan.tfplan` or use an old policy library, so each of them gets `|| exit 1`."),
])
print('ok')
