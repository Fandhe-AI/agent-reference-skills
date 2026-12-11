"""gcp-devops の lifecycle 注記（Cloud Source Repositories・Container Registry）を IAM_NOTES と WARN に足す（1 回だけ実行）。
引用は 2026-11-19 取得の twin（source-repositories/docs/enable-disable-cloud-source-repositories・migration-guides、
artifact-registry/docs/transition/transition-from-gcr）から verbatim。"""
CSR = ('the Cloud Source Repositories documentation says "Effective June 17, 2024, Cloud Source Repositories isn\'t available to new customers. '
       'If your organization hasn\'t previously used Cloud Source Repositories, you can\'t enable the API or use Cloud Source Repositories." and '
       '"Cloud Source Repositories is End of Sale. In preparation for the deprecation of this service, this page outlines migration options for multiple use cases. '
       'A shutdown date will be communicated at least one year before the shutdown occurs to provide time for you to successfully migrate to an alternative product." '
       '(https://docs.cloud.google.com/source-repositories/docs/enable-disable-cloud-source-repositories, '
       'https://docs.cloud.google.com/source-repositories/docs/migration-guides, retrieved 2026-11-19). '
       'Migration to Secure Source Manager is covered in the `secure-source-manager` category')
GCR = ('"Container Registry is deprecated. Effective March 18, 2025, Container Registry is shut down and writing images to Container Registry is unavailable." '
       'The roles on this page are kept only for auditing existing IAM policies that still grant them; use Artifact Registry instead (see the '
       '`artifact-registry-docker-gcr-transition` category; https://docs.cloud.google.com/artifact-registry/docs/transition/transition-from-gcr, retrieved 2026-11-19).')

p = '_/tools/gcp/gen_machine.py'
t = open(p, encoding='utf-8').read()
anchor = "    'dspm': ['- Deprecated product: "
assert t.count(anchor) == 1
add = ("    'source': ['- Deprecated product (End of Sale): ' + " + repr(CSR + '.') + "],\n"
       "    'containerregistry': ['- Shut down product: ' + " + repr(GCR) + "],\n")
assert "'containerregistry': ['- Shut down" not in t
t = t.replace(anchor, add + anchor, 1)
open(p, 'w', encoding='utf-8').write(t)

p = '_/tools/gcp/add_runnable.py'
t = open(p, encoding='utf-8').read()
anchor = "WARN['trace-sinks.md'] = ("
assert t.count(anchor) == 1
add = ("for _p in ('source-repos.md', 'source-project-configs.md'):\n"
       "    WARN[_p] = 'Deprecated (End of Sale): ' + " + repr(CSR) + "\n")
assert "WARN[_p] = 'Deprecated (End of Sale)" not in t
t = t.replace(anchor, add + anchor, 1)
open(p, 'w', encoding='utf-8').write(t)
print('ok')
