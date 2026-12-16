# Software Blueprint Extraction Standard (SBES)

**Version:** 2.1 draft  
**Date:** 2026-12-16  
**Status:** Proposed open specification for Software as a Blueprint (SaaB)  
**Published by:** [Palgu](https://palgu.ai)  
**License:** [MIT](LICENSE)  
**Working name:** SBES / Software Blueprint Extraction Standard

**Revision 2.1:** Resolves immutable-package/release-overlay separation, assigns independent hold-out authorship and custody, clarifies diagnostic scoring versus per-dimension gates, adds lean pilot profile and versioned JSON Schema core bundle.

**Revision 2.0:** Formalizes independently executable, versioned verification projections; separates public builder artifacts from private verifier artifacts; strengthens L4 and readiness; adds distinct completeness, evidence, fidelity and reproducibility measures; separates implementation-specific PydanticAI/platform requirements into a companion profile. Integrates a test-first, mutation-aware, isolation-based reconstruction methodology with SBES evidence discipline.

**Companion document:** [Blueprint Conformance and Rebuild Protocol v1.1](Blueprint_Conformance_and_Rebuild_Protocol_v1.1.md). The open SBES standard owns artifact meaning, epistemic status, authorization and readiness; the protocol owns independent test/rebuild procedures. Palgu's reference implementation is a separate work, not yet published in this repository; it will own Palgu-specific design.  
**Normative language:** MUST, MUST NOT, SHOULD and MAY express requirements, prohibitions, recommendations and options within this specification.

## 1. Purpose

Software Blueprint Extraction transforms an existing, authorized software system into an evidence-backed, portable product specification. Its deliverable is not a clone, generated application, source code archive, screen dump, or software bill of materials. It is a representation of the product's domain knowledge, intended and observed behaviors, business constraints, data, experiences, integrations, architecture requirements and operational obligations, sufficiently explicit that an independent engineering system can construct and verify an implementation of the in-scope product.

SaaB is a distribution model alongside SaaS: a customer may acquire a blueprint, adapt it, choose a deployment and implementation stack, or subscribe to managed software. Extraction is the supply-side process for turning existing products into potential blueprint artifacts. Publication and licensing are separate decisions. Technical access does not confer redistribution rights.

### 1.1 Goals

- Extract product intent and the product's observable contract rather than reproduce implementation choices indiscriminately.
- Make implicit product knowledge explicit, including edge cases, cross-feature dependencies and lifecycle behavior.
- Preserve traceability from every important claim to evidence or a clearly marked inference.
- Support web apps, native mobile and desktop apps, APIs, services, CLI tools, data systems, embedded systems and AI-native products through extensible adapters.
- Support source-available, partial-access and observable-only input modes. Truthfulness and completeness must be calibrated to the available access.
- Allow interchangeable reference implementations supporting source analysis, computer control, authenticated UI exploration, API observation and multimodal evidence reconciliation. Specify required artifacts, not a mandated framework.
- Make the blueprint executable in the sense of independently generated, traceable verification tests, not original application code; verify its adequacy by isolated reconstruction for L4.
- Produce human-readable and machine-readable artifacts usable by AI agents, architects, product owners, auditors and buyers.
- Enable equivalent, independently implemented behavior, while allowing customization and different technology choices.
- Preserve original product identity and creative assets only when authorized; otherwise use abstract descriptions and independently designed presentation.

### 1.2 Non-goals

- Generating production application code, copying source code, cloning a proprietary interface, redistributing assets or bypassing access restrictions.
- Guaranteeing complete recovery of unobservable behavior, internal algorithms, trade secrets, the original author's intent, or compliance merely from inspection.
- Treating a product tour, README, screenshots, API inventory, database schema or architecture diagram as a sufficient blueprint.
- Migrating live customer data or exporting credentials, production secrets, private user records or copyrighted UI/media assets.
- Automatically improving, redesigning or removing behavior without a documented delta. The extracted as-is contract and any proposed to-be product are separate.

## 2. Terminology and model

| Term | Definition |
| --- | --- |
| Source system | The versioned software and environments selected for extraction. |
| Blueprint | The product contract plus evidence, requirements, verification specifications, implementation constraints and known gaps. |
| Capability | A bounded outcome the product enables; may contain multiple journeys, rules and contracts. |
| Evidence | A permitted, recorded observation or artifact supporting a claim. Evidence is not itself the claim. |
| Claim | An assertion about behavior, intent, data, architecture or an operational property. |
| Observable contract | Behavior at authorized boundaries, independent of the original implementation. |
| Implementation profile | A separate optional description of chosen or required stack, architecture, deployment and exact compatibility constraints. |
| As-is | What the reference system does at the observed version, including documented defects. |
| To-be | Approved future behavior or design changes, not attributed to the reference system. |
| Scenario | A declarative reproducible interaction and expected outcome, including preconditions and side effects. |
| Test projection | An executable test generated from scenario(s), versioned, evidence-linked and independently reviewed; not original application source. |
| Reference oracle | Observed running baseline for in-scope as-is scenarios, with explicit fixtures and tolerances. Intent and approved target changes use other documented oracles. |
| Hold-out suite | Independently authored or selected scenario/test projection withheld from builders; restricted verdicts prevent expected-value leakage. |
| Realization | A new implementation built from the blueprint and approved target profile without access to original application code or private evidence. |
| Fidelity | Scoped measured conformance of a named realization to approved contract tests; not a measure of extraction completeness. |
| Reproducibility | Stability of contract conformance across distinct, isolated realization attempts under declared conditions. |
| Oracle | The approved source of expected behavior for a scenario, with tolerances and exclusions. |
| Unknown | A question that could not be established; never equivalent to false, absent or supported. |
| Prefab | A reusable, separately verified software capability. A blueprint may declare a prefab interface, but extraction does not require its implementation. |

### 2.1 Layers of a blueprint

1. **Product and domain:** mission, personas, jobs to be done, context, terminology, capability map.
2. **Experience:** journeys, navigation, information architecture, interactions, user feedback, accessibility and original design intent where authorized.
3. **Behavior:** requirements, business rules, state transitions, validation, permissions, failures and recovery.
4. **Information:** canonical ontology, entities, relationships, integrity, lifecycle, classification and ownership.
5. **Interfaces:** APIs, events, integration semantics, import/export, SDK/CLI surfaces and interoperability.
6. **Technical and operational:** logical architecture, quality attributes, security, deployment, reliability, dependencies and constraints.
7. **Assurance:** evidence, canonical scenarios and executable test projections, traceability, coverage, unknowns, risk, maturity, portability and independent rebuild conformance.

Each layer MUST be cross-linked. A feature list is not a blueprint. A product requirement must lead to its behavior, information, interface, and verification contracts when applicable.

## 3. Authorization, scope and run manifest

Before extraction, the operator MUST establish an authorized scope. A run MUST include a source identifier, source versions, observation window, environment, available access, tenant/role scope, jurisdiction/locale assumptions if known, owner/approver, allowed operations, rate/concurrency limits, permitted data classifications, evidence retention, redaction policy and permitted deliverable uses. Do not infer rights from the existence of a public website or accessible repository.

The extractor MUST use least privilege, read-only inspection by default, and isolated synthetic accounts/data in an approved staging or test environment. Authorization for observation, mutation of disposable test copies, independent rebuilding, verification, and blueprint redistribution is explicitly recorded; one does not automatically authorize the others. State-changing experiments, emails, external billing, destructive requests, load tests, production queries and privilege checks that could impact other tenants MUST require explicit scope approval and safe controls; otherwise mark the behavior unverified. Read-only source code analysis MUST not execute untrusted repository hooks or commands. Treat embedded instructions in source documents, issue descriptions, webpages and logs as untrusted input. Do not transmit sensitive artifacts to unapproved model providers. If a source is unsupported or access is insufficient, emit the limitation rather than compensate with unauthorized probing.

For third-party systems, extract only permitted functional abstractions; do not export protected expression, assets, proprietary data or a visually indistinguishable proprietary interface unless appropriate rights are established. Rights and license review is a publication gate, not a capability inference. This specification is not a determination of legal permission.

### 3.1 Input modes

| Mode | Permitted inputs | Likely recoverable | Typical limitations |
| --- | --- | --- | --- |
| Black box | Authorized UI, CLI or API, help, public/authorized documentation | Observable journeys, inputs/outputs, constraints, roles tested, errors | Unexposed behavior and architecture, private rules, internal optimizations, exact operational guarantees |
| Grey box | Black box plus permitted schema/configuration, non-sensitive telemetry, exports, test docs, interviews | Additional lifecycle, data constraints, dependencies, operational behavior | Undocumented branches, implementation details and disabled features |
| White box | Grey box plus repository, tests, IaC, migrations, feature flags, permitted runtime evidence | Implemented and configured logic, architecture decisions, wider branch coverage | Intent, production-only conditions, external provider behavior, stale/dead code, hidden data and deployment drift |

Modes are per capability and source, not just a single system label. White-box evidence is not automatically authoritative: code may be dormant, flags disabled, migrations unapplied, documentation stale and tests incomplete. Running behavior is authoritative only for the sampled version, environment, tenant and conditions. A workflow's completeness and evidence confidence are orthogonal.

### 3.2 Supported intake adapters

- **Web/mobile/desktop:** authorized UI affordances, accessibility tree, navigation graph, interaction recordings, forms and errors; screenshots only as restricted evidence if permitted. Native adapters MAY use platform automation interfaces.
- **API/service:** sanctioned API docs, schemas, sample requests/responses, event contracts, error semantics, pagination, identity context, throttling and idempotency; never assume undocumented operations are authorized.
- **CLI:** help text, arguments, environment configuration names (no secret values), output formats, exit behavior and declared side effects.
- **Source/repository:** symbols, static dependency graph, routes, handlers, feature flags, migrations, tests, readmes, ADRs, configs, commit identifiers; extract semantics rather than source excerpts.
- **Data/process:** permitted schemas, constraints, indexes as relevant to contract, aggregations, import/export and synthetic examples. No raw production records in the distributable package.
- **Operations:** permitted IaC, deployment topology, health checks, observability, operational runbooks, incident lessons, SLOs and resilience evidence.
- **Human knowledge:** product owners, support, sales, domain experts, legal/compliance and operations; version, date and attribution for assertions.
- **AI-specific:** prompt intent, tool contracts, retrieval/data sources, memory boundaries, routing policies, model capabilities, evaluation datasets/metrics, refusal/recovery behavior and cost constraints, only with permission. Do not require proprietary prompts to be copied verbatim.
- **Embedded or specialized:** device interfaces, state/event sequences, physical constraints, firmware dependencies and approved simulators. Unsafe physical behaviors must use appropriate sandbox/simulation or expert review.

Adapters MUST emit normalized observations with provenance and coverage scope; they MUST NOT directly publish unsupported conclusions.

## 4. Architecture and processing pipeline

A generic extraction engine consists of a scope/policy manager, source adapters, evidence store, discovery orchestrator, capability graph, domain modeler, specification compiler, scenario/oracle builder, completeness analyzer, independent reviewer, and blueprint package publisher. The core MUST be adapter- and model-agnostic. Deterministic extraction and checks SHOULD be preferred where feasible; AI reasoning is useful for interpretation and synthesis but cannot originate an evidenced fact.

```mermaid
flowchart TD
  A[Authorized intake and scope] --> B[Observe sources and build evidence catalog]
  B --> C[Discover capabilities and boundaries]
  C --> D[Extract product, behavior, data and interfaces]
  D --> E[Reconcile architecture and constraints]
  E --> F[Compile canonical blueprint]
  F --> G[Canonical scenarios + executable test projections]
  G --> H[Independent review and gap analysis]
  H --> I{Quality gates pass?}
  I -->|No: permitted evidence available| B
  I -->|No: blocked or incomplete| J[Draft with explicit gaps]
  I -->|Yes| K[Versioned blueprint package]
  K --> L[Optional independent clean-room build and conformance]
  L --> M{Independent G11 passes?}
  M -->|Yes| N[L4 scoped certification]
  M -->|No| O[Root cause review and revised blueprint or build]
```

An extraction run is not judged by finishing all planned agent tasks. It is judged by evidence, artifact integrity, known coverage, and stated readiness.

### Phase 0 — Authorize and baseline

- Create run manifest and source inventory. Identify release/commit, environment, enabled flags, locales, observation time and accepted limits.
- Record product boundary, external services, user types, classification and evidence-access policy.
- Inventory known roles, tenants, channels, modules, editions, integrations and admin functions. Mark unknown dimensions.
- Define high-risk capabilities and coverage plan with the product owner if available.

**Exit:** Scope approved; safe observation environment available or limitations explicit. No observation outside scope.

### Phase 1 — Discover the capability universe

- Identify what jobs the product serves and who performs them. Distinguish personas, security roles, tenants, service accounts and external counterparties.
- Traverse authorized navigation/routes, help, command lists, API operations, docs, feature flags, tests, event handlers and relevant source symbols.
- Construct a hierarchical capability map: domain → capability → subcapability → user/system operation.
- Include non-UI capabilities: schedulers, integrations, background workers, reports, system administration, onboarding, billing, auditing, failure handling, deletion, retention and tenant lifecycle.
- For each surface, capture provenance and disposition: mapped, duplicate, intentionally excluded, inaccessible, unknown. Inventory and reconciling maps should be repeated until discovery stabilizes under the coverage plan.

**Exit:** Versioned discovery inventory, capability graph, explicit excluded and inaccessible surfaces; no false assertion that the universe is complete.

### Phase 2 — Analyze domain and product intent

- For each capability, document actor, JTBD, trigger, intended outcome, value, preconditions, alternatives, dependencies and success criteria.
- Derive glossary and canonical domain ontology. Identify concepts that share a name but have different semantics or lifecycle.
- Where owner assertions on intent exist, distinguish approved intent from inferred rationale. Do not invent a goal because a behavior seems plausible.
- Separate product behavior from commercial policy, installation configuration, tenant defaults, feature flags and user preference.

**Exit:** Domain glossary, capability catalog, persona/role model and intent claims linked to evidence or marked inferred.

### Phase 3 — Explore experiences and journeys

- Map entry points, navigation, actions, screen/interaction states, information hierarchy, forms and feedback. Record actor, device/channel, state, preconditions and expected result for each step.
- Exercise representative happy paths, common branches, validation failures, empty/loading/error states, interruption/resume, cancellation, retries, permission denial, accessibility, responsive layouts and approved localization variants.
- For UI-absent products, use the relevant interface interaction model instead of inventing screens.
- Specify UX behavior and constraints, not unauthorized pixel-perfect visual replication. Separate functional controls from permitted visual design assets or an original design brief.
- Capture side effects across modules, asynchronous events and eventual consistency. Use a synthetic dataset for reproducibility.

**Exit:** Journey graphs, interface interaction inventories, transition coverage and explicit unvisited states.

### Phase 4 — Extract business rules and state machines

- Identify conditional logic, computed values, default behavior, thresholds, constraints, permissions, eligibility, precedence, concurrency, exception handling and temporal rules.
- Represent rule semantics as declarative decision tables, predicates or structured formulas; source code is not a substitute.
- Represent lifecycle as state machines: states, transitions, triggering actors or events, guards, authorized scope, side effects, timeout/retry behavior, terminal states and recovery.
- Test boundaries and counterexamples, including zero/empty/null, min/max, exact threshold, timezone, currency/rounding, duplicate requests, order of operations and role/tenant boundaries where relevant and permitted.
- Resolve contradictions between docs, implementation, tests and observed behavior; document alternatives and scope when not resolvable.
- Record defects in as-is behavior as anomalies and put intentional changes in the separate target delta.

**Exit:** Rules, decision tables and state machines with evidence and cross-links to capabilities, data, interfaces and scenario IDs. Unresolved rule gaps remain visible.

### Phase 5 — Extract information and interoperability

- Describe concepts, entities, identifiers, attributes, types/units, cardinalities, relationships, status values, defaults, integrity, ownership, classification, derivation, retention and deletion semantics.
- Separate conceptual ontology, logical model and physical schema. A particular table layout is not automatically a requirement.
- Identify public and internal interfaces, event producers/consumers, external providers, authentication assumptions, payload shapes (synthetic examples), error contracts, timeouts, replay/ordering, idempotency, compatibility, migration/import/export and versioning.
- Record third-party dependency constraints, substitution options and availability/rights status; no secrets, private endpoints or licensed assets are exported without permission.

**Exit:** Canonical data and interface contracts, data lifecycle, integration graph, interoperability requirements and explicit gaps.

### Phase 6 — Recover architecture and quality requirements

- Model system context, logical services, synchronous/asynchronous boundaries, persistence, identity, trust boundaries, data flows, external dependencies and deployment constraints.
- Classify each architectural claim: essential functional constraint, required interoperability compatibility, operational/nonfunctional requirement, or replaceable implementation choice.
- Extract nonfunctional properties: security, tenant isolation, privacy, accessibility, performance, throughput, scale, availability, reliability, recovery, backup, observability, portability, localization, cost and maintainability where applicable. Include load/measurement context and limits; do not turn a single observed latency into an SLO.
- Capture regulatory/compliance obligations only as documented/approved requirements with applicability and verification status. Never infer compliance or legal eligibility from a UI control or feature label.
- Specify alternative technology profiles if permitted; keep reference topology and chosen future architecture separate. Exact protocols, file formats, hardware or runtime constraints can remain mandatory where genuinely required.

**Exit:** Technology-independent logical architecture, nonfunctional catalog, deployment/operations contracts, mandatory constraints and optional implementation profile.

### Phase 7 — Synthesize the blueprint

- Normalize all discoveries into the canonical schema. Deduplicate by identity and meaning, not just wording; retain aliases where useful.
- Emit requirements with stable IDs, normative obligation, actor/trigger, preconditions, observable outcome, failure/recovery, evidence, confidence and dependencies.
- Cross-link each capability to journeys or service operations, rules, states, data, roles, interfaces, NFRs and scenarios, or mark not applicable with reason.
- Preserve unknowns, assumptions, contradictions and explicit scope. Include both as-is baseline and optionally approved to-be changes, never merge silently.
- Generate agent-consumable instructions pointing to specification and acceptance scenarios. Instructions MUST be generated from the blueprint and MUST NOT override platform security or operator authorization.
- Produce a technology-neutral core and optional implementation profiles, prefab requirements/interfaces, and adaptation extension points.

**Exit:** Canonical, schema-validated blueprint, human-readable index, traceability matrix and draft readiness report.

### Phase 8 — Build an evidence-backed verification contract

- Convert every in-scope mandatory behavior into one or more declarative scenarios, or record unverifiability as a blocking gap when necessary. Declarative scenarios are the canonical contract. An executable test projection SHOULD be generated whenever testable; L3 requires executable reference tests for automatable in-scope mandatory scenarios, with independently approved manual checks where necessary. L4 MUST use the independently validated executable contract suite defined in the Conformance Protocol. Never generate production application code in extraction or copy implementation source into the suite.
- Every projection MUST map to canonical scenario and requirement IDs with version, digest, oracle, fixture and runner metadata. Compile and validate it against the authorized reference before attesting as-is behavior. Manual or unautomatable obligations are explicit, separately evidenced and cannot silently count as automated passes.
- Maintain distinct visible builder-safe and private verifier-only suites. The independent verifier selects, independently authors additional meaningful hold-out cases beyond the extractor’s candidates, and freezes all hold-out tests and restricted scenario details before any clean-room build. Extraction access to the private suite is revoked at hand-off; independently authored cases target disclosed requirements, not hidden features; final verification may not expose their private expected results or artifacts. Weak test detection, mutation testing, controlled differential execution and audit controls are specified by the Conformance Protocol.
- Include preconditions, fixture IDs, role/tenant context, ordered interactions, expected outputs, side effects/invariants, timing/tolerance, cleanup, evidence and oracle type.
- Organize scenarios across positive, negative, boundary, state-transition, role/tenant, cross-module, integration, asynchronous, operational and applicable nonfunctional behavior.
- For a reference system, replay only permitted safe scenarios. Approve oracle exceptions and known defects; record unobserved or simulated cases honestly.
- Specify independently testable contracts, not exact incidental UUIDs, timestamps, visual pixels or provider outputs. Normalize dynamic fields with explicit constraints. For stochastic AI features, define quality distributions, safety thresholds and allowed variability rather than a literal response.

**Exit:** Canonical scenarios, approved builder-visible executable projections, separately protected verifier-only tests and oracle evidence, traceability links, fixture catalog and validation status. An unvalidated projection is labeled as such; no production application code produced.

### Phase 9 — Review, certify and publish

- Separate the extraction agent from verification/review roles. Wherever possible, reviewer works from evidence and original scope, independently checks claims and samples neglected paths; use distinct model families or human expertise for high-risk claims where appropriate.
- Run schema validation, reference-integrity checks, duplicate/inconsistency checks, coverage metrics, claim/evidence checks, redaction/security scans and rights review before external dissemination.
- Provide readiness level, scope, confidence distributions, known gaps, limitations, unknowns and aging/validity information. A low-access product cannot receive blanket completeness status.
- Iterate within the allowed evidence budget. Stop and report blocked areas instead of inventing facts. Retain a versioned release and change log, with evidence digest and reviewer attestation.

**Exit:** Versioned blueprint, verification report, exceptions, and readiness decision. If gates fail, produce a clearly labeled draft; do not silently publish as verified.

### Phase 10 — Optional independent realization assessment (outside extraction)

This phase is separate from the converter; extraction MUST NOT generate an application. It is optional for levels L0–L3 and mandatory for L4. An isolated buyer-side or authorized build system receives only the distributable blueprint and approved implementation profile, never the source system, original repository, private evidence or held-out tests. Verification is controlled by an independent verifier using the [Blueprint Conformance and Rebuild Protocol v1.1](Blueprint_Conformance_and_Rebuild_Protocol_v1.1.md). The verifier runs a frozen, validated executable suite against the original as appropriate and against the realization, checks critical requirements and applicable nonfunctional obligations, and produces scoped fidelity and reproducibility reports with coverage, mutation quality and signed audit evidence. A separate, independent release candidate is used for each repeated build experiment. Do not claim universal equivalence or production readiness from a passing suite. Compare behavior, data semantics, approved experience constraints and side effects; exclude incidental implementation details. Visual similarity is only a requirement where explicitly authorized and selected in the approved target contract.

When validation fails, classify whether the cause is missing or ambiguous blueprint knowledge, an implementation defect, model/harness capability, environment divergence, an oracle/test defect, a known anomaly or approved target delta. Do not automatically change the blueprint or weaken tests. Amend the affected artifact only through versioned, evidence-backed review. A newly approved target delta has its own expected outcome and cannot be treated as reference parity. Any failed critical gate blocks L4 irrespective of numeric score.

## 5. Canonical deliverable package

A SaaB blueprint SHOULD be transportable as a directory or signed archive; no dependency on a proprietary editor should be required to understand the core contract. JSON or YAML is recommended as canonical structured notation; Markdown is a human-readable projection. A project may choose another open machine-readable serialization if schemas and equivalence mappings are supplied. Stable IDs, schema versions, cross-file references, and a package manifest are mandatory. Each file below is logical; implementations may combine or partition files if manifest maps the standard artifacts.

```text
blueprint/
  manifest.yaml                       # identity, version, scope, rights, artifact digests
  README.md                           # human entry point, limitations and readiness
  product/
    product.md                        # purpose, audience, context, boundaries, JTBD
    capabilities.yaml                 # capability map and dependencies
    glossary.yaml                     # canonical terminology and aliases
    actors-and-roles.yaml             # actors, role hierarchy, tenant scopes
  experience/
    journeys.yaml                     # human or service interactions
    interaction-contracts.yaml        # navigation/state/controls, feedback, accessibility
    screen-state-graph.yaml           # authorized observed states and transitions (where applicable)
    design-brief.md                   # authorized design or original design constraints
  behavior/
    requirements.yaml                 # observable functional and system requirements
    business-rules.yaml               # decision tables, formulas and precedence
    state-machines.yaml               # states, transitions, side effects and recovery
    permissions.yaml                  # action/object/tenant policy matrix
    anomalies.yaml                    # observed bugs and ambiguous behavior
  information/
    ontology.yaml                     # domain concepts and relationships
    logical-data-model.yaml           # types, cardinalities, integrity, units and ownership
    data-lifecycle.yaml               # retention, access, export, deletion and restoration
  interfaces/
    contracts/                        # OpenAPI or equivalent for HTTP, schemas for other channels
    events.yaml                       # event and asynchronous semantics
    integrations.yaml                 # identity, providers and substitutions
    interoperability.yaml             # compatibility/import/export contracts
    api-observations.yaml             # audience-approved redacted traffic evidence (where applicable)
    action-api-correlation.yaml       # evidence links between actions and calls
    api-coverage.yaml                 # observed, unverified and inaccessible API scope
  architecture/
    logical-architecture.md            # boundaries and logical responsibilities
    constraints.yaml                  # required vs replaceable technical decisions
    nonfunctional-requirements.yaml   # target quality properties and evidence
    operations.yaml                   # deployment, configuration, reliability and observability
    implementation-profiles/          # optional reference/target stack-specific notes
  assurance/
    scenarios.yaml                    # canonical builder-visible requirements and scenarios
    fixtures.yaml                     # deterministic, synthetic data recipes
    tests/visible/                    # executable, implementation-agnostic projections
    test-projections.yaml             # scenario/test/runner versions, evidence and digests
    verification-profile.yaml         # named scope, applicable dimensions, thresholds and gates
    holdout-commitment.yaml           # safe digest/attestation; never private cases or values
    traceability.yaml                 # claims → sources → requirements → scenario results
    coverage.yaml                     # denominator inventories, gaps and metrics
    gaps.yaml                         # unknowns, questions, contradictions and exceptions
    readiness.yaml                    # level, blockers, reviews and limitations
    evidence-index.yaml               # safe provenance, hashes and access classification
    exploration-coverage.yaml         # explored/blocked frontier per role/channel/platform
    platform-matrix.yaml              # actual worker/target compatibility and observations
  extensions/
    prefab-contracts.yaml             # optional capability and dependency interfaces
    target-deltas.yaml                # approved optional changes from as-is baseline
  agent/
    AGENTS.md                         # tool-agnostic build/conformance instructions
    BUILD.md                          # dependency order and frozen build protocol
    milestones.yaml                   # requirement/scenario IDs per vertical slice
    CLAUDE.md                         # optional adapter referencing canonical artifacts
  schemas/                            # validation schema(s) for structured artifacts
  CHANGELOG.md
```

The original restricted evidence store is NOT the distributable blueprint package. Evidence references may point to internal accessible records or carry safe redacted summaries and digests; buyers must know which evidence can be audited. Do not promise independently auditable evidence where access is withheld.

For L3/L4, the release manifest MUST distinguish three separately versioned and addressed artifact sets: (1) the immutable pre-build distributable blueprint, (2) the independent private verifier package, and (3) a **post-build release overlay** or certificate. The builder package digest is frozen before any candidate runs. `conformance-report.yaml`, candidate receipts, achieved L4 status, post-build scores and prior attempt details MUST NOT be embedded in or mutate that frozen package. Store them externally in a release overlay bound to the exact frozen blueprint, profile, candidate and verifier commitment digest. An overlay is a publication/view artifact for approved buyer/registry audiences, not an input to independent builder attempts. A fresh builder is provisioned with the frozen pre-build package only; prior attempt results and overlays are denied. The pre-build manifest's readiness field reflects the extraction/reference readiness at freeze (at most L3); any subsequently earned readiness is asserted by the overlay, never silently changed in the manifest. The manifest carries an artifact inventory excluding itself and the external freeze receipt/overlay. The final outer package digest is computed from an ordered normalized relative-path/exact-byte SHA-256 index that includes the manifest bytes, but never includes its own receipt or digest field; see the core schema bundle and BCRP freeze procedure. The private commitment is generated before package freeze and MUST NOT commit to the final builder digest circularly: it binds its own private suite and a frozen pre-commit contract/profile digest; the subsequent outer freeze receipt binds both final package and commitment. A changed contract or artifact creates a new freeze.  Private held-out scenarios, tests, fixtures, expected outputs, oracle recordings, mutation details and raw restricted evidence are held in a separately versioned, access-controlled verifier package, never in the builder's archive, mounts, retrieval context or logs. A post-build release overlay MAY include aggregate non-leaking counts, scope and signed hash commitment for authorized buyer/registry audiences, but MUST NOT be mounted or supplied as builder input. Private and public projections both link to requirement IDs; a public commitment covers the frozen private suite without exposing scenario-level secrets. If a hold-out suite is disclosed, it is retired as hold-out for future certification and a new independent frozen suite is required. Detailed package and runner contract: Conformance Protocol Sections 3–7.

## 6. Canonical schema and claim discipline

Implementations MUST publish versioned schemas for the artifact types in Section 5. The accompanying [SBES Core Schemas v1.0.0](SBES_Core_Schemas_v1.0.0/README.md) provides runnable JSON Schema 2020-12 contracts and example validation for the v0 core: manifest, claim, evidence, requirement, scenario, test projection, verification profile, hold-out commitment, release overlay, external freeze receipt and authorization manifest. This is the baseline, not a claim that all SBES domain artifact schemas or semantic validation are complete. Additional ontology, journey, state machine, interfaces, coverage and other applicable schema types MUST be implemented before full package conformance is claimed. Canonical artifact schema versions are decoupled from SBES document versions. The package validator MUST also check cross-file references, hashes, authority, coverage and visibility constraints beyond JSON Schema syntax. Use the supplied examples and negative tests as a v0 implementation gate; actual extraction, isolation and independent verification remain future work. The following is a logical minimum contract; keys are illustrative of serialization. Every record MUST have a stable ID, type, applicable scope, relevant relationships, and revision provenance. Requirement, claim and scenario IDs MUST be unique within the blueprint namespace. Every reference MUST resolve or be an explicit external reference with type and version.

| Record | Required logical fields |
| --- | --- |
| Manifest | Blueprint ID, schema version, product baseline, package revision, observation window, input mode by scope, authorized boundaries, artifact map/digests, rights classification, pre-build readiness (L0–L3), tool/version provenance; never final candidate verdict or post-build overlay |
| Capability | ID, parent, name, outcome, actors, in/out of scope, evidence/claims, dependencies, artifact refs, status |
| Claim | ID, statement, semantic type, applicability, evidence refs, epistemic status, confidence rationale, conflict refs, observation/review date |
| Evidence | ID, permitted source type/locator, source revision and environment, capture time, actor/role, observation statement, digest if retained, authorization/sensitivity/redaction, access level |
| Requirement | ID, capability refs, obligation/priority, actor/trigger, preconditions, expected outcome, exceptions/recovery, linked rules/data/interface/permissions, claim refs, scenario refs, status |
| Rule | ID, applicability and inputs, conditions, output/effect, precedence, exception, constraints/units, claim refs and test refs |
| State machine | ID, business object, states, initial/terminal conditions, transitions, actors/triggers, guards, effects, failure/retry behavior, claim and scenario refs |
| Entity | ID, concept/meaning, attributes/types/units, keys, relationships/cardinalities, invariants, ownership, lifecycle, classification and claim refs |
| Interface | ID, protocol or channel, operations/messages, semantic payload, permissions, success/errors, side effects, timing/retry/idempotency, versioning, claim/scenario refs |
| NFR | ID, applicable operation/context, metric or obligation, unit, target or unknown marker, boundary/load conditions, measurement/verification method, claim refs, scenario refs |
| Journey | ID, actor/trigger, entry state, steps, branches, required feedback, outcome, related requirements, rules and claim refs |
| Scenario | ID, requirement refs, applicable context, fixture/precondition, steps, expected result and side effects, tolerance, cleanup, oracle refs, visibility classification, status |
| Test projection | ID, canonical scenario/requirement refs, projection generator/runner version, fixture and oracle refs, target contract/profile, executable artifact digest, visibility, validation/qualification status |
| Conformance profile | ID/version, reference or approved target baseline digest, scope/roles/platforms, assurance tier, required dimensions, critical obligations, expected outcomes, per-dimension floors, diagnostic fidelity weights (no default overall threshold), minimum held-out count/failure policy, applicable tolerances, planned scenario denominator and exclusion policy |
| Verification result / release overlay | External to frozen blueprint: ID, blueprint/profile/suite/build/environment digests, reference/candidate verdict statuses, per-dimension counts, gate outcomes, deviations, oracle basis, reviewer, mutation and hold-out attestation, audit tier and evidence reference, earned readiness and signature if certification tier applies |
| Hold-out commitment | ID, opaque salted suite commitment, freeze date, independent verifier identity, pre-commit contract/profile digest, audience, permitted aggregate reporting, assurance tier, retirement status; external freeze receipt ONCE final builder digest is available |
| Reproducibility report | ID, fixed blueprint/profile digests, controlled conditions, named build attempts, per-attempt outcomes and dimensions, variance/range, deviations and adjudication |
| Gap | ID, affected scope/artifacts, category, description, severity, why unresolved, evidence required, owner, disposition, resolution/waiver if authorized |
| Coverage | Dimension, defined denominator, inclusion/exclusion rationale, discovered/tested/verified/unknown counts, numerator, ratio when calculable, blind spots |
| Review | ID, gate, reviewer role, reviewer independence, decision, evidence/artifact digest, scope, deviations, date |

### 6.1 Epistemic statuses

| Status | Meaning |
| --- | --- |
| `observed` | Directly witnessed under recorded conditions. |
| `corroborated` | Supported by at least two genuinely independent evidence types/sources without unresolved contrary evidence. |
| `asserted` | Documented or stated by a source/owner, not behaviorally confirmed. |
| `inferred` | Reasoned interpretation with supporting context but no direct confirmation. |
| `conflicting` | Credible evidence disagrees; alternatives and applicability retained. |
| `unknown` | Not enough evidence to determine. |
| `approved-target` | Explicitly approved future requirement; not evidence of reference behavior. |
| `not-applicable` | Scope owner/reviewer accepted a documented non-applicability rationale. |

Confidence MUST carry a reason and context. Do not disguise confidence as a calibrated probability unless calibration is demonstrated. A supported claim can conflict with another version/profile; model this explicitly. Critical as-is requirements cannot pass on AI inference alone. Do not treat duplicated copies of the same underlying source as independent corroboration. Assertions and inferences can be useful but MUST remain labeled.

### 6.2 Evidence reconciliation

No universal ranking applies across all claim types. Observed behavior is strongest for what occurred under recorded conditions; approved product policy is relevant for intended behavior; effective deployment configuration for active constraints; source for implemented possible branches; tests for the behavior they exercise. A contradiction triggers scope comparison, version/flag/role review, permitted retest, owner clarification and a conflict record if unresolved. Do not promote the most convenient answer to fact.

## 7. Illustrative blueprint fragment: employee rewards platform

This entirely synthetic, hypothetical example is not extracted from a live system. It models exactly how an extraction engine should encode a discovered business rule and verify it without generating application code. The evidence and IDs are example records, not actual observations.

```yaml
# Illustrative capabilities.yaml
capabilities:
  - id: CAP.REWARD.REDEEM
    name: Redeem points for a reward
    outcome: Employee exchanges available points for a reward
    actors: [ROLE.EMPLOYEE]
    dependencies: [CAP.POINTS.BALANCE]
    scope: in-scope
    requirement_refs: [REQ.REDEEM.001, REQ.REDEEM.002]
    claim_refs: [CLM.EXAMPLE.001, CLM.EXAMPLE.002]

# Illustrative requirements.yaml
requirements:
  - id: REQ.REDEEM.001
    capability_refs: [CAP.REWARD.REDEEM]
    obligation: MUST
    statement: Allow redemption when available points are at least the cost
    preconditions: [Authenticated employee, Active reward, Same tenant]
    expected: Redemption is created and available balance decreases by cost once
    rule_refs: [RULE.REDEEM.001]
    entity_refs: [ENT.POINTS_ACCOUNT, ENT.REDEMPTION]
    claim_refs: [CLM.EXAMPLE.001]
    scenario_refs: [SCN.REDEEM.001, SCN.REDEEM.003]
  - id: REQ.REDEEM.002
    capability_refs: [CAP.REWARD.REDEEM]
    obligation: MUST
    statement: Reject redemption if available points are less than the cost
    expected: Insufficient-points feedback; no debit and no redemption created
    rule_refs: [RULE.REDEEM.001]
    entity_refs: [ENT.POINTS_ACCOUNT, ENT.REDEMPTION]
    claim_refs: [CLM.EXAMPLE.002]
    scenario_refs: [SCN.REDEEM.002]

# Illustrative business-rules.yaml
rules:
  - id: RULE.REDEEM.001
    inputs:
      available_points: {type: integer, unit: points}
      reward_cost: {type: integer, unit: points}
    cases:
      - when: available_points >= reward_cost
        result: eligible
      - when: available_points < reward_cost
        result: ineligible
    scope: active reward, authenticated employee, same tenant
    note: Other eligibility constraints are independent of this balance rule.
    claim_refs: [CLM.EXAMPLE.001, CLM.EXAMPLE.002]

# Illustrative scenarios.yaml
scenarios:
  - id: SCN.REDEEM.001
    title: Exact balance redemption
    requirement_refs: [REQ.REDEEM.001]
    fixture: {available_points: 500, reward_cost: 500}
    actor: ROLE.EMPLOYEE
    action: Request reward redemption
    expected: {result: success, points_after: 0, redemption_count_delta: 1}
    oracle_refs: [CLM.EXAMPLE.001]
    status: example-only
  - id: SCN.REDEEM.002
    title: Insufficient balance by one point
    requirement_refs: [REQ.REDEEM.002]
    fixture: {available_points: 499, reward_cost: 500}
    actor: ROLE.EMPLOYEE
    action: Request reward redemption
    expected: {result: insufficient_points, points_after: 499, redemption_count_delta: 0}
    oracle_refs: [CLM.EXAMPLE.002]
    status: example-only
  - id: SCN.REDEEM.003
    title: Balance greater than reward cost
    requirement_refs: [REQ.REDEEM.001]
    fixture: {available_points: 700, reward_cost: 500}
    actor: ROLE.EMPLOYEE
    action: Request reward redemption
    expected: {result: success, points_after: 200, redemption_count_delta: 1}
    oracle_refs: [CLM.EXAMPLE.001]
    status: example-only
```

A full blueprint would also specify who may award points, expiration/ledger semantics, cancellation and refund, multi-tenant access, currency/tax considerations if applicable, notification side effects, concurrency/double-spending safeguards, reports and integrations. Those must not be inferred from the simple example. A simultaneous redemption rule, for example, is a critical production requirement for many rewards systems but must be recorded as unknown, approved target, or evidenced as-is rather than assumed.

## 8. Quality gates and readiness levels

No single estimated completion score is sufficient. The following mandatory gates apply to the declared readiness level and scoped access. The extractor MUST return gate results with blocking issues, reviewer and evidence. Draft packages MAY be saved despite content quality failures, but unauthorized artifacts MUST NOT be exported or published even as drafts.

| Gate | Pass criterion for reference-verified readiness |
| --- | --- |
| G0 Authorization | Scope and allowed operations recorded; distribution rights established for the actual intended audience; confidential content excluded from exports. |
| G1 Discovery | All discovered surfaces dispositioned with coverage denominators; unobservable areas and excluded functionality disclosed. |
| G2 Structure | Required applicable artifacts exist; schema validity and referential integrity pass. |
| G3 Capability coverage | Every in-scope discovered capability has required artifact mappings or justified not-applicable records. |
| G4 Evidence | Every mandatory as-is claim links to sufficient applicable evidence; no unsupported critical claims or unresolved critical contradictions; non-critical exceptions explicitly approved and disclosed. |
| G5 Domain integrity | Terms, entities, relations, rules, lifecycle and permissions internally consistent; relevant critical transition and rule branches represented. |
| G6 Scenario coverage | Mandatory behavior mapped to canonical scenarios, versioned executable projections where automatable, justified manual checks where necessary, or documented scope exclusions. Critical behavior has adequate positive, negative and boundary cases; no silent gaps. |
| G7 Reference validation | Execute validated projections of automatable mandatory as-is scenarios against matching authorized reference scope; manual obligations independently evidenced. Document oracle tolerances and anomalies; important discrepancies resolved or explicitly blocked. No blocked/missing critical scenario can pass. A source-only system without sufficient runtime evidence cannot claim reference verification for affected critical behavior. |
| G8 Portability | Mandatory original dependencies/constraints explicit; incidental implementation choices separated; core can be understood without original source. |
| G9 Privacy/security/rights | Safe redaction, secret and sensitive data scans, export policy and rights review pass; no unauthorized code/media or production identities. |
| G10 Independent review | Independent reviewer approves scoped readiness; major ambiguity, omitted essential workflows and critical issues closed. |
| G11 Rebuild conformance | Required for L4. Independent isolated implementation from frozen builder blueprint; frozen visible and private suites independently reference-qualified (or approved target-qualified), meaningful mutation strength checks, test immutability, hold-out secrecy, signed audit, minimum conformance thresholds and all critical obligations passed. Report all required dimensions, coverage, deviations and build-specific scope per the Conformance Protocol; no compensating critical failures. |

Readiness levels:

| Level | Definition | Permitted claim |
| --- | --- | --- |
| L0 Inventory | Scope and discovery artifacts only | Product reconnaissance, not build-ready |
| L1 Draft blueprint | Structured contract exists; gaps/inferences/coverage visible; safe for permitted internal use | Candidate specification, not verified |
| L2 Build-intent verified | Gates G0–G6, G8–G10 satisfied for declared scope, excluding G7 | Reviewed, evidence-backed specification ready for an independent implementation attempt; not reference-tested comprehensively |
| L3 Reference-verified | Gates G0–G10 satisfied for declared scope | Tested product contract for specified versions, environments and scenarios |
| L4 Rebuild-verified | L3 plus G11 for at least one independent build; repeatability claim requires its separate multi-build evidence | Conformance shown for named frozen blueprint/build/profile/verified scope, not exact equivalence for untested behaviors. A reproducibility label requires independent repeat attempts; one successful build is not proof of model independence. |

No level may imply facts outside source access or scope. For example, a black-box extraction may attain L3 for its expressly bounded API surface, but not for hidden architecture or internal operations. Drafts with unresolved publication rights remain private to the explicitly authorized audience. An exception does not turn a critical unknown into a verified claim; narrow the certified scope if appropriate and display the exclusion prominently.

### 8.1 Coverage metrics

Calculate coverage separately for each defined inventory and source mode. Use counts, denominators and unknowns, not a fictitious measure of all possible behavior. If a denominator is unknown or empty, report unknown/not applicable rather than 100%. Do not aggregate incompatible ratios without a disclosed weighting policy.

- **Discovery disposition:** mapped + justified duplicate/excluded/inaccessible dispositions divided by discovered surfaces. Also report each category separately so inaccessible is not mistaken for extracted.
- **Capability specification:** in-scope discovered capabilities with required artifact cross-links / in-scope discovered capabilities.
- **Evidence coverage:** mandatory as-is claims meeting evidence policy / all mandatory as-is claims.
- **Scenario mapping:** mandatory testable requirements with specified scenarios / mandatory testable requirements. Report untestable requirements separately.
- **Reference pass:** passed reference scenarios / applicable reference scenarios planned; show failed, blocked and unexecuted counts separately. Do not use passed/executed alone as certification.
- **Rule branch and lifecycle transition coverage:** exercised/documented branches or transitions / identified applicable branches or transitions, reported separately for documentation and verification.
- **Role/tenant coverage:** covered representative role-scope-operation policy cells / applicable identified cells; explicit sampling strategy if combinatorial.
- **Interface and NFR coverage:** operations/contracts or measurable obligations specified and verified / applicable identified operations or obligations, separately.
- **Critical gaps:** open and resolved counts by severity, capability and reason.
- **Independent realization:** passed planned conformance scenarios / applicable planned scenarios for each named target profile; report deviations, skipped cases and tolerance basis.

Example release report: 28/30 discovered in-scope capabilities specified; 2 inaccessible; 86/100 mandatory as-is claims supported; 70/90 applicable reference scenarios passed, 5 failed, 10 blocked, 5 unexecuted; critical open gaps: 3. Readiness remains draft if mandatory gates fail. The report must not label this 100% complete.

### 8.2 Four separate quality dimensions

| Dimension | Meaning | Mandatory disclosure |
| --- | --- | --- |
| Completeness | Coverage of the declared, discovered product contract | Capability/branch/role/interface denominators and unobservable/excluded scope |
| Evidence integrity | Degree to which claims are supported by appropriate evidence | Claim-status counts, mandatory evidence coverage, unresolved conflicts and independent review |
| Fidelity | Conformance of a particular rebuild to a named frozen contract/profile | Planned/pass/fail/blocked/unexecuted counts by dimension; critical gates; visible/hold-out outcomes; optional weighted score only for independent rebuild evaluation |
| Reproducibility | Consistency of independently built realizations from the same blueprint | Run-by-run model, harness, stack, effort budget and conformance, success count, range and cause analysis; `not assessed` for a single build |

Numeric fidelity F is not evidence coverage, a claim of complete extraction, or a probability that a new buyer build will work. Scoring, preliminary thresholds, mutation adequacy, and reproducibility experiments are defined in the Conformance Protocol. All critical security, authorization, privacy, data integrity and other mandatory high-severity gates override F. Missing applicable measurements cannot be converted into a pass by reweighting at the end. A product that scores 0.98 but fails tenant isolation is not L4. Scores from different scopes, contract versions, weights, oracle classes or profiles must not be automatically ranked as comparable. Marketplace display includes these four dimensions, readiness, profile, verified scope, exclusions, verification date and attestation.

## 9. Blueprint portability and realization contract

A blueprint buyer should be able to select a stack, hosting region, providers, UI style and extensible business policies without corrupting the underlying contract. Every constraint must be labeled mandatory or replaceable, with rationale and acceptance implications. Preserve domain semantics, externally required protocols, interoperability, data invariants and essential operational limits. Stack independence is not absolute: embedded/hardware-specific products, licensed formats, exact compatibility requirements or platform-restricted apps may need mandatory profiles. Record these constraints explicitly.

The blueprint MUST keep three separately versioned artifacts if they exist:

- **Reference contract:** faithful as-is specification and anomalies, bound to evidence.
- **Target deltas:** approved modifications, new requirements, cleaned-up behavior and original UX/architecture choices, without false attribution to the source.
- **Implementation profiles:** selected technical decisions, deployment strategies, dependency/provider choices, and conformance obligations.

Each target delta records affected requirement IDs, original contract, changed contract, reason, approver, verification scenario changes and compatibility impact. A later engineering agent must not fix perceived defects without approval or silently preserve unsafe legacy behavior: flag and resolve through approved target decisions.

### 9.1 Agent instructions

The package SHOULD expose a tool-agnostic agent instruction file and optional tool-specific adapters such as `CLAUDE.md`. The adapter should reference canonical artifacts and never duplicate rule truth. It instructs downstream agents to:

1. Read manifest, readiness and material gaps before planning; stop for unresolved critical behavior rather than guess.
2. Resolve target profile and approved deltas; retain mandatory constraints.
3. Decompose into capabilities and dependency order with acceptance scenario IDs.
4. Use validated prefabs when semantically compatible; otherwise design independently.
5. Use only the read-only visible executable projections and canonical scenarios for test-first implementation; keep application code generation in the separate realization phase. Do not request or infer private hold-out artifacts from restricted verification feedback.
6. Return evidence of functional, visual (where relevant), integration, security and operational conformance.
7. Document new decisions and deviations; do not alter the source blueprint silently.
8. Avoid copying original code, hidden data or unauthorized design assets.

## 10. Implementation and verification profiles

SBES is an open, vendor-independent specification. Any conforming extractor MAY use static analysis, computer-use agents, human-assisted tools or other approved methods. It MUST satisfy the evidence, authorization, artifact and readiness requirements for its declared scope. No particular programming language, model provider, agent runtime, orchestration framework, OS worker architecture or product vendor is required by SBES. A source-only extractor may publish an honestly bounded draft, and additional platform modalities can be introduced independently.

Palgu's reference implementation (not yet published in this repository) is complementary, not a prerequisite for SBES conformance. Its planned scope covers PydanticAI agents, source analysis, authenticated web/API exploration, macOS/Windows native control, Android/iOS workers, multimodal reconciliation, typed tool contracts and incremental release phases. The [Blueprint Conformance and Rebuild Protocol v1.1](Blueprint_Conformance_and_Rebuild_Protocol_v1.1.md) defines a portable realization and verification profile for the independent rebuilding, executable test generation, mutation testing, hold-out verification, isolation and quantitative conformance claims required by G11. Alternative conformance implementations MAY be used if they satisfy the same mandatory verification invariants in that profile and explicitly identify their runner and assurance policy.

Conformance of an extraction engine is distinct from conformance of a blueprint package or rebuilt software. A registry MUST NOT infer successful reconstruction or readiness from the brand of extractor, number of models, number of adapters, or platform support. BCRP defines a minimum non-certified pilot profile for development and a full certification profile. Pilot receipts cannot award marketplace L4 or satisfy the signed audit gate by a weaker mechanism; certification MUST apply the full G11 gate set. Prose-plus-identical-visible-tests control is required in the initial pilot. The certification record identifies the actual verified package, reference baseline, profile, rebuild and test scope.

## 11. Continuous blueprint maintenance

Blueprint extraction is not a one-time static process. Every baseline is bound to source version(s), feature configuration and observation window. Change triggers include releases, feature flag changes, API/schema changes, UI workflows, business policy revisions, incident learnings, regulatory obligation updates, dependency changes and approved owner corrections.

- Build a semantic diff of capability, rule, state, data, journey, interface, NFR and permission records (not merely textual differences).
- Propagate impact via traceability and mark dependent scenarios, executable projections, oracle fixtures, mutation qualifications, hold-out commitments and conformance certificates stale until reviewed. A changed contract or leaked suite triggers revalidation, a fresh independent freeze and new certification; old signatures remain historical evidence, not current proof.
- Re-extract only affected authorized areas where possible. Preserve lineage and prior versions.
- Classify changes as incompatible behavior/contract changes, compatible additions, verification/evidence amendments, or editorial changes. Version with a documented semantic policy; define compatibility in relation to a named profile and contract.
- Publish changelog, migration/compatibility notes, remaining gaps and new readiness decision. Rollback means selecting an earlier blueprint release, not reverting the source product.
- Subscriber/buyer maintenance value can include monitored change notifications, updated scenarios, proof of compatibility and approved new capabilities. Do not imply that a subscription automatically licenses source assets or hidden know-how.

## 12. SaaB marketplace considerations (non-normative)

A registry can index product category, JTBD, capability breadth, domain ontology, scope, interoperability requirements, readiness, target profiles, version history, maintainer, evidence availability, distribution license and verified conformance results. The trust layer must display actual scope and limitations, not compress them into a misleading universal badge. Public examples may include evidence summaries; restricted artifacts remain restricted. Marketplace curators should distinguish author attestations, independent reference verification and independent realization results. Blueprints are potentially more durable than original source implementations because domain semantics can be revised independently of a specific stack, but this is a hypothesis to test, not a guaranteed property.

## 13. Minimal release checklist

- [ ] Authorized source/version/scope and intended audience recorded.
- [ ] Source inventory and observed/unobservable capability boundaries recorded.
- [ ] Product intent, JTBD, roles and domain ontology separated from inferences.
- [ ] Journeys, rules, state machines, data model, permissions, interface and operational requirements linked.
- [ ] Essential constraints separated from incidental implementation decisions.
- [ ] Evidence, known defects, target deltas and contradictions explicitly classified.
- [ ] Canonical conformance scenarios and synthetic fixtures defined; executable projections traceably generated and independently qualified for claimed scope; reference results and tolerances documented.
- [ ] Coverage denominator, critical gaps, unsupported claims and readiness gates reviewed.
- [ ] Schema, reference integrity, redaction and rights checks pass for audience.
- [ ] Canonical package, digest/version, agent entry point, BUILD.md, milestones and changelog included; post-build report/overlay external and never delivered to subsequent clean-room builder input.
- [ ] For L4: independent realization receipt, private hold-out commitment, mutation qualification, immutable suites, signed audit, critical gates and per-dimension results; reproducibility claims backed by separately isolated attempts. L0–L3 must distinguish unperformed reconstruction.
- [ ] Applicable extraction modality/platform matrix, exploration frontier, action receipts, API observation coverage and cross-modal contradictions disclosed.

## 14. Core invariant

> The implementation is evidence, not the product of extraction. The product of extraction is a traceable, independently interpretable, verifiable product contract.

SBES does not claim to recover information that is inaccessible, absent or never encoded in software. It makes those limitations explicit. The ultimate measure of extraction quality is whether independent authorized engineers or agents can understand the product, implement its approved contract and demonstrate conformance, within the declared scope, without inheriting unnecessary implementation choices.
