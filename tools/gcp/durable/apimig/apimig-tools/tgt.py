"""apimig（gcp-api-management / gcp-hybrid-migration）の対象接頭辞（navcrawl / sm 抽出 / denom で共用）。
product_map.py / group_map.py で 2 スキルに入る製品の docs.cloud.google.com 上の book と、gcp-architecture から申し送られた architecture/** の 12 ページ（ARCH、完全一致）。
service-infrastructure/ は Cloud Endpoints が使う Service Management / Service Control の producer 向けガイド（IAM・REST は gcp-foundation。境界の判断材料として数える）。
probe 用の推定パス（ibm-power 等）は HTML の解決先で存在を確かめるため。"""
import re
ARCH = ["architecture/migrate-amazon-ec2-to-compute-engine", "architecture/migrate-amazon-eks-to-gke", "architecture/migrate-amazon-s3-to-cloud-storage",
        "architecture/migrate-aws-lambda-to-cloudrun", "architecture/migrate-aws-rds-aurora-to-postgresql", "architecture/migrate-aws-rds-to-cloudsql-for-sqlserver",
        "architecture/migrate-aws-rds-to-sql-mysql", "architecture/migrating-containers-kubernetes-gke", "architecture/migrate-on-premises-vms",
        "architecture/blueprints/vmware-engine-blueprint", "architecture/gcve-advanced-network-security", "architecture/best-practices-securing-applications-and-apis-using-apigee"]
TGT = re.compile(r"^(apigee|api-gateway|endpoints|service-infrastructure|migration-center|migrate|vmware-engine|distributed-cloud|sap|"
                 r"stratozone|velostrata|ibm-power|power-systems|marketplace-solutions|service-broker|apigee-registry|api-hub)(/|$)|^(" + "|".join(map(re.escape, ARCH)) + r")$")
COUNT_ONLY = re.compile(r"^$^")
