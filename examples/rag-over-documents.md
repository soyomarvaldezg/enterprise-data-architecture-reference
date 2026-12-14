# Retrieval over governed documents

A retrieval flow. Documents land as files, are conformed and curated into a governed corpus, and are embedded and indexed outside the pipeline. At question time the application retrieves context, answers, and cites. Nothing is fine-tuned: the platform's job is to keep the corpus trustworthy and the access rules attached to it.

See also: [LLM and retrieval view](../diagrams/llmRetrieval.png) — the tool chain the capabilities below feed.

## Why this flow is in the catalogue

- It is the first flow whose last mile is generated rather than queried: the answer is written, so the evidence has to be carried with it.
- It forces the difference between the model having read a document and the asker being allowed to read it. Retrieval without entitlements is a leak with a chat interface.
- It shows why curation matters for AI. A retrieval answer is only as good as the governed copy behind it, and lineage is how you answer where that answer came from.

## Stages

| Step | Stage | Stage-level box | Guide chapter |
| --- | --- | --- | --- |
| 1 | Sources | Files & Unstructured | [Sources](../guide/01-data-sources.md) |
| 2 | Integration | Batch Transfer | [Integration](../guide/02-integration-plane.md) |
| 3 | Storage | Raw | [Storage](../guide/03-enterprise-platform.md) |
| 4 | Storage | Standardized | [Storage](../guide/03-enterprise-platform.md) |
| 5 | Storage | Curated | [Storage](../guide/03-enterprise-platform.md) |
| 6 | Processing | Data Transformation | [Processing](../guide/03-enterprise-platform.md) |
| 7 | Serving | SQL Access | [Serving](../guide/04-serving-access.md) |
| 8 | Serving | REST & GraphQL APIs | [Serving](../guide/04-serving-access.md) |
| 9 | Consumption | Data Scientists & ML | [Consumption](../guide/06-consumption.md) |
| 10 | Consumption | Applications & Embedded | [Consumption](../guide/06-consumption.md) |

Stage-level boxes are the six-stage summary the guides teach; the capability table below names the poster boxes behind each step.

![Retrieval over governed documents, capability inventory](img/rag-over-documents-inventory.png)

## Capabilities

| Step | Capability | Plane | In plain terms |
| --- | --- | --- | --- |
| 1 | Files & Documents | [Data Sources](../guide/01-data-sources.md) | Spreadsheets, PDFs, exports and shared drives. |
| 2 | Unstructured Data | [Data Sources](../guide/01-data-sources.md) | Text, images, audio: data with no fixed columns. |
| 3 | External Files | [Data Sources](../guide/01-data-sources.md) | Files a partner drops on a schedule. |
| 4 | Batch | [Integration Plane](../guide/02-integration-plane.md) | Move a whole day of data at once, on a schedule. |
| 5 | File Transfer (FTP/SFTP) | [Integration Plane](../guide/02-integration-plane.md) | Move files over a secure file protocol. |
| 6 | Raw | [Enterprise Platform](../guide/03-enterprise-platform.md) | The data exactly as it arrived, untouched. |
| 7 | Standardized | [Enterprise Platform](../guide/03-enterprise-platform.md) | Same names, types and codes regardless of which system it came from. |
| 8 | Curated | [Enterprise Platform](../guide/03-enterprise-platform.md) | Joined, deduplicated, modelled, and trusted enough to publish. |
| 9 | Data Transformation | [Enterprise Platform](../guide/03-enterprise-platform.md) | Reshape data: clean it, join it, aggregate it. |
| 10 | Data Validation | [Enterprise Platform](../guide/03-enterprise-platform.md) | Check data meets its rules before anyone relies on it. |
| 11 | Published Datasets | [Enterprise Platform](../guide/03-enterprise-platform.md) | A dataset released, deliberately, for others to consume. |
| 12 | SQL Access | [Serving & Data Products](../guide/04-serving-access.md) | Ask questions in SQL over a governed connection. |
| 13 | REST & GraphQL APIs | [Serving & Data Products](../guide/04-serving-access.md) | Request-and-response interfaces for applications, SQL-shaped or field-shaped. |
| 14 | Application Teams | [Data Consumption](../guide/06-consumption.md) | Engineers building software on the platform. |
| 15 | Data Scientists | [Data Consumption](../guide/06-consumption.md) | People who build models and run experiments. |
| 16 | Enterprise Catalog | [Metadata & Knowledge](../guide/07-metadata-knowledge.md) | The index of what data exists, and where. |
| 17 | Data Lineage | [Metadata & Knowledge](../guide/07-metadata-knowledge.md) | A map of where data came from and what it feeds. |
| 18 | Data Quality | [Governance & Trust](../guide/08-governance-trust.md) | Checks that data is correct, complete and on time. |
| 19 | Data Privacy | [Governance & Trust](../guide/08-governance-trust.md) | Limiting what personal data is collected, used and kept. |
| 20 | Access Management | [Control Plane](../guide/09-control-plane.md) | Who is allowed to read what. |
| 21 | Data Contracts Enforcement | [Control Plane](../guide/09-control-plane.md) | Fail loudly, at the producer, when the promise is broken. |
| 22 | Observability & Monitoring | [Platform Engineering](../guide/10-platform-engineering.md) | Noticing when something is broken, slow or late. |
| 23 | Workflow & Orchestration | [Control Plane](../guide/09-control-plane.md) | Deciding what runs when, in what order, and what to do on failure. |

## Not used by this flow

Not a judgement: these capabilities are simply not on the path. Streaming, CDC & Replication, Materialized Views, Data Products, Federated Data Access, Partners & External.

## Notes

- Raw keeps the original bytes. Chunking and embedding are reproducible only if the file that produced them is still there.
- Curated is the governed corpus: one chunking policy, one metadata schema, one deletion rule. Chunking differently in every team is how two apps give two answers to the same question.
- Data Privacy and Access Management are on the path, not in a footnote. Retrieval has to filter by the asker's entitlements, or the answer leaks what the document says.
- The flow reads a governed corpus and publishes nothing of its own: the consumer is an application or a scientist, and the interface is an API, not a table.

## Where this flow continues

The flow leaves the data stages at SQL Access and REST & GraphQL APIs and continues in the [LLM and retrieval view](../diagrams/llmRetrieval.png): chunking, embeddings, the vector index, context assembly, generation and evaluation.

---

Back to [worked flows](README.md) and the [reference architecture](../README.md).
