# Self-service BI on a semantic layer

The classic self-service flow. Analysts query a governed model rather than raw tables, dashboards read precomputed results rather than recomputing facts, and the numbers agree because the definitions live in one place.

## Why this flow is in the catalogue

- It is the flow everyone means when they say "the data platform", and the one most often built badly: every dashboard rebuilding the same logic in its own SQL.
- It settles the difference between gold and serving. Curated holds facts and dimensions; serving holds the views and precomputed results that BI actually reads.
- Materialized views are on the path because a dashboard that recomputes a year of facts on every refresh is a cost problem before it is a latency problem.

## Stages

| Step | Stage | Stage-level box | Guide chapter |
| --- | --- | --- | --- |
| 1 | Sources | Internal Systems | [Sources](../guide/01-data-sources.md) |
| 2 | Integration | CDC & Replication | [Integration](../guide/02-integration-plane.md) |
| 3 | Storage | Raw | [Storage](../guide/03-enterprise-platform.md) |
| 4 | Storage | Standardized | [Storage](../guide/03-enterprise-platform.md) |
| 5 | Storage | Curated | [Storage](../guide/03-enterprise-platform.md) |
| 6 | Storage | Serving Views | [Storage](../guide/03-enterprise-platform.md) |
| 7 | Storage | Materialized Views | [Storage](../guide/03-enterprise-platform.md) |
| 8 | Processing | Data Transformation | [Processing](../guide/03-enterprise-platform.md) |
| 9 | Serving | Semantic & Metric Layer | [Serving](../guide/04-serving-access.md) |
| 10 | Consumption | Analysts | [Consumption](../guide/06-consumption.md) |
| 11 | Consumption | Business Users | [Consumption](../guide/06-consumption.md) |

Stage-level boxes are the six-stage summary the guides teach; the capability table below names the poster boxes behind each step.

![Self-service BI on a semantic layer, capability inventory](img/self-service-bi-inventory.png)

## Capabilities

| Step | Capability | Plane | In plain terms |
| --- | --- | --- | --- |
| 1 | Databases | [Data Sources](../guide/01-data-sources.md) | Where applications keep their records of truth. |
| 2 | Applications | [Data Sources](../guide/01-data-sources.md) | The software the business runs on: ERP, CRM, billing. |
| 3 | CDC (Change Data Capture) | [Integration Plane](../guide/02-integration-plane.md) | Read the database's change log instead of dumping tables. |
| 4 | Raw | [Enterprise Platform](../guide/03-enterprise-platform.md) | The data exactly as it arrived, untouched. |
| 5 | Standardized | [Enterprise Platform](../guide/03-enterprise-platform.md) | Same names, types and codes regardless of which system it came from. |
| 6 | Curated | [Enterprise Platform](../guide/03-enterprise-platform.md) | Joined, deduplicated, modelled, and trusted enough to publish. |
| 7 | Serving Views | [Enterprise Platform](../guide/03-enterprise-platform.md) | Views and stored query results built for consumers, not new source records. |
| 8 | Data Transformation | [Enterprise Platform](../guide/03-enterprise-platform.md) | Reshape data: clean it, join it, aggregate it. |
| 9 | Materialized Views | [Enterprise Platform](../guide/03-enterprise-platform.md) | Query results stored and refreshed so dashboards do not recompute them. |
| 10 | Semantic Models | [Serving & Data Products](../guide/04-serving-access.md) | Business-friendly definitions sitting over physical tables. |
| 11 | Metric Models | [Serving & Data Products](../guide/04-serving-access.md) | One agreed definition per number, computed in one place. |
| 12 | Business Metrics & KPIs | [Serving & Data Products](../guide/04-serving-access.md) | The numbers the business actually reports. |
| 13 | Analysts | [Data Consumption](../guide/06-consumption.md) | People who answer business questions with data. |
| 14 | Business Users | [Data Consumption](../guide/06-consumption.md) | People who read dashboards and never write SQL. |
| 15 | Self-Service Analytics | [Data Consumption](../guide/06-consumption.md) | Business users answering their own questions without raising a ticket. |
| 16 | Enterprise Catalog | [Metadata & Knowledge](../guide/07-metadata-knowledge.md) | The index of what data exists, and where. |
| 17 | Data Lineage | [Metadata & Knowledge](../guide/07-metadata-knowledge.md) | A map of where data came from and what it feeds. |
| 18 | Data Quality | [Governance & Trust](../guide/08-governance-trust.md) | Checks that data is correct, complete and on time. |
| 19 | Access Management | [Control Plane](../guide/09-control-plane.md) | Who is allowed to read what. |
| 20 | Workflow & Orchestration | [Control Plane](../guide/09-control-plane.md) | Deciding what runs when, in what order, and what to do on failure. |
| 21 | Observability & Monitoring | [Platform Engineering](../guide/10-platform-engineering.md) | Noticing when something is broken, slow or late. |

## Not used by this flow

Not a judgement: these capabilities are simply not on the path. Streaming, Micro-batch, Data Products, REST & GraphQL APIs, Federated Data Access, Secure Data Sharing.

## Notes

- Serving Views and Materialized Views are two steps on purpose. A logical view is a saved query evaluated on every read; a materialized view stores the results and refreshes them in the background.
- Data Transformation sits here rather than Batch Transformation, because the work is modelling facts and dimensions, not moving files around.
- The semantic layer is what stops every team computing revenue their own way. It is also where self-service usually fails, when the definitions are wrong or nobody owns them.

---

Back to [worked flows](README.md) and the [reference architecture](../README.md).
