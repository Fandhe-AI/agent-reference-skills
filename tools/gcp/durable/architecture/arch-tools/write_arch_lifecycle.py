"""Usage: python3 -I write_arch_lifecycle.py <out.json> -> gcp-architecture の lifecycle 候補（雛形 ai-apis-lifecycle.json と同じキー）。
svc は全件 null（Architecture Center のガイドは IAM / Discovery のサービスを持たない）。gen_index.py の lskill() は担当スキルの無い svc で
SystemExit するため、このまま lifecycle.json に統合できない（選定書に記載）。引用は 2026-11-30 取得の twin（arch-pool/cand-twin）から verbatim。"""
import json, sys
B = "https://docs.cloud.google.com/architecture/"; R = "2026-11-30"
JS = ["ai-ml/generative-ai-document-summarization", "ai-ml/generative-ai-knowledge-base", "ai-ml/generative-ai-rag", "application-development/cloud-client-api", "application-development/dynamic-app-python", "application-development/ecommerce-serverless", "application-development/three-tier-web-app", "big-data-analytics/analytics-lakehouse", "big-data-analytics/data-warehouse", "reliability/load-balanced-vms"]
E = [
 {"svc": None, "status": "deprecated", "scope": "Jump Start Solutions only (10 pages, in the sitemap but not in the left nav; no longer maintained, no shutdown date): " + ", ".join(JS),
  "dates": None, "successor": "Application Design Center (Generative AI RAG with Cloud SQL and Three-tier web app were migrated to Application Design Center application templates)",
  "url": B + "ai-ml/generative-ai-rag.md.txt",
  "quote": "> **Caution:** The Jump Start Solution apps are no longer maintained. Generative AI RAG with Cloud SQL has been migrated to an application template in Application Design Center. For details, see [Generative AI RAG with Cloud SQL](https://docs.cloud.google.com/application-design-center/docs/gen-ai-rag-with-sql).",
  "notes": "Same notice on " + B + "application-development/three-tier-web-app.md.txt: \"> **Caution:** The Jump Start Solution apps are no longer maintained. Three-tier web app has been migrated to an application template in Application Design Center.\" The other 8 pages say: \"> **Caution:** The Jump Start Solution apps are no longer maintained. As an alternative, consider [Application Design Center](https://docs.cloud.google.com/application-design-center/docs/overview), which lets you design and deploy applications on Google Cloud.\" (quoted from " + B + "big-data-analytics/data-warehouse.md.txt). No date is given. Application Design Center itself is in gcp-devops. Not selected for gcp-architecture (jumpstart group).",
  "retrieved": R},
 {"svc": None, "status": "active", "scope": "renamed only: enterprise foundations blueprint, formerly security foundations blueprint (architecture/blueprints/security-foundations/**, 9 selected pages); the blueprint continues", "dates": None,
  "successor": "enterprise foundations blueprint (new name)", "url": B + "blueprints/security-foundations.md.txt",
  "quote": "The *enterprise foundations blueprint* (formerly known as the *security\nfoundations blueprint*) is intended for architects, security practitioners, and",
  "notes": "No date for the rename is given on the page. The URL path still uses security-foundations. Description candidate: Enterprise foundations blueprint (旧 security foundations blueprint).", "retrieved": R},
 {"svc": None, "status": "shut-down", "scope": "some content only: the System Design category of the Well-Architected Framework (then Architecture Framework) was removed; the framework continues", "dates": "August 27, 2024",
  "successor": "other Google Cloud documentation (the source names no specific page)", "url": B + "framework/whats-new.md.txt",
  "quote": "- The System Design category of the Architecture Framework has been removed. The guidance in this category is available in other Google Cloud documentation.",
  "notes": "Under the heading \"## August 27, 2024\" of What's new in the Well-Architected Framework.", "retrieved": R},
 {"svc": None, "status": "active", "scope": "renamed only: Google Cloud Architecture Framework -> Google Cloud Well-Architected Framework (architecture/framework/**); the framework continues", "dates": "unconfirmed (no sentence in Architecture Center states the rename or its date)",
  "successor": "Google Cloud Well-Architected Framework", "url": B + "framework/whats-new.md.txt",
  "quote": "This document lists significant changes to the Google Cloud Well-Architected Framework.",
  "notes": "Newest dated use of the old name: What's new, \"## July 28, 2025\": \"- Added the [Financial services industry (FSI) perspective](https://docs.cloud.google.com/architecture/framework/perspectives/fsi). These documents describe principles and recommendations that are specific to FSI, aligned to each pillar of the Architecture Framework.\" Oldest dated use of the new name: Architecture Center release notes (" + B + "release-notes.md.txt), \"## April 30, 2025\": \"Change [Multi-regional deployment on Compute Engine](https://docs.cloud.google.com/architecture/multiregional-vms): Technical updates to align design recommendations with Google Cloud Well-Architected Framework core principles.\" The two ranges overlap, so the rename date cannot be fixed from these pages. The URL path is still architecture/framework. Description candidate: Well-Architected Framework (旧 Architecture Framework).", "retrieved": R},
 {"svc": None, "status": "deprecated", "scope": "some features only: legacy SSO profiles of Cloud Identity / Google Workspace (mentioned on an unselected Architecture Center identity page); SAML profiles continue", "dates": None,
  "successor": "SAML profiles", "url": B + "identity/federating-gcp-with-azure-ad-configuring-provisioning-and-single-sign-on.md.txt",
  "quote": "Legacy SSO profiles are deprecated. We recommend that you\n[replace them with SAML profiles](https://support.google.com/a/answer/15209818).",
  "notes": "The page is not selected (identity-extra in arch-unselected.tsv). Parked candidate (lifecycle-parked.json style): the feature belongs to Cloud Identity, not to an Architecture Center guide. No date is given.", "retrieved": R},
]
json.dump(E, open(sys.argv[1], "w"), ensure_ascii=False, indent=1); print(len(E))
