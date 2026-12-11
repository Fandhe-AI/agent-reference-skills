import sys
H = sys.argv[1]


def ed(p, pairs):
    s = open(p).read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a[:90])
        s = s.replace(a, b)
    open(p, 'w').write(s)


t = H + '/terraform-best-practices-cicd/testing.md'
ed(t, [
    ("Terratest `stage(t, STAGE_NAME, CORRESPONDING_TESTFUNCTION)` with `SKIP` plus `STAGE_NAME=\"true\"` environment variables;",
     "Terratest `test_structure.RunTestStage(t, \"STAGE_NAME\", func() { ... })`, skipped by setting the environment variable `SKIP_STAGE_NAME` (see Notes);"),
    ("- Terratest cleanup: add `defer terraform.Destroy(t, terraformOptions)`. Kitchen-Terraform cleanup: `terraform kitchen delete WORKSPACE_NAME`.",
     "- Terratest cleanup: add `defer terraform.Destroy(t, terraformOptions)`. Kitchen-Terraform cleanup: `kitchen destroy` (see Notes).\n"
     "- Corrected from the official docs: the source says to wrap each Terratest stage with `stage(t, STAGE_NAME, CORRESPONDING_TESTFUNCTION)` and to skip it with `SKIP`* `STAGE_NAME=\"true\"`. Terratest has no `stage` function; its staged-test API is `RunTestStage` in the `test-structure` module: \"RunTestStage executes the given test stage (e.g., setup, teardown, validation) if an environment variable of the name `SKIP_<stageName>` (e.g., SKIP_teardown) is not set.\" with the signature `func RunTestStage(t testing.TestingT, stageName string, stage func())` (https://github.com/gruntwork-io/terratest/blob/v1.0.1/modules/test-structure/test_structure.go, retrieved 2026-11-19).\n"
     "- Corrected from the official docs: the source gives the Kitchen-Terraform cleanup command as `terraform kitchen delete WORKSPACE_NAME`, which is not a Terraform CLI command. Kitchen-Terraform runs through Test Kitchen, whose command is `kitchen destroy`; the Kitchen-Terraform README names it in `kitchen verify && kitchen destroy` (https://github.com/newcontext-oss/kitchen-terraform/blob/v7.0.2/README.md, retrieved 2026-11-19)."),
])

b = H + '/terraform-basics-state-import/terraform-blueprints.md'
ed(b, [
    ("| Creates a regional TCP proxy load balancer for Compute Engine by using target pools and forwarding rules |",
     "| Creates a regional passthrough TCP load balancer for Compute Engine by using target pools and forwarding rules (corrected; see Notes) |"),
    ("- Source inconsistency: the source links `vertex-mlops`",
     "- Corrected from the official docs: the source describes `lb` as \"Creates a regional TCP proxy load balancer for Compute Engine by using target pools and forwarding rules\". The module's README says: \"The root module is an implementation of passthrough regional TCP Load Balancer for GCE using target pool and forwarding rule. A regional proxy based external load balancer is implemented as a submodlue[modules/regional_proxy_lb/].\" (https://github.com/terraform-google-modules/terraform-google-lb/blob/v5.1.0/README.md, retrieved 2026-11-19). The row says passthrough; the proxy-based load balancer is the `modules/regional_proxy_lb` submodule.\n"
     "- Source inconsistency: the source links `vertex-mlops`"),
])
print('ok')
