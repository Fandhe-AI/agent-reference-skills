"""gcp-iac 最終 PR: 姉妹スキルの「予定」表記を外す（clone のルートで 1 回だけ実行）。"""
import os, sys
os.chdir(sys.argv[1])
E = {
    'skills/gcp-observability/SKILL.md': [('- `gcp-iac`（予定）— Terraform', '- `gcp-iac` — Terraform')],
    'skills/gcp-messaging-workflows/SKILL.md': [('- `gcp-iac`（予定）— Terraform', '- `gcp-iac` — Terraform')],
    'skills/gcp-security/SKILL.md': [('- `gcp-iac`（予定）— Terraform', '- `gcp-iac` — Terraform')],
    'skills/gcp-compute/SKILL.md': [('- `gcp-iac`（予定）— Terraform', '- `gcp-iac` — Terraform')],
    'skills/gcp-integration/SKILL.md': [('- `gcp-iac`（予定）— Terraform のサンプル', '- `gcp-iac` — Terraform のサンプル')],
    'skills/gcp-security-compliance/SKILL.md': [('- `gcp-iac`（予定）— Terraform。', '- `gcp-iac` — Terraform。')],
    'skills/gcp-devops/SKILL.md': [
        ('- `gcp-iac`（予定）— Infrastructure Manager', '- `gcp-iac` — Infrastructure Manager'),
        ('Terraform の CI/CD（`gcp-iac`（予定）の範囲）', 'Terraform の CI/CD（`gcp-iac` の範囲）')],
    'skills/gcp-gke/SKILL.md': [
        ('- `gcp-iac`（予定）— Terraform・Config Connector', '- `gcp-iac` — Terraform・Config Connector'),
        ('Terraform / Config Connector（`gcp-iac`（予定））', 'Terraform / Config Connector（`gcp-iac`）'),
        ('- `gcp-compute`（予定）— Compute Engine VM', '- `gcp-compute` — Compute Engine VM')],
    'skills/gcp-databases-relational/SKILL.md': [
        ('は `gcp-databases-nosql`（予定）、BigQuery', 'は `gcp-databases-nosql`、BigQuery'),
        ('- Bigtable / Firestore / Memorystore — `gcp-databases-nosql`（予定）', '- Bigtable / Firestore / Memorystore — `gcp-databases-nosql`')],
    'skills/gcp-devops/references/application-design-center/import-terraform.md': [
        ('(`gcp-iac` (planned) covers Infrastructure Manager', '(the `gcp-iac` skill covers Infrastructure Manager')],
    'skills/gcp-devops/references/app-lifecycle-manager/overview.md': [
        ('as a standalone tool is planned in `gcp-iac`.', 'as a standalone tool is covered by the `gcp-iac` skill.')],
    'skills/gcp-compute/references/cluster-director/cluster-toolkit-and-ai-hypercomputer.md': [
        ('- Terraform / Packer (planned `gcp-iac`) and GKE', '- Terraform (`gcp-iac`), Packer and GKE')],
    'skills/gcp-gke/references/gke-workloads-accelerators/gpus.md': [
        ('Compute Engine GPU VMs (planned `gcp-compute`).', 'Compute Engine GPU VMs (`gcp-compute`).')],
    'skills/gcp-cli/references/shell-tutorials/deploystack-solutions-compute.md': [
        ('- Compute Engine product details: not covered by a skill in this repository yet; Terraform in general: future `gcp-iac` skill.',
         '- Compute Engine product details: `gcp-compute` skill; Terraform in general: `gcp-iac` skill.')],
    'skills/gcp-cli/references/shell-tutorials/deploystack-solutions-apps.md': [
        ('Terraform / IaC in general: future `gcp-iac` skill.', 'Terraform / IaC in general: `gcp-iac` skill.')],
    'skills/gcp-cli/references/shell-tutorials/deploystack-solutions-data-ops.md': [
        ('Terraform / IaC in general: future `gcp-iac` skill.', 'Terraform / IaC in general: `gcp-iac` skill.')],
    'skills/gcp-cli/references/shell-tutorials/deploystack-overview.md': [
        ('see the future `gcp-iac` skill.', 'see the `gcp-iac` skill.')],
    'skills/gcp-cli/references/cloud-shell/editor-overview.md': [
        ('and GKE to the future `gcp-gke` skill.', 'and GKE to the `gcp-gke` skill.')],
    'skills/gcp-cli/references/cloud-shell/deploy-gke-app.md': [
        ('belong to the future `gcp-gke` skill;', 'belong to the `gcp-gke` skill;')],
}
for p, pairs in E.items():
    s = open(p, encoding='utf-8').read()
    for a, b in pairs:
        assert s.count(a) == 1, (p, a)
        s = s.replace(a, b)
    open(p, 'w', encoding='utf-8').write(s)
print('ok', len(E))
