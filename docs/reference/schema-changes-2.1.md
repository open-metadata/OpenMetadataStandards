---
title: OpenMetadata 2.1 Schema Change Inventory
description: Complete file-level inventory, JSON Schema 2020-12 compatibility review, and breaking schema changes for the OpenMetadata Standards 2.1.1 snapshot.
---

# OpenMetadata 2.1 Schema Change Inventory

This page records the schema synchronization used for OpenMetadata Standards 2.1.1. It compares
the previous standards snapshot (OpenMetadata `2.0.7-release`) with OpenMetadata `2.1.1-release`.

## Provenance

| Item | Value |
|---|---|
| Upstream repository | [`open-metadata/OpenMetadata`](https://github.com/open-metadata/OpenMetadata) |
| Source branch | [`2.1`](https://github.com/open-metadata/OpenMetadata/tree/2.1/openmetadata-spec/src/main/resources/json/schema) |
| Release tag | [`2.1.1-release`](https://github.com/open-metadata/OpenMetadata/releases/tag/2.1.1-release) |
| Source commit | [`69b4f421`](https://github.com/open-metadata/OpenMetadata/commit/69b4f4211cb35ae92d48a50c3f1d3da073520db7) |
| Previous snapshot | [`2.0.7-release`](https://github.com/open-metadata/OpenMetadata/releases/tag/2.0.7-release) at [`744c5236`](https://github.com/open-metadata/OpenMetadata/commit/744c5236bf840e131f091614450a7e892f877382) |
| Snapshot contents | 1140 JSON Schema files |
| Full comparison | [`2.0.7-release...2.1.1-release`](https://github.com/open-metadata/OpenMetadata/compare/2.0.7-release...2.1.1-release) |

The snapshot contains **231 added**, **909 modified**, and **6 removed** schema files. Of the 909
modified files, **649** change only the JSON Schema dialect (see below) and **260** change content.

## Synchronization summary

The comparison ignores whitespace and key order. "Dialect only" means the file changes only its
`$schema` URL and, in some files, drops an `additionalItems: false` that had no effect.

| Area | Added | Content changed | Dialect only | Removed |
|---|---:|---:|---:|---:|
| API | 113 | 42 | 137 | 2 |
| Analytics | 0 | 1 | 10 | 0 |
| Attachments | 0 | 1 | 0 | 0 |
| Auth | 0 | 0 | 22 | 0 |
| Configuration | 5 | 14 | 32 | 0 |
| Data Insight | 0 | 4 | 17 | 0 |
| Email | 0 | 1 | 4 | 0 |
| Entity | 35 | 140 | 230 | 3 |
| Events | 12 | 7 | 10 | 0 |
| Governance | 10 | 7 | 25 | 0 |
| Jobs | 0 | 1 | 1 | 0 |
| Metadata Ingestion | 1 | 11 | 37 | 0 |
| Monitoring | 0 | 0 | 1 | 0 |
| SCIM | 0 | 0 | 1 | 0 |
| Search | 0 | 1 | 1 | 0 |
| Security | 1 | 6 | 24 | 0 |
| Settings | 0 | 1 | 0 | 0 |
| System | 5 | 1 | 12 | 0 |
| Tests | 2 | 5 | 7 | 0 |
| Types | 47 | 17 | 78 | 1 |
| **Total** | **231** | **260** | **649** | **6** |

## JSON Schema dialect: draft-07 → 2020-12

Every schema changes its `$schema` URL from `http://json-schema.org/draft-07/schema#` to
`https://json-schema.org/draft/2020-12/schema`. Draft versions apply some keywords differently, so
this snapshot was reviewed for changes in validation behavior:

| Check | Result |
|---|---|
| Validation keywords next to `$ref` | Draft-07 ignores keywords placed next to a `$ref`; 2020-12 applies them. No schema carried over from 2.0.7 has such a keyword. Two new schemas use one on purpose: `maxLength` on the `moduleIds` items of `api/data/installNativeOntologyPack.json` and `api/data/previewNativeOntologyPack.json`. |
| `additionalItems` | All 36 uses were removed. Every one sat next to a single-schema `items`, where draft-07 ignores `additionalItems`, so the removal does not change validation. |
| `definitions` and `$ref` paths | The schemas keep `definitions` (not `$defs`). Every `#/definitions/...` reference still resolves. |
| `dependencies` | **Not migrated.** `metadataIngestion/policyagentconfig/databasePolicyConfig.json` still uses the draft-07 `dependencies` keyword (`tableName` requires `schemaName`; `columnName` requires `tableName`). 2020-12 does not define `dependencies`, so a 2020-12 validator ignores this rule. In 2020-12 the rule is written as `dependentRequired`. Until upstream fixes it, enforce the rule in your client. |
| `format` | Both drafts treat `format` as an annotation by default. Behavior is unchanged. |

If you validate payloads with a generic JSON Schema library, select the 2020-12 dialect. Code
generated from the schemas (for example with jsonschema2pojo) keeps the same types, apart from the
content changes listed below.

## Breaking schema changes

The changes below can make a request or configuration that was valid against 2.0.7 fail
validation against 2.1.1. All affected schemas set `additionalProperties: false`, so a removed
property is rejected, not ignored.

### Collaboration: thread-based tasks removed

OpenMetadata 2.0 moved tasks to the standalone `entity/tasks/task.json` entity. 2.1 removes the
remaining thread-based task contract:

- Removed `api/feed/closeTask.json` and `api/feed/resolveTask.json`. Use `api/tasks/resolveTask.json`.
- `entity/feed/thread.json` removes the `task` and `taskDetails` properties, the `taskDetails`,
  `taskType`, and `threadTaskStatus` definitions, and the `Task` value of `threadType`.
- `api/feed/createThread.json` removes `taskDetails` and the `createTaskDetails` definition.
- `type/changeEventType.json` removes `taskCreated`, `taskUpdated`, `taskResolved`, `taskClosed`,
  `suggestionCreated`, `suggestionUpdated`, `suggestionAccepted`, `suggestionRejected`, and
  `suggestionDeleted`. Alerts and consumers that filter on these event types must move to the task
  entity's change events.

### Connectors

- **Delta Lake database connector removed.** `entity/services/connections/database/deltaLakeConnection.json`,
  `deltalake/metastoreConfig.json`, and `deltalake/storageConfig.json` are deleted, and `DeltaLake`
  is removed from `databaseServiceType`. `DeltaLake` is now a `tableType` value instead.
- **Sample data storage configuration removed.** `connectionBasicType.json` removes the
  `dataStorageConfig` and `sampleDataStorageConfig` definitions. The `sampleDataStorageConfig`
  property is removed from 31 database connection schemas, and from `databaseProfilerConfig` in
  `entity/data/database.json` and `databaseSchemaProfilerConfig` in
  `entity/data/databaseSchema.json`. Remove the field from service and profiler configurations.
- **Microsoft Fabric authentication.** `microsoftFabricConnection.json` replaces the required
  `clientSecret` with a required `authType`, which is one of
  `microsoftFabric/clientSecretAuthentication.json` or `microsoftFabric/certificateAuthentication.json`.

### Applications and settings

- `entity/applications/configuration/internal/dataRetentionConfiguration.json` adds the required
  `activityCommentsRetentionPeriod` (integer, minimum 0, default 0 = keep forever).
- `appMarketPlaceDefinition.json` and `createAppMarketPlaceDefinitionReq.json` remove `eventSubscriptions`.
- `type/workflowTriggerFields.json` is removed.

### Context memory

- `entity/context/contextMemory.json` and `api/context/createContextMemory.json` rename `status` to
  `entityStatus`. The new `entity/context/contextMemoryStatus.json` enum replaces the
  `memoryStatus` definition (`Draft`, `Active`, `Archived`) with `Draft`, `Approved`, `Archived`,
  `Superseded`, `Invalidated`, `Unprocessed`, `Deprecated`, and `Rejected`. `Active` is no longer
  a valid value; the closest replacement is `Approved`.

## Relaxed and restructured schemas

These changes accept everything 2.0.7 accepted, but they change where a definition lives. Code that
references the old definition paths, or generated types, must be updated.

- `configuration/authenticationConfiguration.json` no longer requires `jwtPrincipalClaims`, and adds
  `emailClaim` and `displayNameClaim`.
- `configuration/authorizerConfiguration.json` no longer requires `adminPrincipals`,
  `principalDomain`, or `enforcePrincipalDomain`, and adds `adminEmails`, `allowedEmailDomains`, and
  `botDomain`.
- `microStrategyConnection.json` no longer requires `username` and `password`. `athenaConnection.json`
  no longer requires `workgroup`.
- `glossaryTerm.json` moves the `conceptMapping` and `conceptMappingType` definitions to
  `type/conceptMapping.json`. The fields and required properties are unchanged.
- Qlik Sense certificate settings, SAP S/4HANA authentication, and SFTP authentication move from
  inline definitions to their own files (`qlikSense/certificatePath.json`,
  `qlikSense/certificateValues.json`, `sapS4Hana/basicAuth.json`, `sapS4Hana/oAuthCredentials.json`,
  `sftp/basicAuth.json`, `sftp/keyAuth.json`). The fields and required properties are unchanged.
- `api/rdf/sparqlResponse.json` moves binding values to the new `rdfTerm` definition, which follows
  the SPARQL 1.2 results format: it adds the `triple` term type and the `its:dir` direction field.

## Major additions

| Area | New schemas |
|---|---|
| Ontology management | `ontology`, `ontologyConcept`, `ontologyProperty`, `ontologyAxiom`, `ontologyChangeSet`, `ontologyRelease`, and `relationshipType` entities, with APIs for ontology packs, patterns, edit locks, releases, imports, mapping suggestions, and bulk jobs. |
| RDF and SPARQL | Custom ontologies, inference rules and reasoning jobs, saved SPARQL queries, an agent SPARQL API, RDF status, and SPARQL query settings. |
| Change requests and lifecycle | `governance/changeRequest/*` (change request, revision, approval decision, mutation operation, lifecycle event), workflow `lifecycleConfiguration`, entity lifecycle stages, and the `collectMetadataTask` workflow node. |
| Conversations and memory | `conversation` and `conversationReply` entities, memory extraction and approval, memory derivation, and memory conflict review tasks. |
| Metrics | `metricGroup` entity, metric parent and child hierarchy, and metric observability. |
| Data quality | `dataQualityDimension` entity, test case incident groups, and applied thresholds and error details on test case results. |
| Alerts | Alert catalog, alert capabilities, alert health, and destination health. |
| Connectors | Rill, Clickzetta, Databend, Data360 (database and pipeline), Neo4j, NATS, and Tableau (pipeline). A shared `serviceAttributes` schema is added to every service. |
| Platform | CDN, configuration source, startup checksum, and glossary settings; SSO test-login sessions; MCP OAuth clients. |

See the [Change Log](changelog.md) for the summary of this release.

## Added schemas (231)

### API

- `api/configuration/rdf/customOntology.json`
- `api/configuration/rdf/inferenceMaterializationResult.json`
- `api/configuration/rdf/inferenceRule.json`
- `api/configuration/rdf/inferenceRuleList.json`
- `api/configuration/rdf/inferenceRuleStatus.json`
- `api/context/approveExtractedMemories.json`
- `api/context/extractedMemoryApproval.json`
- `api/context/extractionAvailability.json`
- `api/data/acquireOntologyEditLock.json`
- `api/data/activateOntologyRelease.json`
- `api/data/applyOntologyChangeSet.json`
- `api/data/captureOntologyRelease.json`
- `api/data/createMetricGroup.json`
- `api/data/createOntology.json`
- `api/data/createOntologyAxiom.json`
- `api/data/createOntologyChangeSet.json`
- `api/data/createOntologyConcept.json`
- `api/data/createOntologyProperty.json`
- `api/data/createRelationshipType.json`
- `api/data/deleteOntologyResource.json`
- `api/data/glossaryTermRelationGraph.json`
- `api/data/glossaryTermRelationGraphEdge.json`
- `api/data/glossaryTermRelationGraphNode.json`
- `api/data/installNativeOntologyPack.json`
- `api/data/installOntologyPack.json`
- `api/data/instantiateOntologyPattern.json`
- `api/data/metricHierarchyContext.json`
- `api/data/metricHierarchyItem.json`
- `api/data/metricObservability.json`
- `api/data/nativeOntologyAssetCluster.json`
- `api/data/nativeOntologyDataGraph.json`
- `api/data/nativeOntologyDataGraphPage.json`
- `api/data/nativeOntologyDataGraphPageRequest.json`
- `api/data/nativeOntologyImportDetection.json`
- `api/data/nativeOntologyImportItem.json`
- `api/data/nativeOntologyImportPreview.json`
- `api/data/nativeOntologyImportSummary.json`
- `api/data/ontologyAssetCluster.json`
- `api/data/ontologyBulkJob.json`
- `api/data/ontologyBulkJobArguments.json`
- `api/data/ontologyBulkJobList.json`
- `api/data/ontologyBulkRequest.json`
- `api/data/ontologyBulkResultArtifact.json`
- `api/data/ontologyBulkSubmission.json`
- `api/data/ontologyBulkTemplate.json`
- `api/data/ontologyChangeSetCommand.json`
- `api/data/ontologyConceptDeleteImpact.json`
- `api/data/ontologyConceptQuery.json`
- `api/data/ontologyDataGraph.json`
- `api/data/ontologyDeleteResult.json`
- `api/data/ontologyDomainDraftRequest.json`
- `api/data/ontologyDomainDraftResult.json`
- `api/data/ontologyImpactReport.json`
- `api/data/ontologyImportResult.json`
- `api/data/ontologyInferenceExplanation.json`
- `api/data/ontologyInferenceExplanationRequest.json`
- `api/data/ontologyMappingSuggestion.json`
- `api/data/ontologyMappingSuggestionList.json`
- `api/data/ontologyMappingSuggestionRequest.json`
- `api/data/ontologyNaturalLanguageQueryRequest.json`
- `api/data/ontologyNaturalLanguageQueryResult.json`
- `api/data/ontologyPackInstallJob.json`
- `api/data/ontologyPackInstallJobArguments.json`
- `api/data/ontologyPackInstallPlan.json`
- `api/data/ontologyPackInstallResult.json`
- `api/data/ontologyPackList.json`
- `api/data/ontologyPackManifest.json`
- `api/data/ontologyPackSample.json`
- `api/data/ontologyPatternInstantiationResult.json`
- `api/data/ontologyPatternList.json`
- `api/data/ontologyPatternTemplate.json`
- `api/data/ontologyProfileReport.json`
- `api/data/ontologyRelationshipSuggestion.json`
- `api/data/ontologyRelationshipSuggestionList.json`
- `api/data/ontologyRelationshipSuggestionRequest.json`
- `api/data/ontologyReleaseDiff.json`
- `api/data/ontologyReleaseExportOptions.json`
- `api/data/ontologyReleaseReview.json`
- `api/data/ontologyReleaseReviewList.json`
- `api/data/ontologyReleaseStructureReport.json`
- `api/data/ontologyReleaseValidation.json`
- `api/data/ontologySummary.json`
- `api/data/ontologyValidationError.json`
- `api/data/ontologyWorkingDiff.json`
- `api/data/previewNativeOntologyImport.json`
- `api/data/previewNativeOntologyPack.json`
- `api/data/rdfEntityDiff.json`
- `api/data/updateOntologyChangeSet.json`
- `api/data/updateOntologyConceptBinding.json`
- `api/data/updateTermRelation.json`
- `api/domains/domainStyles.json`
- `api/feed/createConversation.json`
- `api/governance/entityLifecycleStages.json`
- `api/governance/overrideChangeRequest.json`
- `api/governance/withdrawChangeRequest.json`
- `api/lineage/lineageScene.json`
- `api/mcp/oauthClient.json`
- `api/rdf/agentSparqlError.json`
- `api/rdf/agentSparqlQuery.json`
- `api/rdf/agentSparqlResponse.json`
- `api/rdf/agentSparqlTripleTerm.json`
- `api/rdf/rdfInferenceStatus.json`
- `api/rdf/rdfReasoningCapabilities.json`
- `api/rdf/rdfReasoningJob.json`
- `api/rdf/rdfReasoningJobRequest.json`
- `api/rdf/rdfReasoningSnapshot.json`
- `api/rdf/rdfStatus.json`
- `api/rdf/savedSparqlQueries.json`
- `api/rdf/savedSparqlQuery.json`
- `api/rdf/sparqlTripleTerm.json`
- `api/services/ingestionPipelines/runIngestionPipelineForEntity.json`
- `api/tests/bundleSuiteBulkRemoveRequest.json`
- `api/tests/createDataQualityDimension.json`

### Configuration

- `configuration/cdnConfiguration.json`
- `configuration/configSourceConfiguration.json`
- `configuration/glossarySettings.json`
- `configuration/sparqlQuerySettings.json`
- `configuration/startupChecksums.json`

### Entity

- `entity/applications/configuration/internal/rdfInferenceAppConfig.json`
- `entity/context/contextMemoryStatus.json`
- `entity/context/memoryDerivation.json`
- `entity/data/metricGroup.json`
- `entity/data/ontology.json`
- `entity/data/ontologyAxiom.json`
- `entity/data/ontologyChangeSet.json`
- `entity/data/ontologyConcept.json`
- `entity/data/ontologyProperty.json`
- `entity/data/ontologyRelease.json`
- `entity/data/relationshipType.json`
- `entity/datacontract/odcs/odcsImportReport.json`
- `entity/feed/conversation.json`
- `entity/feed/conversationReply.json`
- `entity/services/connections/dashboard/qlikSense/certificatePath.json`
- `entity/services/connections/dashboard/qlikSense/certificateValues.json`
- `entity/services/connections/dashboard/rillConnection.json`
- `entity/services/connections/dashboard/sapS4Hana/basicAuth.json`
- `entity/services/connections/dashboard/sapS4Hana/oAuthCredentials.json`
- `entity/services/connections/database/clickzettaConnection.json`
- `entity/services/connections/database/data360Connection.json`
- `entity/services/connections/database/databendConnection.json`
- `entity/services/connections/database/microsoftFabric/certificateAuthentication.json`
- `entity/services/connections/database/microsoftFabric/clientSecretAuthentication.json`
- `entity/services/connections/database/neo4jConnection.json`
- `entity/services/connections/drive/sftp/basicAuth.json`
- `entity/services/connections/drive/sftp/keyAuth.json`
- `entity/services/connections/messaging/nats/basicAuth.json`
- `entity/services/connections/messaging/nats/nkeyAuth.json`
- `entity/services/connections/messaging/nats/tokenAuth.json`
- `entity/services/connections/messaging/natsConnection.json`
- `entity/services/connections/pipeline/data360PipelineConnection.json`
- `entity/services/connections/pipeline/tableauPipelineConnection.json`
- `entity/services/ingestionPipelines/pipelineServiceClientPlatform.json`
- `entity/services/serviceAttributes.json`

### Events

- `events/alertCatalog.json`
- `events/alertCatalogLabels.json`
- `events/alertCatalogSource.json`
- `events/alertEventInProgress.json`
- `events/alertGapWait.json`
- `events/alertHealth.json`
- `events/api/alertCapabilities.json`
- `events/api/alertCapabilitiesRequest.json`
- `events/api/alertConditionCapability.json`
- `events/api/alertSchedulingInfo.json`
- `events/api/alertSourceCapability.json`
- `events/destinationHealth.json`

### Governance

- `governance/changeRequest/approvalDecision.json`
- `governance/changeRequest/changeApplication.json`
- `governance/changeRequest/changeLifecycleEvent.json`
- `governance/changeRequest/changeRequest.json`
- `governance/changeRequest/changeRequestPreview.json`
- `governance/changeRequest/changeRevision.json`
- `governance/changeRequest/mutationOp.json`
- `governance/workflows/approvalOutcome.json`
- `governance/workflows/elements/nodes/automatedTask/collectMetadataTask.json`
- `governance/workflows/lifecycleConfiguration.json`

### Metadata Ingestion

- `metadataIngestion/bigQueryShardedTables.json`

### Security

- `security/credentials/tableauConnectedAppAuth.json`

### System

- `system/adoptDeploymentConfigRequest.json`
- `system/settingsSourceResponse.json`
- `system/testLoginCredentialsRequest.json`
- `system/testLoginSession.json`
- `system/testLoginStartRequest.json`

### Tests

- `tests/dataQualityDimension.json`
- `tests/testCaseIncidentGroup.json`

### Types

- `type/automationProposal.json`
- `type/bulkCreateResult.json`
- `type/conceptMapping.json`
- `type/conversationFilterType.json`
- `type/conversationSource.json`
- `type/memoryConflictReviewPayload.json`
- `type/memoryConflictReviewResolution.json`
- `type/metadataCompletionPayload.json`
- `type/nativeOntologyExportFormat.json`
- `type/ontologyAnnexRevision.json`
- `type/ontologyApprovalRule.json`
- `type/ontologyAssetConceptLinks.json`
- `type/ontologyChangeApplicationResult.json`
- `type/ontologyChangeOperation.json`
- `type/ontologyConceptBindings.json`
- `type/ontologyConceptBindingsResponse.json`
- `type/ontologyConceptType.json`
- `type/ontologyConfiguration.json`
- `type/ontologyDefinitionStatus.json`
- `type/ontologyEditLeaseToken.json`
- `type/ontologyEditLock.json`
- `type/ontologyExpression.json`
- `type/ontologyIri.json`
- `type/ontologyPackInstallation.json`
- `type/ontologyPackInstallationRecord.json`
- `type/ontologyPackModule.json`
- `type/ontologyPackModuleInstallation.json`
- `type/ontologyPackSource.json`
- `type/ontologyProfileViolation.json`
- `type/ontologyPublicationStatus.json`
- `type/ontologyReference.json`
- `type/ontologyRelationship.json`
- `type/ontologyReleaseChangeSummary.json`
- `type/ontologyReleaseEvent.json`
- `type/ontologyReleaseKindCounts.json`
- `type/ontologyReleaseMember.json`
- `type/ontologyReviewTarget.json`
- `type/ontologyState.json`
- `type/personaContextStatus.json`
- `type/rdfStatement.json`
- `type/rdfValidationReport.json`
- `type/relationshipTypeUsage.json`
- `type/schemaInferenceLimits.json`
- `type/semanticReference.json`
- `type/tableExecutionSource.json`
- `type/tableSharding.json`
- `type/termRelationMetadata.json`

## Removed schemas (6)

### API

- `api/feed/closeTask.json`
- `api/feed/resolveTask.json`

### Entity

- `entity/services/connections/database/deltaLakeConnection.json`
- `entity/services/connections/database/deltalake/metastoreConfig.json`
- `entity/services/connections/database/deltalake/storageConfig.json`

### Types

- `type/workflowTriggerFields.json`

## Schemas with content changes (260)

### API

- `api/ai/createAIApplication.json`
- `api/ai/createLLMModel.json`
- `api/ai/createMcpServer.json`
- `api/configuration/appConfiguration.json`
- `api/configuration/rdfConfiguration.json`
- `api/context/createContextMemory.json`
- `api/data/createContextFile.json`
- `api/data/createDataContract.json`
- `api/data/createGlossaryTerm.json`
- `api/data/createMetric.json`
- `api/data/createPage.json`
- `api/data/createTable.json`
- `api/data/updateColumn.json`
- `api/events/notificationTemplateSendRequest.json`
- `api/feed/createAnnouncement.json`
- `api/feed/createPost.json`
- `api/feed/createThread.json`
- `api/governance/createWorkflowDefinition.json`
- `api/handlebarsHelpers.json`
- `api/lineage/openlineage/openLineageResponse.json`
- `api/rdf/sparqlQuery.json`
- `api/rdf/sparqlResponse.json`
- `api/search/searchStats.json`
- `api/services/createApiService.json`
- `api/services/createDashboardService.json`
- `api/services/createDatabaseService.json`
- `api/services/createDriveService.json`
- `api/services/createLLMService.json`
- `api/services/createMcpService.json`
- `api/services/createMessagingService.json`
- `api/services/createMetadataService.json`
- `api/services/createMlModelService.json`
- `api/services/createPipelineService.json`
- `api/services/createSearchService.json`
- `api/services/createSecurityService.json`
- `api/services/createStorageService.json`
- `api/tasks/resolveTask.json`
- `api/teams/createTeam.json`
- `api/teams/createUser.json`
- `api/tests/createTestCase.json`
- `api/tests/createTestCaseResult.json`
- `api/tests/createTestDefinition.json`

### Analytics

- `analytics/webAnalyticEvent.json`

### Attachments

- `attachments/asset.json`

### Configuration

- `configuration/aiPlatformConfiguration.json`
- `configuration/authenticationConfiguration.json`
- `configuration/authorizerConfiguration.json`
- `configuration/elasticSearchConfiguration.json`
- `configuration/ldapConfiguration.json`
- `configuration/ldapTrustStoreConfig/customTrustManagerConfig.json`
- `configuration/llmConfiguration.json`
- `configuration/logStorageConfiguration.json`
- `configuration/logoConfiguration.json`
- `configuration/mcpConfiguration.json`
- `configuration/openLineageSettings.json`
- `configuration/opertionalConfiguration.json`
- `configuration/searchSettings.json`
- `configuration/slackAppConfiguration.json`

### Data Insight

- `dataInsight/custom/dataAssetType.json`
- `dataInsight/custom/dataInsightCustomChart.json`
- `dataInsight/dataInsightChart.json`
- `dataInsight/kpi/kpi.json`

### Email

- `email/smtpSettings.json`

### Entity

- `entity/ai/aiApplication.json`
- `entity/ai/aiFrameworkControl.json`
- `entity/ai/aiGovernanceFramework.json`
- `entity/ai/aiGovernancePolicy.json`
- `entity/ai/auditReport.json`
- `entity/ai/llmModel.json`
- `entity/ai/mcpServer.json`
- `entity/ai/promptTemplate.json`
- `entity/applications/app.json`
- `entity/applications/appRunRecord.json`
- `entity/applications/configuration/applicationConfig.json`
- `entity/applications/configuration/internal/dataRetentionConfiguration.json`
- `entity/applications/marketplace/appMarketPlaceDefinition.json`
- `entity/applications/marketplace/createAppMarketPlaceDefinitionReq.json`
- `entity/automations/queryRunnerRequest.json`
- `entity/automations/workflow.json`
- `entity/bot.json`
- `entity/classification/classification.json`
- `entity/classification/tag.json`
- `entity/context/contextMemory.json`
- `entity/data/apiCollection.json`
- `entity/data/apiEndpoint.json`
- `entity/data/chart.json`
- `entity/data/container.json`
- `entity/data/contextFile.json`
- `entity/data/contextFileContent.json`
- `entity/data/dashboard.json`
- `entity/data/dashboardDataModel.json`
- `entity/data/dataContract.json`
- `entity/data/database.json`
- `entity/data/databaseSchema.json`
- `entity/data/directory.json`
- `entity/data/file.json`
- `entity/data/folder.json`
- `entity/data/glossary.json`
- `entity/data/glossaryTerm.json`
- `entity/data/metric.json`
- `entity/data/mlmodel.json`
- `entity/data/page.json`
- `entity/data/pipeline.json`
- `entity/data/query.json`
- `entity/data/report.json`
- `entity/data/searchIndex.json`
- `entity/data/spreadsheet.json`
- `entity/data/storedProcedure.json`
- `entity/data/table.json`
- `entity/data/topic.json`
- `entity/data/worksheet.json`
- `entity/datacontract/contractValidation.json`
- `entity/datacontract/odcs/odcsDataContract.json`
- `entity/datacontract/semanticsValidation.json`
- `entity/datacontract/slaValidation.json`
- `entity/docStore/document.json`
- `entity/domains/dataProduct.json`
- `entity/domains/domain.json`
- `entity/events/notificationTemplate.json`
- `entity/feed/announcement.json`
- `entity/feed/thread.json`
- `entity/learning/learningResource.json`
- `entity/policies/accessControl/resourceDescriptor.json`
- `entity/policies/policy.json`
- `entity/services/apiService.json`
- `entity/services/connections/common/sslCertValues.json`
- `entity/services/connections/common/sslConfig.json`
- `entity/services/connections/connectionBasicType.json`
- `entity/services/connections/dashboard/lookerConnection.json`
- `entity/services/connections/dashboard/microStrategyConnection.json`
- `entity/services/connections/dashboard/qlikSenseConnection.json`
- `entity/services/connections/dashboard/sapS4HanaConnection.json`
- `entity/services/connections/dashboard/sigmaConnection.json`
- `entity/services/connections/dashboard/tableauConnection.json`
- `entity/services/connections/database/athenaConnection.json`
- `entity/services/connections/database/azureSQLConnection.json`
- `entity/services/connections/database/bigQueryConnection.json`
- `entity/services/connections/database/cassandraConnection.json`
- `entity/services/connections/database/clickhouseConnection.json`
- `entity/services/connections/database/cockroachConnection.json`
- `entity/services/connections/database/couchbaseConnection.json`
- `entity/services/connections/database/databricksConnection.json`
- `entity/services/connections/database/datalakeConnection.json`
- `entity/services/connections/database/db2Connection.json`
- `entity/services/connections/database/dorisConnection.json`
- `entity/services/connections/database/druidConnection.json`
- `entity/services/connections/database/exasolConnection.json`
- `entity/services/connections/database/greenplumConnection.json`
- `entity/services/connections/database/hiveConnection.json`
- `entity/services/connections/database/impalaConnection.json`
- `entity/services/connections/database/iometeConnection.json`
- `entity/services/connections/database/mariaDBConnection.json`
- `entity/services/connections/database/microsoftFabricConnection.json`
- `entity/services/connections/database/mongoDBConnection.json`
- `entity/services/connections/database/mssqlConnection.json`
- `entity/services/connections/database/mysqlConnection.json`
- `entity/services/connections/database/oracleConnection.json`
- `entity/services/connections/database/pinotDBConnection.json`
- `entity/services/connections/database/postgresConnection.json`
- `entity/services/connections/database/prestoConnection.json`
- `entity/services/connections/database/redshiftConnection.json`
- `entity/services/connections/database/sapHanaConnection.json`
- `entity/services/connections/database/sapSuccessFactorsConnection.json`
- `entity/services/connections/database/singleStoreConnection.json`
- `entity/services/connections/database/snowflakeConnection.json`
- `entity/services/connections/database/sqliteConnection.json`
- `entity/services/connections/database/starrocksConnection.json`
- `entity/services/connections/database/synapseConnection.json`
- `entity/services/connections/database/teradataConnection.json`
- `entity/services/connections/database/timescaleConnection.json`
- `entity/services/connections/database/trinoConnection.json`
- `entity/services/connections/database/unityCatalogConnection.json`
- `entity/services/connections/database/verticaConnection.json`
- `entity/services/connections/drive/sftpConnection.json`
- `entity/services/connections/llm/customLLMConnection.json`
- `entity/services/connections/llm/huggingFaceConnection.json`
- `entity/services/connections/llm/vertexAIConnection.json`
- `entity/services/connections/messaging/kafkaConnection.json`
- `entity/services/connections/messaging/redpandaConnection.json`
- `entity/services/connections/metadata/openMetadataConnection.json`
- `entity/services/connections/mlmodel/mlflowConnection.json`
- `entity/services/connections/pipeline/fivetranConnection.json`
- `entity/services/connections/pipeline/ssisConnection.json`
- `entity/services/connections/testConnectionDefinition.json`
- `entity/services/dashboardService.json`
- `entity/services/databaseService.json`
- `entity/services/driveService.json`
- `entity/services/ingestionPipelines/ingestionPipeline.json`
- `entity/services/llmService.json`
- `entity/services/mcpService.json`
- `entity/services/messagingService.json`
- `entity/services/metadataService.json`
- `entity/services/mlmodelService.json`
- `entity/services/pipelineService.json`
- `entity/services/searchService.json`
- `entity/services/securityService.json`
- `entity/services/storageService.json`
- `entity/tasks/task.json`
- `entity/teams/persona.json`
- `entity/teams/role.json`
- `entity/teams/team.json`
- `entity/teams/user.json`
- `entity/type.json`

### Events

- `events/api/createEventSubscription.json`
- `events/api/eventSubscriptionDiagnosticInfo.json`
- `events/api/eventsRecord.json`
- `events/api/testEventSubscriptionDestination.json`
- `events/api/typedEvent.json`
- `events/eventFilterRule.json`
- `events/eventSubscription.json`

### Governance

- `governance/intakeForm.json`
- `governance/workflows/elements/nodeSubType.json`
- `governance/workflows/elements/nodes/automatedTask/sinkConfig/gitSinkConfig.json`
- `governance/workflows/elements/nodes/userTask/userApprovalTask.json`
- `governance/workflows/elements/triggers/eventBasedEntityTrigger.json`
- `governance/workflows/workflowDefinition.json`
- `governance/workflows/workflowInstance.json`

### Jobs

- `jobs/backgroundJob.json`

### Metadata Ingestion

- `metadataIngestion/dashboardServiceMetadataPipeline.json`
- `metadataIngestion/databaseServiceAutoClassificationPipeline.json`
- `metadataIngestion/databaseServiceMetadataPipeline.json`
- `metadataIngestion/databaseServiceProfilerPipeline.json`
- `metadataIngestion/dbtconfig/dbtCloudConfig.json`
- `metadataIngestion/dbtconfig/dbtHttpConfig.json`
- `metadataIngestion/messagingServiceAutoClassificationPipeline.json`
- `metadataIngestion/pipelineServiceMetadataPipeline.json`
- `metadataIngestion/reverseIngestionPipeline.json`
- `metadataIngestion/storageServiceAutoClassificationPipeline.json`
- `metadataIngestion/storageServiceMetadataPipeline.json`

### Search

- `search/searchRequest.json`

### Security

- `security/client/oidcClientConfig.json`
- `security/client/openMetadataJWTClientConfig.json`
- `security/client/samlSSOClientConfig.json`
- `security/credentials/awsCredentials.json`
- `security/credentials/gcpValues.json`
- `security/ssl/validateSSLClientConfig.json`

### Settings

- `settings/settings.json`

### System

- `system/testLoginResult.json`

### Tests

- `tests/basic.json`
- `tests/dimensionResult.json`
- `tests/testCase.json`
- `tests/testCaseResolutionStatus.json`
- `tests/testDefinition.json`

### Types

- `type/aiContext.json`
- `type/basic.json`
- `type/bulkDeleteStaleRequest.json`
- `type/bulkOperationResult.json`
- `type/changeEventType.json`
- `type/csvImportResult.json`
- `type/customProperties/complexTypes.json`
- `type/customProperties/tableConfig.json`
- `type/descriptionUpdatePayload.json`
- `type/entityRelationship.json`
- `type/glossaryApprovalPayload.json`
- `type/personaContext.json`
- `type/personaContextDefinition.json`
- `type/status.json`
- `type/suggestionPayload.json`
- `type/tagUpdatePayload.json`
- `type/termRelation.json`

## Schemas with only the dialect change (649)

These files differ from 2.0.7 only by the `$schema` URL and, in some cases, the removal of a no-op `additionalItems: false`.

??? note "Show all 649 files"

    - `analytics/basic.json`
    - `analytics/reportData.json`
    - `analytics/reportDataType/aggregatedCostAnalysisReportData.json`
    - `analytics/reportDataType/entityReportData.json`
    - `analytics/reportDataType/rawCostAnalysisReportData.json`
    - `analytics/reportDataType/webAnalyticEntityViewReportData.json`
    - `analytics/reportDataType/webAnalyticUserActivityReportData.json`
    - `analytics/webAnalyticEventData.json`
    - `analytics/webAnalyticEventType/customEvent.json`
    - `analytics/webAnalyticEventType/pageViewEvent.json`
    - `api/addGlossaryToAssetsRequest.json`
    - `api/addTagToAssetsRequest.json`
    - `api/ai/aiGovernanceActivityResponse.json`
    - `api/ai/aiGovernanceBulkTriageRequest.json`
    - `api/ai/aiGovernanceBulkTriageResponse.json`
    - `api/ai/aiGovernanceDashboardResponse.json`
    - `api/ai/aiGovernanceIntakeChecksResponse.json`
    - `api/ai/aiGovernancePolicyStatusResponse.json`
    - `api/ai/aiGovernancePolicyViolationsResponse.json`
    - `api/ai/aiGovernanceTransitionRequest.json`
    - `api/ai/createAIFrameworkControl.json`
    - `api/ai/createAIGovernanceFramework.json`
    - `api/ai/createAIGovernancePolicy.json`
    - `api/ai/createAgentExecution.json`
    - `api/ai/createAuditReport.json`
    - `api/ai/createPromptTemplate.json`
    - `api/ai/forkAIGovernanceFrameworkRequest.json`
    - `api/ai/forkAIGovernanceFrameworkResponse.json`
    - `api/ai/frameworkCoverageResponse.json`
    - `api/analytics/createWebAnalyticEvent.json`
    - `api/attachments/createAsset.json`
    - `api/automations/createWorkflow.json`
    - `api/bulkAssets.json`
    - `api/bulkEntityPatch.json`
    - `api/classification/createClassification.json`
    - `api/classification/createTag.json`
    - `api/classification/createTagWithRecognizers.json`
    - `api/classification/loadTags.json`
    - `api/createBot.json`
    - `api/createEventPublisherJob.json`
    - `api/createType.json`
    - `api/data/bulkColumnUpdatePreview.json`
    - `api/data/bulkColumnUpdateRequest.json`
    - `api/data/bulkCreateTable.json`
    - `api/data/bulkUpdateContainer.json`
    - `api/data/bulkUpdateDashboard.json`
    - `api/data/bulkUpdateTable.json`
    - `api/data/bulkUpdateTopic.json`
    - `api/data/columnGridResponse.json`
    - `api/data/columnGroupUpdateRequest.json`
    - `api/data/createAPICollection.json`
    - `api/data/createAPIEndpoint.json`
    - `api/data/createChart.json`
    - `api/data/createContainer.json`
    - `api/data/createCustomProperty.json`
    - `api/data/createDashboard.json`
    - `api/data/createDashboardDataModel.json`
    - `api/data/createDatabase.json`
    - `api/data/createDatabaseSchema.json`
    - `api/data/createDirectory.json`
    - `api/data/createEntityProfile.json`
    - `api/data/createFile.json`
    - `api/data/createFolder.json`
    - `api/data/createGlossary.json`
    - `api/data/createMlModel.json`
    - `api/data/createPipeline.json`
    - `api/data/createQuery.json`
    - `api/data/createQueryCostRecord.json`
    - `api/data/createSearchIndex.json`
    - `api/data/createSpreadsheet.json`
    - `api/data/createStoredProcedure.json`
    - `api/data/createTableProfile.json`
    - `api/data/createTopic.json`
    - `api/data/createWorksheet.json`
    - `api/data/groupedColumnsResponse.json`
    - `api/data/loadGlossary.json`
    - `api/data/moveContextFileRequest.json`
    - `api/data/restoreEntity.json`
    - `api/data/searchColumnsRequest.json`
    - `api/dataInsight/createDataInsightChart.json`
    - `api/dataInsight/custom/createDataInsightCustomChart.json`
    - `api/dataInsight/kpi/createKpiRequest.json`
    - `api/docStore/createDocument.json`
    - `api/domains/createDataProduct.json`
    - `api/domains/createDomain.json`
    - `api/domains/dataProductPortsView.json`
    - `api/entityRelationship/entityRelationshipDirection.json`
    - `api/entityRelationship/esEntityRelationshipData.json`
    - `api/entityRelationship/relationshipRef.json`
    - `api/entityRelationship/searchEntityRelationshipRequest.json`
    - `api/entityRelationship/searchEntityRelationshipResult.json`
    - `api/entityRelationship/searchSchemaEntityRelationshipResult.json`
    - `api/events/createNotificationTemplate.json`
    - `api/events/notificationTemplateRenderRequest.json`
    - `api/events/notificationTemplateRenderResponse.json`
    - `api/events/notificationTemplateValidationRequest.json`
    - `api/events/notificationTemplateValidationResponse.json`
    - `api/feed/createSuggestion.json`
    - `api/feed/threadCount.json`
    - `api/governance/createIntakeForm.json`
    - `api/governance/createWorkflowInstanceState.json`
    - `api/learning/createLearningResource.json`
    - `api/lineage/addLineage.json`
    - `api/lineage/entityCountLineageRequest.json`
    - `api/lineage/esLineageData.json`
    - `api/lineage/hydrateLineageRequest.json`
    - `api/lineage/hydrateLineageResponse.json`
    - `api/lineage/lineageDirection.json`
    - `api/lineage/lineagePaginationInfo.json`
    - `api/lineage/nodeInformation.json`
    - `api/lineage/openlineage/openLineageBatchRequest.json`
    - `api/lineage/openlineage/openLineageDataset.json`
    - `api/lineage/openlineage/openLineageFacets.json`
    - `api/lineage/openlineage/openLineageRunEvent.json`
    - `api/lineage/searchLineageRequest.json`
    - `api/lineage/searchLineageResult.json`
    - `api/mcp/mcpSearchResponse.json`
    - `api/mcp/mcpToolDefinition.json`
    - `api/openMetadataServerVersion.json`
    - `api/policies/createPolicy.json`
    - `api/rdf/rdfReindexFailuresResponse.json`
    - `api/scim/scimGroup.json`
    - `api/scim/scimPatchOp.json`
    - `api/scim/scimUser.json`
    - `api/search/orphanCleanupResponse.json`
    - `api/search/previewSearchRequest.json`
    - `api/services/ingestionPipelines/createIngestionPipeline.json`
    - `api/services/servicesOverview.json`
    - `api/setOwner.json`
    - `api/tasks/bulkTaskOperation.json`
    - `api/tasks/createTask.json`
    - `api/tasks/createTaskComment.json`
    - `api/tasks/taskCount.json`
    - `api/teams/createPersona.json`
    - `api/teams/createRole.json`
    - `api/teams/preferences/appModePreference.json`
    - `api/teams/userPreferences.json`
    - `api/tests/bundleSuiteBulkAddRequest.json`
    - `api/tests/bundleSuiteBulkAddRequestBulkAll.json`
    - `api/tests/bundleSuiteBulkAddRequestBulkByIds.json`
    - `api/tests/createCustomMetric.json`
    - `api/tests/createLogicalTestCases.json`
    - `api/tests/createTestCaseResolutionStatus.json`
    - `api/tests/createTestSuite.json`
    - `api/tests/moveGlossaryTermRequest.json`
    - `api/validateGlossaryTagsRequest.json`
    - `api/voteRequest.json`
    - `auth/basicAuth.json`
    - `auth/basicLoginRequest.json`
    - `auth/changePasswordRequest.json`
    - `auth/createPersonalToken.json`
    - `auth/emailRequest.json`
    - `auth/emailVerificationToken.json`
    - `auth/generateToken.json`
    - `auth/impersonationRequest.json`
    - `auth/jwtAuth.json`
    - `auth/loginRequest.json`
    - `auth/logoutRequest.json`
    - `auth/passwordResetRequest.json`
    - `auth/passwordResetToken.json`
    - `auth/personalAccessToken.json`
    - `auth/refreshToken.json`
    - `auth/registrationRequest.json`
    - `auth/revokePersonalToken.json`
    - `auth/revokeToken.json`
    - `auth/serviceTokenEnum.json`
    - `auth/ssoAuth.json`
    - `auth/supportToken.json`
    - `auth/tokenRefreshRequest.json`
    - `configuration/adminOpsConfiguration.json`
    - `configuration/appsPrivateConfiguration.json`
    - `configuration/assetCertificationSettings.json`
    - `configuration/authConfig.json`
    - `configuration/changeEventConfiguration.json`
    - `configuration/dataQualityConfiguration.json`
    - `configuration/entityRulesSettings.json`
    - `configuration/eventHandlerConfiguration.json`
    - `configuration/fernetConfiguration.json`
    - `configuration/glossaryTermRelationSettings.json`
    - `configuration/jwtTokenConfiguration.json`
    - `configuration/kafkaEventConfiguration.json`
    - `configuration/ldapTrustStoreConfig/hostNameConfig.json`
    - `configuration/ldapTrustStoreConfig/jvmDefaultConfig.json`
    - `configuration/ldapTrustStoreConfig/trustAllConfig.json`
    - `configuration/ldapTrustStoreConfig/truststoreConfig.json`
    - `configuration/limitsConfiguration.json`
    - `configuration/lineageSettings.json`
    - `configuration/loginConfiguration.json`
    - `configuration/openLineageConfiguration.json`
    - `configuration/openMetadataBaseUrlConfiguration.json`
    - `configuration/opsConfig.json`
    - `configuration/pipelineServiceClientConfiguration.json`
    - `configuration/profilerConfiguration.json`
    - `configuration/securityConfiguration.json`
    - `configuration/sentryConfiguration.json`
    - `configuration/taskNotificationConfiguration.json`
    - `configuration/teamsAppConfiguration.json`
    - `configuration/testResultNotificationConfiguration.json`
    - `configuration/themeConfiguration.json`
    - `configuration/uiThemePreference.json`
    - `configuration/workflowSettings.json`
    - `dataInsight/custom/chartFunctions.json`
    - `dataInsight/custom/dataInsightCustomChartResult.json`
    - `dataInsight/custom/dataInsightCustomChartResultList.json`
    - `dataInsight/custom/formulaHolder.json`
    - `dataInsight/custom/lineChart.json`
    - `dataInsight/custom/summaryCard.json`
    - `dataInsight/dataInsightChartResult.json`
    - `dataInsight/kpi/basic.json`
    - `dataInsight/type/aggregatedUnusedAssetsCount.json`
    - `dataInsight/type/aggregatedUnusedAssetsSize.json`
    - `dataInsight/type/aggregatedUsedVsUnusedAssetsCount.json`
    - `dataInsight/type/aggregatedUsedVsUnusedAssetsSize.json`
    - `dataInsight/type/dailyActiveUsers.json`
    - `dataInsight/type/mostActiveUsers.json`
    - `dataInsight/type/mostViewedEntities.json`
    - `dataInsight/type/pageViewsByEntities.json`
    - `dataInsight/type/unusedAssets.json`
    - `email/emailRequest.json`
    - `email/emailTemplate.json`
    - `email/emailTemplatePlaceholder.json`
    - `email/templateValidationReponse.json`
    - `entity/activity/activityEvent.json`
    - `entity/activity/activityStreamConfig.json`
    - `entity/ai/agentExecution.json`
    - `entity/ai/mcpExecution.json`
    - `entity/applications/appExtension.json`
    - `entity/applications/configuration/external/automator/addCustomProperties.json`
    - `entity/applications/configuration/external/automator/addDataProductAction.json`
    - `entity/applications/configuration/external/automator/addDescriptionAction.json`
    - `entity/applications/configuration/external/automator/addDomainAction.json`
    - `entity/applications/configuration/external/automator/addOwnerAction.json`
    - `entity/applications/configuration/external/automator/addTagsAction.json`
    - `entity/applications/configuration/external/automator/addTermsAction.json`
    - `entity/applications/configuration/external/automator/addTestCaseAction.json`
    - `entity/applications/configuration/external/automator/addTierAction.json`
    - `entity/applications/configuration/external/automator/lineagePropagationAction.json`
    - `entity/applications/configuration/external/automator/mlTaggingAction.json`
    - `entity/applications/configuration/external/automator/propagationStopConfig.json`
    - `entity/applications/configuration/external/automator/removeCustomPropertiesAction.json`
    - `entity/applications/configuration/external/automator/removeDataProductAction.json`
    - `entity/applications/configuration/external/automator/removeDescriptionAction.json`
    - `entity/applications/configuration/external/automator/removeDomainAction.json`
    - `entity/applications/configuration/external/automator/removeOwnerAction.json`
    - `entity/applications/configuration/external/automator/removeTagsAction.json`
    - `entity/applications/configuration/external/automator/removeTermsAction.json`
    - `entity/applications/configuration/external/automator/removeTestCaseAction.json`
    - `entity/applications/configuration/external/automator/removeTierAction.json`
    - `entity/applications/configuration/external/automatorAppConfig.json`
    - `entity/applications/configuration/external/collateAIAppConfig.json`
    - `entity/applications/configuration/external/metadataExporterAppConfig.json`
    - `entity/applications/configuration/external/metadataExporterConnectors/bigQueryConnection.json`
    - `entity/applications/configuration/external/metadataExporterConnectors/databricksConnection.json`
    - `entity/applications/configuration/external/metadataExporterConnectors/redshiftConnection.json`
    - `entity/applications/configuration/external/metadataExporterConnectors/snowflakeConnection.json`
    - `entity/applications/configuration/external/metadataExporterConnectors/trinoConnection.json`
    - `entity/applications/configuration/internal/autoPilotAppConfig.json`
    - `entity/applications/configuration/internal/cacheWarmupAppConfig.json`
    - `entity/applications/configuration/internal/dataInsightsAppConfig.json`
    - `entity/applications/configuration/internal/dataInsightsReportAppConfig.json`
    - `entity/applications/configuration/internal/helloPipelinesConfiguration.json`
    - `entity/applications/configuration/internal/rdfIndexingAppConfig.json`
    - `entity/applications/configuration/internal/searchIndexingAppConfig.json`
    - `entity/applications/configuration/private/external/collateAIAppPrivateConfig.json`
    - `entity/applications/configuration/private/limits.json`
    - `entity/applications/createAppRequest.json`
    - `entity/applications/jobStatus.json`
    - `entity/applications/liveExecutionContext.json`
    - `entity/applications/mcp/mcpToolCallUsage.json`
    - `entity/applications/scheduledExecutionContext.json`
    - `entity/automations/response/queryRunnerResponse.json`
    - `entity/automations/testServiceConnection.json`
    - `entity/automations/testSparkEngineConnection.json`
    - `entity/column/dashboardDataModelColumn.json`
    - `entity/column/tableColumn.json`
    - `entity/data/article.json`
    - `entity/data/pageHierarchy.json`
    - `entity/data/queryCostRecord.json`
    - `entity/data/queryCostSearchResult.json`
    - `entity/data/quickLink.json`
    - `entity/datacontract/dataContractResult.json`
    - `entity/datacontract/qualityValidation.json`
    - `entity/datacontract/schemaValidation.json`
    - `entity/domains/odps/odpsDataProduct.json`
    - `entity/events/authentication/webhookBearerAuth.json`
    - `entity/events/authentication/webhookNoAuth.json`
    - `entity/events/authentication/webhookOAuth2Config.json`
    - `entity/events/webhook.json`
    - `entity/feed/assets.json`
    - `entity/feed/customProperty.json`
    - `entity/feed/description.json`
    - `entity/feed/domain.json`
    - `entity/feed/entityInfo.json`
    - `entity/feed/owner.json`
    - `entity/feed/suggestion.json`
    - `entity/feed/tag.json`
    - `entity/feed/taskFormSchema.json`
    - `entity/feed/testCaseResult.json`
    - `entity/policies/accessControl/resourcePermission.json`
    - `entity/policies/accessControl/rule.json`
    - `entity/policies/filters.json`
    - `entity/services/connections/api/openAPISchemaFilePath.json`
    - `entity/services/connections/api/openAPISchemaS3.json`
    - `entity/services/connections/api/openAPISchemaURL.json`
    - `entity/services/connections/api/restConnection.json`
    - `entity/services/connections/common/sslCertPaths.json`
    - `entity/services/connections/dashboard/customDashboardConnection.json`
    - `entity/services/connections/dashboard/domoDashboardConnection.json`
    - `entity/services/connections/dashboard/grafanaConnection.json`
    - `entity/services/connections/dashboard/hexConnection.json`
    - `entity/services/connections/dashboard/lightdashConnection.json`
    - `entity/services/connections/dashboard/metabaseConnection.json`
    - `entity/services/connections/dashboard/modeConnection.json`
    - `entity/services/connections/dashboard/omniConnection.json`
    - `entity/services/connections/dashboard/powerBIConnection.json`
    - `entity/services/connections/dashboard/powerBIReportServerConnection.json`
    - `entity/services/connections/dashboard/powerbi/azureConfig.json`
    - `entity/services/connections/dashboard/powerbi/bucketDetails.json`
    - `entity/services/connections/dashboard/powerbi/gcsConfig.json`
    - `entity/services/connections/dashboard/powerbi/s3Config.json`
    - `entity/services/connections/dashboard/qlikCloudConnection.json`
    - `entity/services/connections/dashboard/quickSightConnection.json`
    - `entity/services/connections/dashboard/redashConnection.json`
    - `entity/services/connections/dashboard/ssrsConnection.json`
    - `entity/services/connections/dashboard/supersetConnection.json`
    - `entity/services/connections/dashboard/thoughtSpotConnection.json`
    - `entity/services/connections/database/bigTableConnection.json`
    - `entity/services/connections/database/burstIQConnection.json`
    - `entity/services/connections/database/cassandra/cloudConfig.json`
    - `entity/services/connections/database/common/azureConfig.json`
    - `entity/services/connections/database/common/basicAuth.json`
    - `entity/services/connections/database/common/gcpCloudSqlConfig.json`
    - `entity/services/connections/database/common/iamAuthConfig.json`
    - `entity/services/connections/database/common/jwtAuth.json`
    - `entity/services/connections/database/common/noConfigAuthenticationTypes.json`
    - `entity/services/connections/database/customDatabaseConnection.json`
    - `entity/services/connections/database/databricks/azureAdSetup.json`
    - `entity/services/connections/database/databricks/databricksOAuth.json`
    - `entity/services/connections/database/databricks/personalAccessToken.json`
    - `entity/services/connections/database/datalake/azureConfig.json`
    - `entity/services/connections/database/datalake/gcsConfig.json`
    - `entity/services/connections/database/datalake/s3Config.json`
    - `entity/services/connections/database/domoDatabaseConnection.json`
    - `entity/services/connections/database/dremio/cloudAuth.json`
    - `entity/services/connections/database/dremio/softwareAuth.json`
    - `entity/services/connections/database/dremioConnection.json`
    - `entity/services/connections/database/dynamoDBConnection.json`
    - `entity/services/connections/database/epicConnection.json`
    - `entity/services/connections/database/glueConnection.json`
    - `entity/services/connections/database/informixConnection.json`
    - `entity/services/connections/database/microsoftAccessConnection.json`
    - `entity/services/connections/database/myDbConnection.json`
    - `entity/services/connections/database/questdbConnection.json`
    - `entity/services/connections/database/salesforceConnection.json`
    - `entity/services/connections/database/sapBw4HanaConnection.json`
    - `entity/services/connections/database/sapErpConnection.json`
    - `entity/services/connections/database/sapHana/sapHanaHDBConnection.json`
    - `entity/services/connections/database/sapHana/sapHanaSQLConnection.json`
    - `entity/services/connections/database/sasConnection.json`
    - `entity/services/connections/database/serviceNowConnection.json`
    - `entity/services/connections/database/ssasConnection.json`
    - `entity/services/connections/drive/customDriveConnection.json`
    - `entity/services/connections/drive/googleDriveConnection.json`
    - `entity/services/connections/drive/sharePointConnection.json`
    - `entity/services/connections/llm/anthropicConnection.json`
    - `entity/services/connections/llm/azureOpenAIConnection.json`
    - `entity/services/connections/llm/bedrockConnection.json`
    - `entity/services/connections/llm/ollamaConnection.json`
    - `entity/services/connections/llm/openAIConnection.json`
    - `entity/services/connections/mcp/mcpConnection.json`
    - `entity/services/connections/messaging/customMessagingConnection.json`
    - `entity/services/connections/messaging/kinesisConnection.json`
    - `entity/services/connections/messaging/pubSubConnection.json`
    - `entity/services/connections/messaging/pulsarConnection.json`
    - `entity/services/connections/messaging/saslMechanismType.json`
    - `entity/services/connections/metadata/alationConnection.json`
    - `entity/services/connections/metadata/alationSinkConnection.json`
    - `entity/services/connections/metadata/amundsenConnection.json`
    - `entity/services/connections/metadata/atlasConnection.json`
    - `entity/services/connections/metadata/collibraConnection.json`
    - `entity/services/connections/metadata/metadataESConnection.json`
    - `entity/services/connections/mlmodel/customMlModelConnection.json`
    - `entity/services/connections/mlmodel/sageMakerConnection.json`
    - `entity/services/connections/mlmodel/sklearnConnection.json`
    - `entity/services/connections/mlmodel/vertexaiConnection.json`
    - `entity/services/connections/pipeline/airbyte/basicAuth.json`
    - `entity/services/connections/pipeline/airbyte/oauthClientAuth.json`
    - `entity/services/connections/pipeline/airbyteConnection.json`
    - `entity/services/connections/pipeline/airflowConnection.json`
    - `entity/services/connections/pipeline/backendConnection.json`
    - `entity/services/connections/pipeline/customPipelineConnection.json`
    - `entity/services/connections/pipeline/dagsterConnection.json`
    - `entity/services/connections/pipeline/databricksPipelineConnection.json`
    - `entity/services/connections/pipeline/datafactoryConnection.json`
    - `entity/services/connections/pipeline/dbtCloudConnection.json`
    - `entity/services/connections/pipeline/domoPipelineConnection.json`
    - `entity/services/connections/pipeline/flinkConnection.json`
    - `entity/services/connections/pipeline/gluePipelineConnection.json`
    - `entity/services/connections/pipeline/kafkaConnectConnection.json`
    - `entity/services/connections/pipeline/kinesisFirehoseConnection.json`
    - `entity/services/connections/pipeline/matillion/matillionDPC.json`
    - `entity/services/connections/pipeline/matillion/matillionETL.json`
    - `entity/services/connections/pipeline/matillionConnection.json`
    - `entity/services/connections/pipeline/microsoftFabricPipelineConnection.json`
    - `entity/services/connections/pipeline/mulesoftConnection.json`
    - `entity/services/connections/pipeline/nifi/basicAuth.json`
    - `entity/services/connections/pipeline/nifi/clientCertificateAuth.json`
    - `entity/services/connections/pipeline/nifiConnection.json`
    - `entity/services/connections/pipeline/openLineageConnection.json`
    - `entity/services/connections/pipeline/openlineage/kafkaBrokerConfig.json`
    - `entity/services/connections/pipeline/openlineage/kinesisBrokerConfig.json`
    - `entity/services/connections/pipeline/prefect/cloudAuth.json`
    - `entity/services/connections/pipeline/prefect/serverAuth.json`
    - `entity/services/connections/pipeline/prefectConnection.json`
    - `entity/services/connections/pipeline/sapBw4HanaPipelineConnection.json`
    - `entity/services/connections/pipeline/snowplowConnection.json`
    - `entity/services/connections/pipeline/sparkConnection.json`
    - `entity/services/connections/pipeline/splineConnection.json`
    - `entity/services/connections/pipeline/stitchConnection.json`
    - `entity/services/connections/pipeline/wherescapeConnection.json`
    - `entity/services/connections/search/customSearchConnection.json`
    - `entity/services/connections/search/elasticSearch/apiAuth.json`
    - `entity/services/connections/search/elasticSearch/basicAuth.json`
    - `entity/services/connections/search/elasticSearchConnection.json`
    - `entity/services/connections/search/openSearchConnection.json`
    - `entity/services/connections/security/ranger/basicAuth.json`
    - `entity/services/connections/security/rangerConnection.json`
    - `entity/services/connections/serviceConnection.json`
    - `entity/services/connections/storage/adlsConnection.json`
    - `entity/services/connections/storage/customStorageConnection.json`
    - `entity/services/connections/storage/gcsConnection.json`
    - `entity/services/connections/storage/s3Connection.json`
    - `entity/services/connections/testConnectionResult.json`
    - `entity/services/ingestionPipelines/agentType.json`
    - `entity/services/ingestionPipelines/logStreamEvent.json`
    - `entity/services/ingestionPipelines/operationMetrics.json`
    - `entity/services/ingestionPipelines/operationMetricsBatch.json`
    - `entity/services/ingestionPipelines/pipelineServiceClientResponse.json`
    - `entity/services/ingestionPipelines/progressUpdate.json`
    - `entity/services/ingestionPipelines/reverseIngestionResponse.json`
    - `entity/services/ingestionPipelines/serviceProgressEvent.json`
    - `entity/services/ingestionPipelines/status.json`
    - `entity/services/serviceType.json`
    - `entity/teams/teamHierarchy.json`
    - `entity/utils/airflowRestApiConnection.json`
    - `entity/utils/common/accessTokenConfig.json`
    - `entity/utils/common/basicAuthConfig.json`
    - `entity/utils/common/gcpCredentialsConfig.json`
    - `entity/utils/common/mwaaAuthConfig.json`
    - `entity/utils/entitiesCount.json`
    - `entity/utils/servicesCount.json`
    - `entity/utils/supersetApiConnection.json`
    - `events/alertMetrics.json`
    - `events/emailAlertConfig.json`
    - `events/eventSubscriptionOffset.json`
    - `events/failedEvent.json`
    - `events/failedEventResponse.json`
    - `events/filterResourceDescriptor.json`
    - `events/statusContext.json`
    - `events/subscriptionResourceDescriptor.json`
    - `events/subscriptionStatus.json`
    - `events/testDestinationStatus.json`
    - `governance/workflows/elements/edge.json`
    - `governance/workflows/elements/nodeType.json`
    - `governance/workflows/elements/nodes/automatedTask/applyRecognizerFeedbackTask.json`
    - `governance/workflows/elements/nodes/automatedTask/checkChangeDescriptionTask.json`
    - `governance/workflows/elements/nodes/automatedTask/checkEntityAttributesTask.json`
    - `governance/workflows/elements/nodes/automatedTask/createAndRunAIAutomationTask.json`
    - `governance/workflows/elements/nodes/automatedTask/createAndRunIngestionPipelineTask.json`
    - `governance/workflows/elements/nodes/automatedTask/dataCompletenessTask.json`
    - `governance/workflows/elements/nodes/automatedTask/policyAgentTaskDefinition.json`
    - `governance/workflows/elements/nodes/automatedTask/rejectRecognizerFeedbackTask.json`
    - `governance/workflows/elements/nodes/automatedTask/rollbackEntityTask.json`
    - `governance/workflows/elements/nodes/automatedTask/runAppTask.json`
    - `governance/workflows/elements/nodes/automatedTask/setEntityAttributeTask.json`
    - `governance/workflows/elements/nodes/automatedTask/setEntityCertificationTask.json`
    - `governance/workflows/elements/nodes/automatedTask/setGlossaryTermStatusTask.json`
    - `governance/workflows/elements/nodes/automatedTask/sinkConfig/baseSinkConfig.json`
    - `governance/workflows/elements/nodes/automatedTask/sinkConfig/webhookSinkConfig.json`
    - `governance/workflows/elements/nodes/automatedTask/sinkTask.json`
    - `governance/workflows/elements/nodes/endEvent/endEvent.json`
    - `governance/workflows/elements/nodes/gateway/parallelGateway.json`
    - `governance/workflows/elements/nodes/startEvent/startEvent.json`
    - `governance/workflows/elements/nodes/userTask/createRecognizerFeedbackApprovalTask.json`
    - `governance/workflows/elements/triggers/noOpTrigger.json`
    - `governance/workflows/elements/triggers/periodicBatchEntityTrigger.json`
    - `governance/workflows/workflowInstanceState.json`
    - `jobs/enumCleanupArgs.json`
    - `metadataIngestion/apiServiceMetadataPipeline.json`
    - `metadataIngestion/application.json`
    - `metadataIngestion/applicationPipeline.json`
    - `metadataIngestion/dataInsightPipeline.json`
    - `metadataIngestion/databaseServiceQueryLineagePipeline.json`
    - `metadataIngestion/databaseServiceQueryUsagePipeline.json`
    - `metadataIngestion/dbtPipeline.json`
    - `metadataIngestion/dbtconfig/dbtAzureConfig.json`
    - `metadataIngestion/dbtconfig/dbtBucketDetails.json`
    - `metadataIngestion/dbtconfig/dbtGCSConfig.json`
    - `metadataIngestion/dbtconfig/dbtLocalConfig.json`
    - `metadataIngestion/dbtconfig/dbtS3Config.json`
    - `metadataIngestion/driveServiceMetadataPipeline.json`
    - `metadataIngestion/engine/nativeEngineConfig.json`
    - `metadataIngestion/engine/sparkEngineConfig.json`
    - `metadataIngestion/mcpServiceMetadataPipeline.json`
    - `metadataIngestion/messagingServiceMetadataPipeline.json`
    - `metadataIngestion/metadataToElasticSearchPipeline.json`
    - `metadataIngestion/mlmodelServiceMetadataPipeline.json`
    - `metadataIngestion/parserconfig/queryParserConfig.json`
    - `metadataIngestion/policyAgentPipeline.json`
    - `metadataIngestion/policyagentconfig/databasePolicyConfig.json`
    - `metadataIngestion/reverseingestionconfig/descriptionConfig.json`
    - `metadataIngestion/reverseingestionconfig/ownerConfig.json`
    - `metadataIngestion/reverseingestionconfig/tagsConfig.json`
    - `metadataIngestion/searchServiceMetadataPipeline.json`
    - `metadataIngestion/securityServiceMetadataPipeline.json`
    - `metadataIngestion/storage/containerMetadataConfig.json`
    - `metadataIngestion/storage/manifestMetadataConfig.json`
    - `metadataIngestion/storage/storageBucketDetails.json`
    - `metadataIngestion/storage/storageMetadataADLSConfig.json`
    - `metadataIngestion/storage/storageMetadataGCSConfig.json`
    - `metadataIngestion/storage/storageMetadataHttpConfig.json`
    - `metadataIngestion/storage/storageMetadataLocalConfig.json`
    - `metadataIngestion/storage/storageMetadataS3Config.json`
    - `metadataIngestion/testSuitePipeline.json`
    - `metadataIngestion/workflow.json`
    - `monitoring/eventMonitorProvider.json`
    - `scim/scimConfiguration.json`
    - `search/aggregationRequest.json`
    - `security/client/auth0SSOClientConfig.json`
    - `security/client/azureSSOClientConfig.json`
    - `security/client/customOidcSSOClientConfig.json`
    - `security/client/googleSSOClientConfig.json`
    - `security/client/oktaSSOClientConfig.json`
    - `security/credentials/accessTokenAuth.json`
    - `security/credentials/apiAccessTokenAuth.json`
    - `security/credentials/awsBaseConfig.json`
    - `security/credentials/azureCredentials.json`
    - `security/credentials/basicAuth.json`
    - `security/credentials/bitbucketCredentials.json`
    - `security/credentials/fabricCredentials.json`
    - `security/credentials/gcpCredentials.json`
    - `security/credentials/gcpExternalAccount.json`
    - `security/credentials/gitCredentials.json`
    - `security/credentials/githubCredentials.json`
    - `security/credentials/gitlabCredentials.json`
    - `security/credentials/kubernetesCredentials.json`
    - `security/sasl/saslClientConfig.json`
    - `security/secrets/secretsManagerClientLoader.json`
    - `security/secrets/secretsManagerConfiguration.json`
    - `security/secrets/secretsManagerProvider.json`
    - `security/securityConfiguration.json`
    - `security/ssl/verifySSLConfig.json`
    - `system/entityError.json`
    - `system/eventPublisherJob.json`
    - `system/indexingError.json`
    - `system/limitsResponse.json`
    - `system/securityValidationResponse.json`
    - `system/testLoginTokenRequest.json`
    - `system/ui/knowledgePanel.json`
    - `system/ui/navigationItem.json`
    - `system/ui/page.json`
    - `system/ui/tab.json`
    - `system/ui/uiCustomization.json`
    - `system/validationResponse.json`
    - `tests/assigned.json`
    - `tests/customMetric.json`
    - `tests/dataQualityReport.json`
    - `tests/dataQualityReportBatchRequest.json`
    - `tests/dataQualityReportBatchResponse.json`
    - `tests/resolved.json`
    - `tests/testSuite.json`
    - `type/aiCompliance.json`
    - `type/apiSchema.json`
    - `type/assetCertification.json`
    - `type/auditLog.json`
    - `type/bulkTaskOperationResult.json`
    - `type/changeEvent.json`
    - `type/changeSummaryMap.json`
    - `type/classificationLanguages.json`
    - `type/collectionDescriptor.json`
    - `type/contextRecognizer.json`
    - `type/contractExecutionStatus.json`
    - `type/csvDocumentation.json`
    - `type/csvErrorType.json`
    - `type/csvFile.json`
    - `type/customProperties/enumConfig.json`
    - `type/customProperty.json`
    - `type/customRecognizer.json`
    - `type/dailyCount.json`
    - `type/dataAccessRequestPayload.json`
    - `type/databaseConnectionConfig.json`
    - `type/domainUpdatePayload.json`
    - `type/dynamicSamplingConfig.json`
    - `type/entityHierarchy.json`
    - `type/entityHistory.json`
    - `type/entityLineage.json`
    - `type/entityProfile.json`
    - `type/entityReference.json`
    - `type/entityReferenceList.json`
    - `type/entityRelationship/nodeInformation.json`
    - `type/entityUsage.json`
    - `type/exactTermsRecognizer.json`
    - `type/filterPattern.json`
    - `type/function.json`
    - `type/genericTaskPayload.json`
    - `type/incidentResolutionPayload.json`
    - `type/include.json`
    - `type/jdbcConnection.json`
    - `type/layerPaging.json`
    - `type/lifeCycle.json`
    - `type/ownerConfig.json`
    - `type/ownershipUpdatePayload.json`
    - `type/paging.json`
    - `type/patternRecognizer.json`
    - `type/personaPreferences.json`
    - `type/piiEntity.json`
    - `type/pipelineExecutionTrend.json`
    - `type/pipelineExecutionTrendList.json`
    - `type/pipelineMetrics.json`
    - `type/pipelineObservability.json`
    - `type/pipelineObservabilityResponse.json`
    - `type/pipelineRuntimeTrend.json`
    - `type/pipelineRuntimeTrendList.json`
    - `type/pipelineSummary.json`
    - `type/predefinedRecognizer.json`
    - `type/profile.json`
    - `type/queryParserData.json`
    - `type/reaction.json`
    - `type/recognizer.json`
    - `type/recognizerFeedback.json`
    - `type/recognizerMetadata.json`
    - `type/recognizers/patterns.json`
    - `type/recognizers/regexFlags.json`
    - `type/regexMode.json`
    - `type/reviewPayload.json`
    - `type/samplingConfig.json`
    - `type/schedule.json`
    - `type/schema.json`
    - `type/staticSamplingConfig.json`
    - `type/tableQuery.json`
    - `type/tableUsageCount.json`
    - `type/tagLabel.json`
    - `type/tagLabelMetadata.json`
    - `type/tagLabelRecognizerMetadata.json`
    - `type/testCaseResolutionPayload.json`
    - `type/tierUpdatePayload.json`
    - `type/usageDetails.json`
    - `type/usageRequest.json`
    - `type/votes.json`
