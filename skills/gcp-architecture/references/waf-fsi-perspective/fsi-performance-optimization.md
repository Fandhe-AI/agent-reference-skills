---
source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/performance-optimization
---

# FS perspective: Performance optimization

Principles and recommendations to optimize the performance of financial services (FS) workloads in Google Cloud, aligned with the performance optimization pillar of the Well-Architected Framework. The cloud creates new opportunities for performance optimization and challenges some historically accepted optimization patterns. Three trade-offs are "more transparent and controllable in the cloud": time to market versus cost; end-to-end performance at the system level versus performance at the node level; talent availability versus agility of technology-related decision making.

Core principles: align technology performance metrics with key business indicators; prioritize security without sacrificing performance for unproven risks; rethink your architecture to adapt to new opportunities and requirements; future-proof your technology to meet present and future business needs.

## Signature / Usage

### Context from the source

- Performance optimization has a long history in FS (examples: ATMs introduced in 1967; techniques like bypassing the OS kernel and pinning application threads to compute cores for deterministic, low-latency trading applications, which facilitated higher and firmer liquidity with tighter spreads).
- In the cloud, adapting hardware to skill requirements is trivial (for example create GPU-based VMs to support GPU programming), and capacity can scale to demand spikes without over-provisioning (for example nonfarm payroll days or when trading volumes are significantly greater than historical levels). Instead of writing highly optimized code at the level of individual servers (for example fine-tuned C) or code for conventional high performance computing (HPC) environments, you can scale out optimally with a well-architected Kubernetes-based distributed system.

### Align technology performance metrics with key business indicators

- Examples of mapping performance to business value: for a buy-side research desk, optimize output per research hour or prioritize experiments from teams with a proven track record (such as higher Sharpe ratios); on the sell side, use analytics to track client interest and prioritize throughput to the AI models that support the most interesting research.
- Connecting performance goals to business KPIs also matters for funding: business innovation and transformation initiatives ("change-the-bank" efforts) have different budgets and potentially different access to resources than business-as-usual ("run-the-bank") operations. Source example: Google Cloud helped the risk management and technology teams of a G-SIFI collaborate with front-office quantitative analysts on a solution to perform risk analytics calculations (such as XVA) in minutes instead of hours or days, which helped meet compliance requirements and let traders have higher quality conversations with clients (potentially tighter spreads, firmer liquidity, more cost-effective hedging).
- Recommendations:
  - Connect each technology initiative to the relevant business objectives and key results (OKRs), such as increasing revenue or profit, reducing costs, and mitigating risk more efficiently or holistically.
  - Focus on optimizing performance at the system level; look beyond the conventional change-the-bank versus run-the-bank separation and front-office versus back-office silos.

### Prioritize security without sacrificing performance for unproven risks

Security and regulatory compliance in FS must be "unequivocally of a high standard". Often the highest value comes from innovations such as generative AI and unique managed services like Spanner. "Don't automatically discard such technology options due to a blanket misconception about prohibitive operational risk or inadequate regulatory compliance posture."

- Source example: Google Cloud worked closely with G-SIFIs so an AI-based approach for Anti-Money Laundering (AML) can be used across the jurisdictions where the institutions serve customers. HSBC reported for its financial crime (Fincrime) unit: nearly two to four times more confirmed suspicious activity; lower operational costs from eliminating over 60% of false positives and focusing investigation time on high-risk, actionable alerts; auditable and explainable outputs to support regulatory compliance.
- Recommendations:
  - Confirm that the products you intend to use can help meet security, resilience, and compliance requirements for the jurisdictions where you operate; work with Google Cloud account teams, risk teams, and product teams.
  - Create more powerful models *and* provide transparency to customers by leveraging AI explainability.
  - Achieve transparency for generative AI workloads with techniques like citations to sources, grounding, and RAG.
  - When explainability isn't enough, separate out the decision-making steps in value streams and use AI to automate only the non-decision-making steps. Explainable AI might not suffice, or a process might require human intervention due to regulatory concerns (for example GDPR, Article 22). In such cases present all the information the human agent needs for decision making in a single control pane, but automate data gathering, ingestion, manipulation, and summarization.

### Rethink your architecture to adapt to new opportunities and requirements

Augmenting current architectures with cloud capabilities can provide significant value; for more transformative outcomes periodically rethink your architecture with a cloud-first approach.

#### Use cloud-based alternatives to on-premises HPC systems and schedulers

- Run HPC workloads in the cloud, or burst on-premises workloads to the cloud, for higher elasticity, improved security posture, and extensive monitoring and governance.
- For certain numerical modeling use cases like simulation of investment strategies or XVA modeling, combining Kubernetes with Kueue "might offer a more powerful solution".

#### Switch to graph-based programming for simulations

- Monte Carlo simulations might be much more performant in a graph-based execution system such as Dataflow. Source example: HSBC uses Dataflow to run risk calculations 16 times faster compared with its previous approach.

#### Run cloud-based exchanges and trading platforms

The 80/20 Pareto principle applies to the performance requirements of markets and trading applications, according to conversations with Google Cloud customers:

- More than 80% of trading applications don't need extremely low latency but benefit significantly from cloud resilience, security, and elasticity. Source example: BidFX, a foreign exchange multi-dealer platform, uses the cloud to launch new products quickly and to significantly increase availability and footprint without increasing resources.
- The remaining applications (less than 20%) need low latency (less than a millisecond), determinism, and fairness in message delivery. Conventionally they run in rigid and expensive colocated facilities; increasingly even this category is replatformed on the cloud, either at the edge or as cloud-first applications (the source links examples for both).

### Future-proof your technology to meet present and future business needs

Historically many FS organizations built proprietary technologies for competitive edge (for example in the early 2000s, their own pub-sub systems and message brokers). With open source and the cloud such technologies have become commodities and "don't offer incremental business value".

#### Adopt a data-as-a-service (DaaS) approach for faster time to market and cost transparency

- FS organizations evolve through organic growth and mergers and acquisitions (M&A), so they must integrate disparate technologies and manage duplicate resources such as data vendors, data licenses, and integration points.
- Use services like BigQuery sharing to build an analysis-ready DaaS platform that can provide both market data and inputs from alternative sources. This eliminates redundant data pipelines, and merged or acquired companies can quickly rationalize post-merger data licensing and infrastructure needs instead of adapting and merging legacy data estates and operations.

#### Build an abstraction layer to isolate existing systems and address emerging business models

- Increasingly the competitive advantage for banks is the customer experience layer rather than the core banking system. Legacy banking systems often use monolithic applications (for example in languages like Cobol) integrated across the entire banking value chain, which made it nearly impossible to upgrade and modernize them.
- One solution: use an isolation layer such as an API management system or a staging layer like Spanner that duplicates the book of record and facilitates modernization of services with advanced analytics and AI. Source example: Deutsche Bank used Spanner to isolate its legacy core banking estate and start its innovation journey.

## Options / Props

| Principle | Google Cloud products the source names |
|-----------|----------------------------------------|
| Prioritize security without sacrificing performance | Spanner, generative AI, grounding, RAG, AI explainability |
| HPC alternatives | Kubernetes with Kueue, cloud bursting |
| Graph-based simulations | Dataflow |
| Cloud-based trading platforms | edge, cloud-first applications |
| DaaS | BigQuery sharing |
| Abstraction layer | API management system, Spanner as a staging layer |

| Trading application class (source's 80/20 observation) | Latency need | Placement |
|--------------------------------------------------------|--------------|-----------|
| More than 80% | No extremely low latency needed | Cloud (resilience, security, elasticity benefits) |
| Less than 20% | Low latency (less than a millisecond), determinism, fairness in message delivery | Conventionally colocated facilities; increasingly edge or cloud-first |

## Notes

- Source: https://docs.cloud.google.com/architecture/framework/perspectives/fsi/performance-optimization (retrieved 2026-11-30; CC BY 4.0, code samples Apache 2.0)
- Customer results (HSBC, BidFX, Deutsche Bank) and percentages are the source's reported examples and are not generalized here.
- The source's link for the API management system points to Apigee documentation; Apigee is covered by `gcp-api-management` (planned).
- The tables in Options / Props summarize the source's prose; the source has no such tables.
- Product-level how-to belongs to `gcp-gke` (Kueue), `gcp-data-pipelines` (Dataflow), `gcp-bigquery` (BigQuery sharing), `gcp-databases-relational` (Spanner), `gcp-agent-platform` (grounding, RAG).

## Related

- [fsi.md](./fsi.md)
- [fsi-reliability.md](./fsi-reliability.md)
- [fsi-cost-optimization.md](./fsi-cost-optimization.md)
