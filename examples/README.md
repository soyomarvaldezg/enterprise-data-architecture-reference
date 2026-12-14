# Worked Flows

Ten flows traced end to end through the inventory. Each page lists the stages a flow
uses and then the capabilities behind them, so the same flow lands on the same boxes
twice: once at stage level and once at capability level.

| Image | What it shows |
| --- | --- |
| `*-inventory.png` | which capabilities the flow uses, highlighted on the inventory |

Teal means on the path. Faded means the capability exists in the inventory but this
flow does not use it.

## The flows

Every flow below uses a different mix of the Storage, Processing and Serving columns.

| Flow | Sources | Integration | Storage | Processing | Serving | Consumption |
| --- | --- | --- | --- | --- | --- | --- |
| [Finance reporting from an ERP and CRM](finance-reporting.md) | Internal Systems | Batch Transfer | Raw, Standardized, Curated | Batch Transformation | Data Products | Business Users |
| [Customer 360 from operational systems](customer-360.md) | SaaS & Partners | Streaming | Raw, Standardized, Curated | Stream Processing | Data Products | Applications & Embedded |
| [ML and AI features from governed data](ml-and-ai.md) | Internal Systems, Files & Unstructured | Batch Transfer | Raw, Standardized, Curated | Data Enrichment | SQL Access | Data Scientists & ML |
| [Federated reporting without copying data](federated-reporting.md) | Public & Third-Party | APIs & Connectors | — | Data Validation | Federated Data Access | Analysts |
| [Real-time alerts from event streams](realtime-alerts.md) | Events & Streams | Streaming | Curated | Stream Processing | REST & GraphQL APIs | Applications & Embedded |
| [IoT telemetry from the factory floor](iot-telemetry.md) | IoT Devices | Micro-batch | Raw, Curated | Stream Processing, Schema Evolution | REST & GraphQL APIs | Operational Applications |
| [Self-service BI on a semantic layer](self-service-bi.md) | Internal Systems | CDC & Replication | Raw, Standardized, Curated, Serving Views, Materialized Views | Data Transformation | Semantic & Metric Layer | Analysts, Business Users |
| [Secure data sharing with partners](secure-data-sharing.md) | Internal Systems | CDC & Replication, Private Connectivity | Raw, Standardized | Data Validation | Secure Data Sharing | Partners & External |
| [Retention and audit](compliance-retention.md) | Internal Systems | Batch Transfer | Raw, Archive & Retention | Data Validation | SQL Access | Partners & External |
| [Retrieval over governed documents](rag-over-documents.md) | Files & Unstructured | Batch Transfer | Raw, Standardized, Curated | Data Transformation | SQL Access, REST & GraphQL APIs | Data Scientists & ML, Applications & Embedded |

## How to read one

Each page has three parts: why the flow is in the catalogue, the stages it uses, and the
capabilities it needs, each with a plain-language line and a link to the guide chapter
that explains it properly. The stage table answers "where does this flow go"; the
capability table answers "what has to exist for it to work". Together they are the
checklist an implementation team actually plans against.

Start with the flow closest to your own problem, read it top to bottom, then follow the
chapter links for the capabilities you do not have yet.

A data product is **one publish mode among six**, not a mandatory last step. Two of the
ten flows publish one. The others serve through SQL access, a semantic layer, REST and GraphQL APIs,
federated access, or a sharing grant, because a training job, an alert consumer and a
partner organisation are different audiences with different contracts. If every flow ended
in a data product, the diagram would be describing a choke point instead of a choice.

An em dash in the matrix is a stage the flow genuinely skips, not a gap in the
documentation. The federated flow stores nothing, which is the whole point of it.

## Why one picture and two tool-chain views

This follows the shape of the reference architectures published by
[a16z](https://a16z.com/emerging-architectures-for-modern-data-infrastructure/). They
publish one unified stack, plus a separate machine learning stack, because the ML tool
chain is complex and increasingly independent. We draw the data platform once — stages on
the surface, capabilities inside them — and keep the two chains that read it, training and
retrieval, as their own views. One picture to agree on, and a worked flow per page to
prove it holds.

## ML and AI coverage

The ML tool chain is not a band in the inventory: feature store, experiment
tracking, model registry, model serving and drift detection are drawn as their
own view, where the connections between them are visible. The
[ML and AI view](../diagrams/mlAiOverview.png) is that view, and the inventory
stops at the governed zones it reads from. Retrieval and generation have a view
of their own: the [LLM and retrieval view](../diagrams/llmRetrieval.png) draws
chunking, embeddings, the vector index, context assembly and evaluation. Prompt
construction and agent design are still thin here; the a16z
[LLM application architecture](https://a16z.com/emerging-architectures-for-llm-applications/)
is the better source for that.
