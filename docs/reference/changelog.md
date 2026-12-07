
# Change Log

Version history and changes for OpenMetadata Standards.

---

## Version 2.1.1 (Current)

**Standards Snapshot Date**: December 6, 2026

### Schema Snapshot

- Synchronized all 1140 JSON schemas from OpenMetadata
  [`2.1.1-release`](https://github.com/open-metadata/OpenMetadata/releases/tag/2.1.1-release)
  at commit [`69b4f421`](https://github.com/open-metadata/OpenMetadata/commit/69b4f4211cb35ae92d48a50c3f1d3da073520db7).
- Compared with the 2.0.7 snapshot: 231 schemas added, 909 modified, and 6 removed. 649 of the
  modified schemas change only the JSON Schema dialect.
- Added the [2.1 schema change inventory](schema-changes-2.1.md), which lists every file and the
  breaking schema changes.

### JSON Schema 2020-12

- All schemas move from JSON Schema draft-07 to draft 2020-12. The compatibility review found no
  change in validation behavior, except that `databasePolicyConfig.json` still uses the draft-07
  `dependencies` keyword, which 2020-12 validators ignore.

### Major Additions

- Ontology management: ontology, concept, property, axiom, change set, release, and relationship
  type entities, ontology packs, and RDF inference and SPARQL APIs.
- Change requests, workflow lifecycle configuration, and the metadata collection workflow task.
- Conversations, context memory extraction, and memory conflict review tasks.
- Metric groups and metric hierarchies, data quality dimensions, and test case incident groups.
- Alert catalog and alert health schemas.
- New Rill, Clickzetta, Databend, Data360, Neo4j, NATS, and Tableau pipeline connection schemas.

### Breaking Changes

- Removed the remaining thread-based task schemas and the `task*` and `suggestion*` change event types.
- Removed the Delta Lake database connector and the `sampleDataStorageConfig` connector setting.
- Microsoft Fabric connections require `authType` instead of `clientSecret`.
- Context memory renames `status` to `entityStatus` and replaces the `Active` value with `Approved`.

---

## Version 2.0.7

**Standards Snapshot Date**: November 12, 2026

### Schema Snapshot

- Synchronized all 915 JSON schemas from OpenMetadata
  [`2.0.7-release`](https://github.com/open-metadata/OpenMetadata/releases/tag/2.0.7-release)
  at commit [`744c5236`](https://github.com/open-metadata/OpenMetadata/commit/744c5236bf840e131f091614450a7e892f877382).
- Compared with the 2.0.0 snapshot: 4 schemas added and 40 modified.

### Documentation

- Documented the allowed values of the Data Product `dataProductType`, `visibility` and `portfolioPriority` fields.
- Added missing enum values to the entity pages, including table, metric, data model, service, ingestion pipeline, change event and policy operation types.
- Synchronized the embedded Data Product schema and updated the port documentation to match the 2.0.7 API.

---

## Version 2.0.0

**Release Date**: August 24, 2026

### Schema Snapshot

- Synchronized all 911 JSON schemas from OpenMetadata
  [`2.0.0-release`](https://github.com/open-metadata/OpenMetadata/releases/tag/2.0.0-release)
  at commit [`6861999f`](https://github.com/open-metadata/OpenMetadata/commit/6861999f332b75ce46c5f01b31b71c71168314ba).
- Compared with the prior standards snapshot: 98 schemas added, 135 modified, and 3 removed.
- Compared with the official 1.13.4 release: 86 schemas added, 107 modified, and 3 removed.

### Major Additions

- First-class Tasks, Announcements, Activity Stream events, task form schemas, and governance intake forms.
- Context Center schemas for pages, files, folders, attachments, and reusable context memories.
- AI governance frameworks, framework controls, evidence audit reports, and related API contracts.
- Batch lineage hydration, service overview, data quality batch reporting, and async job contracts.
- New Omni, Prefect, SAP BW/4HANA, SAP S/4HANA, QuestDB, and SAP SuccessFactors connection schemas.
- Top-level LLM and embedding configuration plus Sentry configuration.

### Compatibility and Migration

- Added a complete [schema change inventory](schema-changes-2.0.md), including every synchronized file.
- Added the [1.13 → 2.0 breaking-change guide](../breaking-changes/index.md) covering APIs, search,
  collaboration, governance, data quality, lineage, ingestion, applications, platform configuration,
  security, and UI customization.
- Documented validation tightening, removed app configuration fields, Databricks Pipeline auth
  migration, semantic-search configuration relocation, profiler defaults, and MCP cursor paging.

### Semantic Standards

- Bumped the OpenMetadata ontology to 2.0.0.
- Extended the ontology, SHACL validation, and JSON-LD contexts for AI governance, Context Center,
  Tasks, Announcements, Activity Stream, and intake forms.

---

## Version 1.13.0

**Standards Snapshot Date**: April 23, 2026

- Synchronized 816 schemas from the OpenMetadata 1.13 branch.
- Added the LLM, MCP, AI application, AI governance policy, prompt template, agent execution,
  learning resource, and column context schema families.
- Extended the RDF ontology, SHACL shapes, and JSON-LD contexts for the 1.13 entity surface.

---

## Version 1.11.0

**Release Date**: November 2025

### Major Enhancements

#### Comprehensive API Documentation
- ✅ Added complete API operations for all major entities (200+ endpoints documented)
- ✅ Database entities: Table, Database, Schema with profiling and sample data operations
- ✅ Storage entities: Container, Directory, Spreadsheet, Worksheet with data model management
- ✅ Pipeline entities: Pipeline with task and status management operations
- ✅ Messaging entities: Topic with message schema management
- ✅ Dashboard entities: Dashboard and Chart with usage statistics
- ✅ ML entities: MLModel with features and hyperparameters management
- ✅ API entities: API Collection and Endpoint with authentication and rate limiting
- ✅ Governance entities: Glossary and Glossary Term with comprehensive metadata
- ✅ Data Quality entities: Test Case with incident management and dimension results

#### Enhanced Examples
- ✅ Comprehensive examples for all entity types
- ✅ Advanced examples: Multi-table lineage, ML pipelines, data products
- ✅ Real-world integration patterns
- ✅ API usage examples with curl and Python SDK
- ✅ Data quality suite examples

#### Documentation Improvements
- ✅ Updated logo to "OpenMetadata Standards" branding
- ✅ Enhanced navigation and organization
- ✅ Improved cross-references between entities
- ✅ Better code examples with realistic data

### API Operations Added

All API operations now include:
- List operations with filtering and pagination
- Full CRUD operations (Create, Read, Update, Delete)
- Entity-specific operations (schemas, profiling, status tracking)
- Version management
- Social features (followers, voting where applicable)
- Bulk operations
- Async operations for long-running tasks

### Breaking Changes
None - This is a documentation enhancement release.

### Migration Guide
No migration required. All existing schemas and APIs remain compatible.

---

## Version 1.0.0

**Release Date**: Initial Release

### Features
- 700+ JSON schemas
- RDF/OWL ontologies
- SHACL shapes
- JSON-LD contexts
- Comprehensive documentation
- Basic API reference

## Related Documentation
- [Getting Started](../getting-started/introduction.md)
