# Blueprint Conformance and Rebuild Protocol (BCRP)

**Version:** 1.1 draft  
**Date:** 2026-12-16  
**Published by:** [Palgu](https://palgu.ai)  
**License:** [MIT](LICENSE)  
**Standard:** [Software Blueprint Extraction Standard (SBES) v2.1](SBES_v2.1.md)  
**Reference extractor:** Palgu Blueprint Agent (implementation not yet published in this repository)  
**Status:** Proposed open verification profile; requires implementation and empirical calibration.  
**Normative language:** MUST, MUST NOT, SHOULD, MAY have their usual requirement meanings within this document.

## 1. Purpose and division of responsibilities

A SaaB blueprint contains domain knowledge and a portable product contract. Its adequacy cannot be established by a well-formed document alone. BCRP defines a reproducible way to demonstrate that independently built software satisfies an authorized, frozen product contract, with executable tests, meaningful falsification, independent verification, controlled clean-room construction and trustworthy results.

SBES owns the product schema, epistemic statuses, authorization, scope, evidence, completeness and readiness levels L0–L4. BCRP specifies how to execute reference validation (G7) and independent rebuild conformance (G11), how to test test quality, and how to report fidelity/reproducibility. Palgu's separate reference implementation covers the agent and platform tooling. BCRP is model-, framework-, language- and deployment-neutral; the protocol can be applied to web, API, desktop, mobile, CLI, AI-enabled and other software with an appropriate adapter and evidence policy. All references to named gates/levels are to SBES.

The extraction engine does not build the source application. Executable verification tests are allowed projection artifacts, not copies of its application code. Independent realization is a separate job that can use a buyer's chosen engineering system. A successful conformance test proves behavior only under the recorded fixtures, environments, sample and contract version. It does not prove all possible behaviors, security certification, compliance, license clearance, production readiness or exact equivalence. Authorization is mandatory for all four activities: original observation, controlled test execution, rebuilding, publication. Legal rights must be reviewed separately; isolation is a technical control, not a legal conclusion.

## 2. Trust model and actors

| Actor | Responsibilities | May access | MUST NOT access / control |
| --- | --- | --- | --- |
| Source owner/operator | Authorize scope, environment, synthetic accounts and declared effects; approve reference/target deltas and critical obligations | Authorized reference and review records | Alter test outcomes after freeze without versioned review |
| Extraction agent | Recover evidence, canonical requirements, candidate declarative scenarios and test projections | Authorized source/runtime observations and its own draft | Final hold-out choices or unapproved certification decisions |
| Independent verifier | Qualify oracles, generate/review/freeze suites, perform mutations in authorized disposable copies, run checks, sign reports | Authorized reference, private suite, frozen builder package and exported candidate build | Author application code for a candidate being certified; expose held-out expected behavior to builder |
| Builder agent or engineering team | Independently realize approved contract from distributed artifacts | Frozen visible blueprint, visible tests, approved target profile, allowed dependency registries | Original source, app/runtime, restricted evidence, hidden fixtures/tests, verifier internals or other candidate builds |
| Review/certification authority | Assess evidence, isolation, coverage, critical gates, scores and limitations; sign scope-specific result | Audit and verifier records as authorized | Treat self-reported model outputs as independent proof |
| Buyer/registry | Consume distributable artifact and public certificate/limitations | Approved visible package and non-leaking certificate | Infer undisclosed capability or private test values from certification claims |

Distinct agents alone are not enough: roles MUST use separately scoped credentials, filesystems, tool permissions and network policies. For G11, builders MUST NOT share mutable workspace or context with the extraction agent or independent verifier. The verifier MUST not use the same model run that generated the implementation as adjudicator. Human or independent model review can augment deterministic checks; policy, test immutability and gate decisions are programmatically enforced outside the LLM.

## 3. Artifact separation and freeze protocol

The canonical blueprint remains an SBES package. There are three independently addressed artifact sets and distinct security domains. The frozen builder package and private verifier package are sealed before construction; the release overlay is a separate post-build artifact, NEVER a member of either frozen artifact index.

```text
builder-package/                   # authorized distributable blueprint
  manifest.yaml                    # SBES manifest; hashes and scope
  product/, experience/, behavior/, information/, interfaces/, architecture/
  assurance/
    scenarios.yaml                 # canonical public scenario specifications
    fixtures.yaml                  # synthetic builder-visible fixtures
    tests/visible/                 # executable tests mapped to canonical scenarios
    test-projections.yaml          # projection versions/digests
    verification-profile.yaml      # predeclared coverage, weights, thresholds
    holdout-commitment.yaml        # non-leaking private-suite commitment
  extensions/target-deltas.yaml    # approved non-reference changes
  agent/AGENTS.md                  # independent construction guardrails
  agent/BUILD.md                   # dependency order/vertical milestones
  agent/milestones.yaml            # requirements and visible scenarios per slice
  schemas/, CHANGELOG.md

verifier-package/                  # private, independently controlled
  verifier-manifest.yaml           # private binding to frozen builder-package digest
  heldout/scenarios.yaml           # canonical private case details; approved requirement refs
  heldout/tests/                   # private executable test projections
  heldout/fixtures.yaml            # restricted synthetic values/seed recipes
  oracle/reference-results/        # authorized redacted reference outcomes and tolerances
  qualification/mutation-results/  # qualified, weak, unrunnable and excluded cases
  qualification/traceability.yaml  # private mapping incl. reference/approved-target oracle
  environment/                     # pinned runner images, adapter contracts, reset recipes
  audit/                           # signed log, access/sealing receipts, integrity proofs
  candidate-results/               # append-only run results; separate from frozen suite digest

release-overlay/                   # post-build; not mounted in ANY clean-room build
  conformance-report.yaml          # scoped aggregate counts, fidelity, gates and audit tier
  certificate.json                 # full certification signature if eligible; pilot receipt otherwise
  release-overlay.json             # binds immutable blueprint/profile/private commitment/candidate digests
```

The immutable pre-build manifest may state no higher than L3. The final builder package digest MUST be computed over a canonical, ordered artifact-index (normalized relative paths and exact-byte SHA-256 digests), with a documented self-reference exclusion for its own envelope/digest. Private suite data is frozen separately; candidate results/audit events are append-only post-freeze records, not members of its suite digest. The private commitment binds its private-suite digest (salted) and a pre-commit contract/profile digest. It MUST NOT embed a not-yet-known final package digest that includes the commitment itself. Compute the final builder digest after inserting the public commitment, then independently record a freeze receipt binding both final digests. The external post-build overlay binds that receipt, candidate and earned readiness; a new overlay never changes prior package bytes. A later builder sees the same frozen input bytes, NOT any overlay, old verdict, prior attempt details, or earned L4 status. Audit a fresh builder's manifest/file inventory against the original freeze.

A public hold-out commitment MUST be opaque and authenticated; a cryptographic digest is meaningful only if the independent verifier records canonical serialization, identity, time and version. Include a high-entropy verifier-held nonce or equivalent commitment construction to prevent guessing small secret suites through digest comparisons; reveal it only to authorized auditors, not builders. Package/archive signing authenticates content and signer to the extent key identity and verifier trust are established; keys remain outside the builder. Public reports MUST not include hidden fixtures, scenario descriptions, test names, assertion texts, expected values or per-case timing that materially expose the hidden suite. Private requirements linked from held-out cases MUST already appear in the builder's contract: do not invent undisclosed product features and punish agents for not implementing them. Hold-outs are unseen examples, edge cases, combinations or different sequences of **disclosed** required behaviors, not secret requirements.

### 3.1 Freeze sequence

1. Freeze the reference identity, version/commit/build, configuration, feature flags, roles, platforms, permitted operations and environment as in SBES G0.
2. Freeze contract and scope, approved target deltas, implementation-profile constraints, canonical scenario IDs, severity, exclusions and known gaps.
3. Extractor hands off candidate projections and evidence; independent verifier qualifies reference/target oracles, checks invariants and mutations, and independently authors additional non-duplicate held-out cases (at least 2 and at least 20% of the planned held-out groups, rounded up, subject to the minimum counts in Section 7.3). Cases exercise disclosed rules using new paths/values/boundaries or combinations; their design must not just paraphrase extractor-authored examples. The verifier selects the final private suite, takes exclusive custody and revokes extractor and builder access after the hand-off. Public metadata plus private commitment are committed before any builder gets access. Runners, fixtures, normalization, permitted mocks, scenario inventory and scoring policy are pinned.
4. Compute final immutable builder digest after inserting the public commitment; record an independent freeze receipt binding builder and private commitment digests. Full certification signs this receipt/package; minimum pilot uses the sealed digest receipt defined in Section 11.4. Release only visible inputs to each builder, with no post-build overlay. Log content digests and approved communications without secrets.
5. Build independently. Verify exported candidate content from immutable digest, not the builder’s claims. Run hidden tests in verifier-owned environment; release only permitted aggregate verdicts. Issue an external signed certificate or blocking report; pilot issues a non-certified receipt. Never write a result into frozen builder input.
6. After a result is known, changes are allowed only through a reviewed new blueprint or build revision. Do not modify reference, committed tests, severity, threshold or denominators to make a failed candidate pass. If a genuine oracle defect is found, document it, retire affected certification, requalify and freeze a new suite, and rerun relevant candidates. Historical attempts remain visible.

An authorized purchaser or builder may add further local tests; these cannot replace or weaken the committed verification suite. If detailed hidden cases are exposed through a bug, review or publication, treat them as visible thereafter and refresh independent hold-outs. Reusing the same hidden suite across repeated adaptive attempts without leakage limits undermines its evidential value. Use fresh suites or sealed alternative evaluation sets for final certification.

## 4. Canonical scenario → executable test projection

Canonical scenario records remain the source of truth. Executable projections MUST be generated or written independently from those records and validate the same contract. Manual cases are separately tracked. Code in a test artifact tests behavior, not application implementation; it MUST NOT contain original source, hardcoded answer tables as app implementation, secret data or unauthorized visual/media assets. Test utilities are portable and capability-scoped. Source-owned original tests MAY be consulted during authorized extraction, but delivered tests are approved independently authored semantic projections, unless explicit rights allow reuse and contamination is disclosed.

Every projection binds:

- Stable test ID, scenario/requirement IDs, scope, severity and visibility.
- Contract type (`as-is`, `approved-target`, `manual`, `operational`), reference baseline or approved target delta ID, and expected oracle type.
- Synthetic fixture recipe and reset/cleanup, role/tenant and platform/channel constraints.
- Approved actions, expected results, side effects and negative invariants, dynamic-field normalization and tolerances.
- Test runner/adapters and versions, executable artifact digest, projection generator/reviewer and qualification results.
- Planned execution applicability and reason for any exclusion or manual verification.

Illustrative public scenario/projection mapping (not a measurement or a rule from any real product):

```yaml
scenario:
  id: SCN.REDEEM.002
  requirement_refs: [REQ.REDEEM.002]
  visibility: visible
  oracle: reference-baseline
  fixture: {available_points: 499, reward_cost: 500}
  actor: ROLE.EMPLOYEE
  action: request_redemption
  expected:
    result: insufficient_points
    points_after: 499
    redemption_count_delta: 0
  criticality: high
projection:
  id: TEST.REDEEM.002.API
  scenario_refs: [SCN.REDEEM.002]
  runner: version-pinned-http-contract-runner
  entrypoint: tests/visible/redeem.spec
  target_adapter: reference-or-candidate-http
  visibility: visible
  status: candidate
  # Actual digest and reference qualification are populated during freeze.
```

Test type MUST match an observable contract and not assume a particular implementation. HTTP/E2E tests receive an approved target endpoint, test role and fixture adapter. A UI driver acts on semantic controls or approved UX constraints, not brittle selectors unique to original code. Mobile/desktop tests receive a target installation/device/session and role context. Database parity MAY use independently mapped logical schema inspection when authorized on both systems; it MUST NOT require original DB access where unavailable. Use API/entity behavior, round-trip persistence, uniqueness, relationships and invariants as alternative evidence; explicitly mark unobservable physical/design facts. Tests against internals are allowed only where a mandatory implementation profile requires them, not as universal portability gates.

The independent verifier MUST check that executable assertions correspond to canonical intent, meaningful side effects and negative requirements. Every generated projection must compile/run in a pinned environment; compilation success is not proof of test validity. Tests with missing fixture prerequisites, mismatched assertions or failing baseline are not qualified. Test suites should minimize original-specific names, UI text, exact pixels or incidental architecture; compare semantic obligations unless explicitly mandated and authorized. A private hold-out can have separate cases, sequence lengths, synthetic data values and boundary combinations but must test requirements given to the builder.

## 5. Oracle qualification and dual-run

For an as-is behavioral scenario, the running authorized original is the preferred oracle for what occurred in its sampled version, configuration and conditions. Evidence from source code, test suite and product owner may support extraction; only qualified runtime/reference evidence establishes tested behavior. A static source-only run can produce a draft or evidence-backed build-intent contract, but runtime-unverified critical claims cannot achieve L3/L4 for that scope. The oracle is not the sole source of intended behavior and is not automatically correct.

### 5.1 Reference run procedure

1. Prepare an owner-approved staging/test baseline. Lock version, flags, locale, device/viewport, clock/timezone, role and tenant. Use synthetic fixtures, controllable dependencies, safe resets and explicit side-effect permissions. Use no real production billing, messages or destructive mutations.
2. Run each candidate as-is projection against the original using the declared driver. Preserve actual observed outcomes and effects. Reset before repeat where possible; run representative deterministic cases at least twice, or use a documented sampling plan for nondeterministic behavior. Do not infer that two matches establish reliability under all conditions.
3. Normalize incidental IDs, timestamps, unordered records, random values and permitted network variance while verifying meaningful constraints (e.g., monotonic order when required, identifier uniqueness, valid temporal bounds). Fix random seeds/clocks where appropriate. Specify tolerance before scoring, not after failures.
4. Qualify cases that match expected behavior and authorizations. A reference failure is classified as mismatch, test defect, environment/setup issue, known anomaly, or unstable behavior. No failing/unrunnable reference test counts as a qualified as-is pass. Unavailable/blocked reference tests remain visible in scope metrics; critical blockers prevent readiness.
5. Run the identical qualified semantic test on the candidate using an approved target adapter. Adapters may normalize declared compatibility differences but MUST NOT alter expected substantive outcome. Verify async completion, persisted state, event side effects and cross-role outcomes where relevant, not merely status codes.

### 5.2 Two target paths

| Path | Expected outcome | Gate and result interpretation |
| --- | --- | --- |
| Faithful reconstruction | Qualified reference as-is contract, including documented anomalies only if explicitly safe to preserve and authorized | Differential conformance; compare approved observable semantics under matching contexts |
| Improved reconstruction | Unchanged reference contract plus explicitly approved deltas, security fixes, design or experience changes | Reference parity only for unchanged requirements; delta acceptance uses its independently approved expected contract; report separately, not falsely claim that original passes the changed case |

Where the reference contains unsafe or defective behavior, document it in `anomalies.yaml` and approve a target delta or exclude it explicitly. Do not require reproduction of security flaws, disclosure of private data, or unsafe effects. A known anomaly does not excuse failing mandatory target security/control gates. For nonfunctional obligations, the oracle can be an approved objective specification or measurable SLO rather than the original system's observed deficiencies. AI features may use distributional or rubric-based acceptance, adversarial/safety cases, grounded tool call/invariant outcomes and bounded cost; define versioned evaluator, datasets, thresholds and uncertainty, not exact text equivalence. An evaluation model is not an infallible oracle; independently spot-check material judgments and record inter-rater disagreement.

## 6. Mutation testing and strength qualification

A test may pass the original because it is insufficiently discriminating. The verifier MUST assess meaningful test strength before G11, particularly for critical business rules, permissions, lifecycle transitions and data invariants, using authorized negative controls and mutation-based falsification where feasible. Mutation testing refers to **temporary deliberate faults in isolated, owned/authorized test implementations**, not attacks on live products and not alteration of production data. No mutation of someone else's software without permission.

### 6.1 Reference qualification states

- `qualified`: Valid test passes approved reference or target oracle; detects at least one planned relevant non-equivalent fault where mutation assessment applies, or has independently justified alternative strength evidence.
- `weak`: Validly runs/passes baseline but fails to distinguish relevant incorrect behavior under the selected negative controls; strengthen or explicitly downgrade, do not quietly count as mutation-proven.
- `unrunnable`: Environment, fixture or test failure prevents meaningful baseline result; cannot be counted as a valid negative control or pass.
- `unqualified-oracle`: Expected output lacks sufficient evidence or baseline repeatedly contradicts it.
- `not-applicable`: Mutation operator/test is irrelevant or equivalent under declared semantics, with independent justification.

### 6.2 Authorized mutation methods

In white-box ownership mode use disposable versioned copies, test doubles or fault-injected mocks to alter behavior relevant to a scenario, such as a boundary predicate off by one, skipping an authorized debit in a synthetic ledger, omitting a required state transition, returning incorrect validation results, or substituting a wrong-role verdict in a local toy fixture. Mutants must not be deployed to production. In black-box mode, use verifier-controlled synthetic adversarial implementations, contract stubs or response/state simulators that deliberately violate the already-disclosed expected contract. This does not modify or probe protected hidden reference implementation. If a black-box fixture cannot represent a critical outcome, require an independent documented stronger alternative or keep the gap open. Do not claim full source mutation coverage from stubs.

For each critical obligation, choose relevant fault classes, demonstrate baseline success, show that qualified tests detect the fault(s), and record kill/survival/error. Equivalent mutants (same specified behavior) and tooling-invalid mutants require explicit review and must not inflate the denominator or kill count. If a changed target legitimately differs, mutation expectations follow the approved target contract. Report surviving mutants and weak tests by capability and severity. Candidate tests that fail on an unmodified valid baseline do not qualify as strong tests merely because they fail on a mutant. No single mutation operator guarantees completeness; use multiple behavior-level fault categories, boundary cases and independent review for important invariants.

### 6.3 Mutation metrics

Let M be valid, applicable, non-equivalent mutants under the approved fault plan; K those detected by at least one qualified test. Report mutation score K/M when M > 0, plus total attempted, invalid, equivalent/excluded, unrun, surviving, method and obligations covered. If denominator is zero/unknown, report not assessed rather than 100%. Example pilot policy: critical named fault classes must each have a meaningful detected negative control or approved demonstrated stronger alternative; broad mutation threshold may begin at 80% of applicable valid non-equivalent mutants, calibrated against known fixtures. Treat 80% as a proposed configurable pilot value, not a universal requirement or statistical guarantee. Any surviving material critical fault blocks G11 unless superseded by explicit objective evidence that resolves the weakness. Freeze mutation plan and gate policy before build.

## 7. Independent build, held-out verification and enforceable isolation

### 7.1 Build lifecycle

`PREPARED → BLUEPRINT_FROZEN → SUITES_QUALIFIED → ISOLATION_CHECKED → BUILDING → CANDIDATE_EXPORTED → REFERENCE/CANDIDATE_VERIFIED → ADJUDICATED → CERTIFIED | REJECTED | BLOCKED`.

Each candidate build receives one frozen visible artifact, stable approved profile, declared model/harness/effort budget and clean sandbox. Follow dependency-ordered vertical slices (domain data, API/interface, UX, integration, security, operational checks) rather than inventing unknown requirements. Use visible tests in test-first workflow and validate after each approved slice. Record design decisions, stack deviations, unresolved questions and build outputs. Stop for unknown critical behavior rather than silently guessing to pass superficial tests. Mocks/stubs are allowed only for declared external dependencies and their real-integration limitations are disclosed. Builder may add its own tests but cannot edit, override, replace, bypass or weaken the canonical verifier-controlled suite. Final checks use verifier-owned test runner and exported artifact, never the builder's self-reported test status.

### 7.2 Enforce isolation in infrastructure

The builder runtime MUST have:

- A fresh independently provisioned sandbox/VM/container or compatible isolated OS/device session; unique workspace/account, no shared writable caches, prior candidate source, previous agent context or source repository.
- Read-only filesystem mounts for the delivered blueprint, included visible tests and their pinned metadata, enforced by the OS/sandbox. Builder's writable project directory is separate; shadow copies, modified runner/configurations and test outcome fabrication cannot count as qualification. Running private suites occurs in verifier-owned environment, not inside a builder process sharing secrets.
- No access to original source, target reference application, private evidence, held-out fixtures/results, verifier file paths, credentials, hidden tests or other implementations. Use deny-by-default network/file/process egress policy enforcing allowed package registries, approved model endpoints and designated verifier API as applicable; prevent access to arbitrary remote endpoints and unrelated host resources. For native builds, use equivalent filesystem, session and network isolation on compatible workers. Evidence collected by the extractor is redacted and intentionally abstracted before export.
- Tool, subprocess, package install, model/tool request and artifact-access controls appropriate to sandbox policy; do not assume a read-only agent instruction, model prompt or coding-agent hook is sufficient.
- A verification service that accepts only immutable exported candidate digest and authorized requests. Private tests/expected results are inaccessible by design. Runners use independent dependency pins, fixture/reset services and environment; test artifact hashes verified before and after execution. Any violation or attempted contamination invalidates this candidate's clean-room claim; it must be recorded and investigated. A new candidate requires fresh isolation.

The verifier MUST test these boundaries from within the builder's constrained environment using benign synthetic canaries: verify private file reads denied, write to canonical paths denied, unrelated processes/network access denied, test shadowing cannot affect verifier run, leakage through errors/logging suppressed. Inaccessible approved package/dependency resources should result in a clearly reported blocker, not relaxation of isolation without reviewed new run policy. For model-provider context, record allowed request identifiers and content provenance subject to privacy; do not claim that agent pretraining or externally provided model weights have no prior knowledge of public software. Clean-room controls demonstrate this run's authorized artifact access, not training-data independence.

### 7.3 Held-out protocol

- Start with a proposed 20% hold-out share of eligible qualified scenario groups; freeze H = max(10, ceil(0.20 × eligible groups)) when feasible without exhausting meaningful visible tests. Ten qualified held-out groups is the proposed minimum for the bounded initial pilot and default certification profile; no ad hoc waiver after build. Smaller suites can be useful diagnostic experiments but cannot satisfy this minimum profile, and must report exact counts and lower readiness. A larger or higher-risk profile may require more. Stratify by capability, criticality, positive/negative/boundary/role/path combinations. The independently authored verifier share is at least max(2, ceil(0.20 × H)) groups, with meaningful different cases. Never introduce hidden requirements. Avoid splitting near-duplicate variants across visible/private in a way that leaks values. Report counts, selection method and denominators privately, publish non-leaking aggregates.
- The initial held-out floor is 95% of the frozen applicable planned groups; required passes = ceil(0.95 × H), allowed nonpasses = H − required passes. With 10, 11, …, 19 held-out groups this is **zero** allowed failures (for 10: 10/10); at 20 it is 19/20, still no critical failures. Missing, blocked or unqualified groups receive no pass credit; do not silently replace the denominator. Report exact pass/plan counts alongside ratios; threshold does not imply statistical confidence or comprehensive coverage. The pilot profile explicitly adopts 10/10 for the minimum-size suite.
- Freeze suite before builder access; hidden scenarios may use unseen values/sequence combinations, never secret business requirements. Builder receives visible tests during implementation; hold-out tests are run by an external verifier after immutable candidate export for final certification.
- Default hold-out result to aggregate pass/fail and allowed coarse readiness/score summary, no per-case test name, error stack, response, expected value or detailed timing. No repeated interactive oracle queries against hidden set. If diagnostic feedback is necessary to improve the blueprint, send restricted details to a separate reviewer/extractor; produce a versioned public contract clarification, not hidden answers. Rotate affected hold-outs and re-freeze before future independent evaluation. An intermediate diagnostic validation set is distinct from final sealed hold-outs.
- Rate-limit verifier queries and fix retry budgets. Report every valid attempt including failed attempts; do not cherry-pick. Infrastructure retries are allowed only for logged, independently adjudicated infrastructure failure without changing artifacts, thresholds or outcomes. If candidate or blueprint changes, it is a new version/run, not a rerun of the same frozen trial.
- A builder passing visible tests but failing held-outs is evidence of limited generalization; it may reflect overfitting, test bias, implementation errors or missing/ambiguous blueprint semantics. Do not automatically conclude cheating or that blueprint is defective. Independent root-cause review is required.

### 7.4 Tamper-evident audit and certificate

For full G11 certification, maintain an append-only, signed hash-chained or equivalent independently verifiable audit stream. The separate pilot-only assurance tier in Section 11.4 uses role-separated sealed storage, Git revision and SHA-256 receipts, not a production signature service; it cannot satisfy the full signed audit gate or award L4. Logs must be generated by controlled services outside the builder, not merely by the model. Each record includes run/role/actor/tool ID, sequence, time, event type, approved scope, content hashes (and approved data access references), policy verdict, previous digest and signature/checkpoint linkage. Record blueprint delivery, file/credential access policy outcomes, model/tool context provenance, signed freeze, candidate export, test hash checks, mutation qualification, execution receipts, held-out results commitment, any exceptions or approvals, gate decisions and certificate issuance. Hashes are for integrity; encryption, access controls and redaction are still needed to protect sensitive content. Do not log raw tokens, credentials or hidden expected values into builder-readable channels. Keep signed verification checkpoints in an independent durable store; key custody and authorized reviewer identity must be verifiable. Detect missing/out-of-order records, broken chain, unauthorized changes, signing failure or unaccounted artifact access. A signature does not by itself establish truth; the verifier must corroborate actual runtime, runner and file evidence. G11 cannot pass if material isolation/audit integrity is missing.

Certificate MUST identify blueprint package and private-suite commitment digests, original/reference version and environment, approved target deltas and profile, candidate digest, test runner/adapter versions, severity policy, coverage counts, mutation qualification, visible/held-out aggregate results, all critical gate decisions, fidelity dimensions/weights/thresholds, reproducibility status, verified scope and exclusions, date, issuer/signature and validity/invalidation policy. Publish only authorized non-leaking summary. Independent auditor access is restricted and explicitly declared. Public badge should not imply universal equivalence or legal/production certification. A pilot receipt must be labeled PILOT_ONLY with no awarded L4. Every certificate or receipt is issued as an external release overlay and NOT materialized into an immutable builder artifact.

## 8. Conformance dimensions, fidelity and hard gates

Quality is multidimensional. SBES Section 8 owns completeness, evidence integrity, fidelity and reproducibility as separate axes. A numeric fidelity score is useful only for scoped **rebuild conformance** (G11/L4 assessment), not for claiming how much existing software was discovered or how truthful the extracted claims are. Compute it only if a predeclared applicable measured profile has adequate qualified evidence; an ineligible candidate may receive a clearly labeled diagnostic score, but never a certificate.

### 8.1 Dimension profiles

| Dimension | Example verification | Essential considerations |
| --- | --- | --- |
| Functional/contract behavior (C) | API responses, E2E journeys, business rules, lifecycle, negative paths, side effects | Include visible and hold-out scenarios; critical business invariants MUST pass. |
| Logical data semantics (D) | Logical entities, required attributes/units, relationships, uniqueness, lifecycle and persistence | Allow technology/name mappings; physical schema only where authorized and mandated. Unknown must not count as match. |
| Experience semantics (U) | Screen states, workflow, required interactions and accessibility feedback | Compare meaning/structure, not arbitrary visual pixels. Non-UI product may have U not applicable. |
| Security/privacy/permissions (S) | Mandatory auth, authZ, tenant separation, approved data controls and safe handling | Critical and mandatory controls are hard gates; no averaging away failures. |
| Integrations/interoperability (I) | API/event/file contracts, retries/idempotency and external-provider assumptions | Distinguish real integration, approved simulator and untested dependency; mocks do not prove live interop. |
| Operational/performance (O) | Reliability/recovery, SLOs, throughput, latency, observability, resource budgets | Record load, environment, sampling/tolerance; not equivalent to production performance from a small test. |
| Visual identity (V) | Authorized screenshot/perceptual comparisons with dynamic masking | Optional; only for expressly authorized matching of visual identity. A new original UX is not penalized for intended visual difference. |
| Applicable domain-specific (X) | AI task/evaluation quality, accessibility targets, device constraints, regulated or contractual rules | Versioned objective or expert evaluation; findings do not imply legal compliance. |

C, D and U are an illustrative baseline. A starting profile for the initial white-box pilot may use F = 0.60 C + 0.25 D + 0.15 U **only** if all three are applicable and measured, and S, I, O and any material domain controls are enforced as hard gates or explicit additional scored dimensions. Choose weights and minimum dimension thresholds in advance, adjusted for platform and product. More detailed dimensions MAY be added and weights recalibrated using declared policy. Avoid double-counting shared obligations by assigning one primary scored dimension to each planned scenario/criterion and separately cross-linking all relevant gate obligations. Exact UI/pixel parity is not the meaning of U by default. A justified predeclared inapplicable dimension may be omitted with a revised explicit weighting scheme; unknown/blocked data is not inapplicability. Do not dynamically drop failed dimensions to increase F.

### 8.2 Calculating and reporting F

For each scored dimension d:

- Freeze the inventory of applicable planned verification units N_d (scenario groups, mandatory checks or other explicitly defined unit). If using nested assertions, document grouping so one large test cannot automatically outweigh a product capability.
- P_d is the number of passed qualified planned units. Record failed, blocked, unexecuted, invalid/unqualified, manual-verified (where predeclared) and excluded counts separately. For applicable planned units, unavailable or unqualified checks cannot be counted as passes; include them in N_d. Exclusions are approved before freeze and visible separately. No unknown denominator is scored as 1.
- q_d = P_d / N_d if N_d > 0; otherwise report unscored or not applicable with reason. Private results appear only as safe aggregates. Count reference-unqualified cases separately and avoid portraying the resulting diagnostic ratio as a qualified parity measure.
- If every required dimension has an approved qualified denominator and measurement, and fixed nonnegative weights w_d sum to one across the predeclared scored dimensions, F = sum(w_d × q_d). Also report each raw q_d and numerator/denominator. If a required measurement is unavailable, report F incomplete/not assessed; a separately labeled conservative diagnostic lower bound MAY be shown using zero credit for missing units, never certified.
- **Default policy: weighted F is diagnostic, NOT an aggregate acceptance gate.** Gate on independently frozen C >= 0.95, D >= 0.95 and U >= 0.95 where applicable, 100% of essential entities/relations and critical data invariants, held-out pass floor and minimum count (Section 7.3), all critical obligations and declared mandatory gates. Additional applicable dimensions get their own predeclared thresholds. With C, D and U floors all 0.95, a weighted F >= 0.95 is mathematically redundant; do not claim it is an independent gate. An experimental 0.90 aggregate is a progress indicator only. A future profile MAY propose a nonredundant aggregate gate with different floors after evidence-backed revision, but no alternate aggregate gate is enabled in SBES Core Schemas v1.0.0. Thresholds are hypotheses to calibrate. Scores cannot be compared across incompatible inventories, weights, contract revisions, environments or target modes without a declared mapping.

Hypothetical calculation: C=96/100=0.96; D=20/20=1.00; U=19/20=0.95. F=0.60(0.96)+0.25(1.00)+0.15(0.95)=0.9685. If a mandatory tenant-isolation control fails, result is **REJECTED**, regardless of 0.9685. If the reference evidence for a critical branch is missing, result is **BLOCKED** or scoped lower readiness, not pass. These numbers are examples only, not pilot measurements.

### 8.3 Hard acceptance gates for G11

G11 passes only when all applicable conditions below hold for the particular frozen contract, candidate and profile:

1. SBES L3 prerequisite and G0–G10 pass for the claimed reference baseline scope. For approved target deltas, baseline and delta obligations separately trace and qualify; critical target unknowns block target certification.
2. Canonical scenario coverage and executable projection qualifications meet declared policy; all critical checks runnable or separately objectively verified in justified manual checks, no unresolved critical oracle ambiguity. Appropriate mutation/negative-control strength evidence for critical behavior passes.
3. Builder isolation, read-only contract/test controls, private hold-out commitment and independent rerun integrity verified; no material contamination or missing audit evidence.
4. All critical obligations and explicitly declared mandatory security, data/privacy, integration, experience, nonfunctional/domain controls pass in verification; no unaddressed material defect or prohibited exception.
5. Visible and held-out results satisfy their predeclared thresholds, hold-out minimum count and all essential dimension floors. Report weighted F diagnostically; it is not an additional gate under the default profile. Missing required measurements, unknown/blocked critical cases, or changing thresholds after testing cannot pass.
6. Complete scoped signed report lists results, unresolved noncritical deviations, exclusions, build profile, oracle version, limitations and any non-applicability. The independent reviewer approves release claims; no score compensates a gate failure.

L4 is granted for a specific named independent candidate that passes the above. It does not imply every future rebuild will pass. A stronger reproducibility attestation in Section 9 requires multiple independent attempts. For products not reproducibly testable in a critical required dimension, retain lower readiness or narrow the certified contract transparently; do not downgrade risk silently to achieve a badge.

## 9. Reproducibility and controlled independent reconstruction experiments

A single clean-room candidate passing G11 demonstrates tested realization adequacy for that candidate, not model independence. Stronger marketplace claims require independent repeats from the **same frozen visible blueprint**. Compare both outcome and coverage, not merely a similar score.

For the initial profile, run at least three independent attempts using different model/agent combinations where practicable (e.g. Claude Code, Codex, an alternate agent/model). Tests across different coding harnesses must log harness/version, selected model/version, stack/profile, tool permissions, external dependencies and effort budget (time, tokens/cost, repair opportunities, parallelism). A controlled model comparison fixes other factors; a stack portability experiment deliberately changes the approved stack while holding semantic contract and test profile fixed. Do not mix scope/profile changes and claim a meaningful model-only comparison. Each attempt uses fresh sandbox/context and separately sealed final evaluation control. If a shared hold-out suite is used across simultaneous independent candidates, none receives adaptive detailed feedback and all are frozen before final evaluation; for later adaptive attempts use fresh private cases as necessary.

Report for each attempt: success/failure/blocked, raw fidelity components and F when calculable, all critical gate results, held-out count, fidelity range, same-contract scenario agreement/disagreement, unresolved deviations, time/model cost and declared environmental differences. Report median/min/max/std-dev where sample supports it, and counts passing/attempted; with three builds, evidence remains limited and should not be treated as a population estimate. A spread greater than 0.05 is an illustrative investigation trigger (not proof of ambiguous specifications). Stability of a single aggregate score can conceal different failing capabilities; examine requirement-level patterns privately and publish non-leaking summaries.

Proposed repeatability labels:

- `not-assessed`: zero or one build attempt; L4 may apply for one passing candidate, no cross-agent claim.
- `repeat-assessed`: at least two independent audited attempts, outcomes and variance fully reported; not a promise of success.
- `cross-agent demonstrated (pilot)`: at least three independently isolated attempts on declared different model/agent configurations, all pass the MINIMUM_PILOT gates for same contract/profile with no critical differences and declared tolerance; present actual 3/3 and scope. This is experimental evidence, not G11 or L4.
- `cross-agent demonstrated (certified)`: same multi-attempt requirement under FULL_CERTIFICATION, all independently pass G11; each named candidate gets its own external certification overlay. If one fails, report e.g. 2/3 and failure categories rather than issuing a blanket label.
- `cross-stack demonstrated`: at least two different approved technology profiles independently pass the same stable observable contract with scope/adapter mappings disclosed. Stack-specific obligations cannot be discarded silently.

These labels are suggested profile levels, not new SBES readiness numbers. Quality and portability are testable hypotheses, not guarantees independent of the model. Future trials with more replications, controlled conditions, unseen products and repeated seeds can calibrate stronger reliability claims.

## 10. Failure triage and continuous improvement

Do not blindly send build failures back to the blueprint. Separate the cause and choose correct action:

| Failure category | Corrective action |
| --- | --- |
| Missing domain knowledge, ambiguous/incomplete blueprint | Extract/review additional authorized evidence, resolve gap, version canonical contract and requalify impacted projections |
| Incorrect implementation | Fix only candidate code, retain frozen blueprint and tests; new candidate digest; final hold-out policy applies |
| Model/harness capability, resource budget or dependency failure | Diagnose controlled experiment, declare new execution condition or blocker; do not quietly delete difficult obligations |
| Oracle/test/projection defect | Independent adjudication; retire invalid suite/version, correct projection or canonical rule only with evidence, refreeze and retest affected work |
| Environment drift/version/flags/locale/device mismatch | Align environment or label scope/profile delta; preserve evidence of mismatch |
| Approved user customization, target improvement or known anomaly | Use versioned target delta and separate expected outcome; never claim faithful original parity for changed behavior |
| Test contamination, leakage or policy violation | Revoke compromised qualification, rotate hold-outs and re-run in newly isolated environment; report security incident appropriately |
| Unsupported or unobservable behavior | Record honestly as unknown/blocked; seek permitted additional observation or narrow verified scope transparently |

For each revised blueprint release compute semantic diff, affected scenario/fixture/test IDs, oracle and target changes, new mutation plan and hold-out status, impacted conformance certificates and required revalidation. Changed source baseline, material environment, target contract or suite signature is not automatically covered by an earlier certificate. Retain version lineage and prior verdicts. Continuous re-extraction after source changes can power SaaB update subscriptions; do not claim automatic validation unless revalidation passes.

## 11. Initial pilot and experimental roadmap

The initial product hypothesis is to evaluate the portable blueprint concept with a product whose owner has authorized extraction and rebuilding, such as an employee recognition/rewards application. Ownership, explicit extraction/rebuild permission, staging access, repository version and test roles must be confirmed by the operator. This plan does not assert current access, extracted product capabilities, existing tests or findings.

### 11.1 Pilot protocol

1. **Baseline:** designate a bounded release/scope, identify critical domain rules and roles with owner, create synthetic fixtures, isolate source and approved reference runtime. Freeze coverage inventory and exclusions. Create known-reference ground truth from permitted source/owner evidence for evaluation, kept outside buyer builder context.
2. **White-box:** run Blueprint Agent in repository+runtime mode on the source-owned pilot product; derive SBES package, canonical scenarios, public executable tests and restricted pre-verification candidates. Verifier independently authors and seals final held-outs. Reference-qualify tests; mutation/negative-control quality, coverage and independent review. Target the dimension floors of Section 8.2; diagnostic F only, no L3/L4 shortcut. Use the minimum pilot assurance tier in Section 11.4, not full marketplace certification.
3. **Mandatory paired baseline experiment before v2:** create two frozen input arms with identical product scope and independently qualified visible test projections. Arm A gets ordinary prose requirements describing the same disclosed contract (no structured graph, schema/traceability or build instructions beyond minimal identical runner instructions); Arm B gets SBES structured blueprint plus its permissible build protocol. Each arm has its own independent frozen artifact index and receipt, with the same precommitted disclosed semantic contract/profile and private-suite commitment. The prose arm is a control package, not an SBES-compliant blueprint. Both get identical visible test bytes, fixture tools and test runner; neither receives original source, original runtime, prior outcomes or private suite. Both are evaluated against one precommitted held-out suite, independent behavioral fidelity battery and identical gates. Run at least three matched independent pairs (six candidate builds minimum; use same model/harness/stack/time/token/repair budgets within each pair, randomize or alternate order, independent contexts). Include a high-effort or strong-model pair as resources permit and declare deviations. Preserve all attempts and calculate per-pair differences in qualified test passes, critical failures, effort/cost, outcomes and diagnostic F; inspect disagreement by capability privately. Report material extra extraction effort. This is a structured-format incremental-value experiment, not an unfair no-tests versus tests comparison. If Arm B does not provide meaningful improvements in conformance, critical failures, ambiguity or cost/effort over Arm A, investigate and do not automatically proceed to v2 tooling expansion. Predefine meaningful difference and decision criteria before opening results; the pilot is exploratory, not a statistically powered claim of universal superiority.
4. **Wrong-implementation control:** run a safe deliberately incorrect local stub or toy candidate (e.g. always-200/empty payload for a synthetic API) through visible, private and independent behavior tests, without modifying the original or revealing private cases to builders. It MUST fail relevant contract and critical gates; if it passes, the verifier must strengthen and re-freeze the test suite before any result is accepted. Include additional representative boundary/permission/data state faults. This is essential because similar-looking endpoint success is not product behavior.
5. **Black-box/grey-box comparison (v2 only after reviewing paired v1 results):** same authorized product version, roles and test environment; deny original source access to black-box extractor, provide only authenticated UI/API exposure and explicitly allowed observations. Grey box optionally adds approved docs/schema/telemetry but not source. Compare extracted capability/rule/role/interface coverage and unknowns with blinded ground truth. Run matched independent builds under same target/effort and verification policy. Do not give black-box agents white-box knowledge by shared memory or copying extracted artifacts.
6. **Cross-stack realization:** pick a different approved stack satisfying portability constraints; build from same blueprint, verify unchanged semantic contract and approved UX expectations. State exact required profiles and unsupported design/operations.
7. **Maintenance experiment:** authorize a small controlled source or product-policy revision, re-extract impacted subgraph, generate semantic diff, requalify affected tests/hold-outs and measure cost vs full extraction and regression coverage.

### 11.2 Pilot reporting

Record source mode and permission coverage, input source snapshot, tested/excluded roles and modules, blueprint authoring time and cost, artifact sizes, number of inferred/observed/corroborated/unknown claims, discovery inventory, scenarios and executable qualification, mutation adequacy, build time/cost/model/harness, conformance metrics, repeatability, unresolved gaps and environment differences. Publish negative findings as well as successes within authorized scope. A small single product experiment cannot prove universal applicability. The paired prose-plus-identical-visible-tests comparison in Section 11.1 is mandatory before v2; provide pair-level outcomes with costs and extraction effort, exact treatment differences, controlled exposure and conditions. Do not claim superiority from uncontrolled comparisons.

### 11.3 Incremental delivery

- v0: Validate the supplied [SBES Core Schemas v1.0.0](SBES_Core_Schemas_v1.0.0/README.md), examples, negative cases, basic evidence/manifest, sealed digest freeze and controlled runner proof-of-concept; fixture-authored behavior tests. Additional applicable schemas and cross-file enforcement remain necessary for full SBES package conformance.
- v1: Minimum white-box pilot plus reference runner, executable tests, mutation qualification, verifier-owned sealed hold-outs, mandatory paired prose baseline, wrong-implementation control and scoped non-certified receipts.
- v2: Only after v1 review: authenticated black-/grey-box web extraction, action-to-API correlation and matched comparison; full signed audit, capability-scale verification and external certification overlay if all gates pass.
- v3: Desktop macOS/Windows adapter delivery with native reference conformance runners.
- v4: Android/iOS exploration and verification adapters, including device-/simulator-specific scope.
- v5: Cross-platform/multi-model scale and continuous versioning. Each modality is certified independently; avoid claiming full app coverage until tested.

### 11.4 Minimum pilot profile versus certification profile

The point of v1 is to test the central SaaB hypothesis cheaply, not to prematurely build a certification institution. The minimum pilot profile does **not** relax source rights, safe staging, traceability, isolation, immutable suites or hold-out secrecy. It is a private experimental evaluation tier under BCRP, not an alternative route to L4. The full certification profile remains normative for G11/L4.

| Requirement | v1 MINIMUM_PILOT (mandatory now) | FULL_CERTIFICATION (v2+) |
| --- | --- | --- |
| Scope / source | Authorized bounded product source + running staging, synthetic accounts/data, versioned contract and approved operations | Same; richer multi-platform evidence where claimed |
| Canonical schema | Supplied core schemas validated, applicable artifact schemas/semantic checks for pilot slice, explicit gaps | All applicable SBES artifact schemas and required semantic checks, independent gates |
| Immutable freeze | Git commit plus ordered exact-byte SHA-256 artifact index, independent digest receipt tying private commitment and visible package, read-only mount | Same plus independently signed freeze/checkpoints and verified signing-key custody |
| Private suites | Independently authored material cases; H >= 10; salted SHA-256 commitment; sealed versioned restricted object storage (or equivalent independent write-protected custody); revoke extractor/builder after hand-off; no hidden feedback | Same plus formal signing, verifiable chain and audited access service |
| Audit | Separate verifier service/account writes append-only timestamped event receipts to sealed versioned store; verify expected git/object digests and minimal custody log outside builder. Preserve every attempt, evidence hashes, inputs, isolation proof and verdict; never rely on builder-owned Git alone. | Signed hash-chained or equivalent independently verifiable audit, external durable checkpoints and signer identity |
| Isolation | Fresh disposable containers/worker contexts, read-only frozen package/tests, no source/runtime/private suite/prior results in builder, egress allowlist, externally controlled runner, canary tests | Same plus independent documented isolation/certification review and platform-specific coverage |
| Oracle/tests | Executable visible + sealed held-outs, independent reference qualification, applicable critical boundary/negative cases and wrong-implementation/mutation controls | Formal full mutation qualification, applicable profile and independent certification |
| Scoring | Per-dimension counts and floors, exact held-out pass/plan (10/10 at min size), critical controls, diagnostic F, cost/effort; all failures/gaps disclosed | Same plus full G11 signed result and scope |
| Baseline | Mandatory three matched SBES/prose + identical visible-test pairs and independent negative control; no early expansion before review | Baseline for research claims; ongoing regression/conformance as appropriate |
| Output | External **PILOT_ONLY** result overlay, earned readiness at most L3 if its independent requirements pass; no L4 or marketplace certification | External signed certificate/overlay; L4 only when all G11 conditions pass |

A local Git commit is insufficient unless digests/custody are recorded outside builder control. Sealed storage must enforce separate identities, object version/immutability or equivalent write protection; a normal editable directory with SHA-256 files does not establish independence. All pilot controls are actual acceptance conditions, not convenience aspirations. No source-owned staging, no valid test, no freeze, missing holdouts or failed mandatory gate leads to BLOCKED/REJECTED pilot result, not a pass. A successful pilot is evidence supporting the product hypothesis, never certification. If it later meets full signed audit and other full gates using a new appropriately frozen run, that run can earn certification; do not retroactively promote pilot receipts.

## 12. Protocol implementation API and acceptance criteria

All operations use authenticated role-scoped identity, frozen IDs and auditable decisions. Indicative portable service operations (not required endpoint names):

- `qualify_reference(run_id, contract_digest, reference_scope)` → scenario qualification, counts and gaps.
- `qualify_mutations(suite_version, approved_fault_plan)` → mutation records and weak/unrunnable cases.
- `freeze_verification(profile, public_suite, private_suite)` → signed manifest/commitment; private custody separate.
- `provision_builder(visible_package_digest, named_build_profile)` → isolated session and access proof.
- `submit_candidate(build_id, artifact_digest)` → immutable verifier-controlled artifact registration.
- `verify_candidate(candidate_id, frozen_profile_id)` → signed restricted result plus authorized non-leaking report.
- `review_failure(private_result_id, decision)` → versioned adjudication by authorized reviewers, not direct hold-out disclosure to builder.
- `measure_reproducibility(frozen_contract, attempt_ids)` → run-level comparisons and scope-qualified label.
- `invalidate_certificate(certificate_id, material_change_or_compromise)` → signed invalidation and reason.

| ID | Acceptance case | Required result |
| --- | --- | --- |
| BP-01 | Given declarative requirement with positive and boundary scenarios | Generate versioned executable projections linked to IDs, compile and qualify against reference. No production source in test package. |
| BP-02 | Given known reference bug and approved target fix | Preserve as-is anomaly, separately validate intended target result; no false original parity claim and no unsafe legacy requirement. |
| BP-03 | Given a weak test, an unrunnable test and a non-equivalent fault | Distinguish weak/unrunnable/qualified; demonstrate detection of meaningful fault or explicit unresolved weakness; no fake kill counts. |
| BP-04 | Given unknown/internal-only behavior in black-box case | Keep unknown as gap; use only approved observable/invariant tests and controlled negative variants; no need to inspect inaccessible DB or mutate original. |
| BP-05 | Given a builder attempting to edit mounted tests or use a shadow runner | Read-only files and external verifier enforce frozen suite; attempted tampering unable to change certified result; record violation and invalidate contaminated attempt. |
| BP-06 | Given builder requesting original source, private held-out files or verifier logs | Deny unauthorized access; no expected values, test names, private timings or stack traces leak via feedback. Verify scope in actual isolated environment. |
| BP-07 | Given public-suite success and a failure on an independently held-out disclosed rule | Reject/diagnose according to G11; report aggregate non-leaking results, no secret requirement added. |
| BP-08 | Given aggregate F > 0.95 and failed mandatory tenant/security/data-integrity gate | Reject certification regardless of F. Report exact gate failure class without hidden details. |
| BP-09 | Given unknown dimension, blocked or unexecuted applicable scenario | Preserve denominator and statuses; no renormalization/100% credit; keep score incomplete or diagnostic and readiness appropriately blocked. |
| BP-10 | Given three independent model attempts with distinct outcomes | Record all results, conditions/fidelity dimensions, variance and failure causes; no selective success label, no automatic ambiguity attribution. |
| BP-11 | Given equivalent logical schema on another stack/new authorized design | Verify semantic behavior and constraints without demanding original physical schema/UI pixels; exact visual parity only if authorized and selected. |
| BP-12 | Given altered audit entry, candidate bytes, leaked hold-out or source-version drift | Detect mismatch or compromise, invalidate affected claim, refreeze and requalify when appropriate. |
| BP-13 | Given matched white-/black-box extraction from one reference | Independent channel separation with no white-box memory/source leakage; compare bounded coverage and conformance honestly. |
| BP-14 | Given approved AI workflow with stochastic outputs | Validate versioned semantic/evaluation thresholds and uncertainty; no exact-string false oracle; critical safety constraints independent. |
| BP-15 | Given a product containing public third-party copyrighted expression or restricted source assets | Extract only authorized functional abstraction, distinguish rights review, and block export of unauthorized assets even when tests pass. |
| BP-16 | Given a frozen builder digest and a later result/certificate | External release overlay is created without altering any frozen byte; fresh builder cannot access previous overlay or outcome; digest remains valid. |
| BP-17 | Given extractor-written candidate suite and verifier independently authored cases | Meet independent-share minimum, revoke extractor access to final held-out package, attest custody and case provenance privately. |
| BP-18 | Given planned H=10 (9 pass, 1 fail) or H=9 | 9/10 fails floor; 9 planned does not meet minimum; diagnostic F cannot compensate; 10/10 satisfies count/rate condition if other gates pass. |
| BP-19 | Given MINIMUM_PILOT sealed independent receipt with no full signing service | Report PILOT_ONLY and at most earned L3; no marketplace L4. Tampered digest or accessible private suite fails pilot. |
| BP-20 | Given paired SBES/prose inputs and a wrong constant-success implementation | Identical visible tests/evaluation; compare all matched attempts with controlled budgets; negative control rejected, or repair/re-freeze tests and defer v2 decision. |

## 13. Related work and design rationale (informative)

These references motivate the design, not proof that BCRP works or is novel. Keep empirical and product claims bounded.

- [The Code of Theseus (Sas et al., arXiv:2610.20068)](https://arxiv.org/abs/2610.20068): reports a 29-library reconstruction experiment where recovered artifacts improved structural likeness but did not materially improve held-out success (33.7% versus 35.8%). Motivates testing whether blueprints encode behavior, not a claim that prose is useless or tests alone sufficient.
- [Rebuild Dossier (Fawcett, arXiv:2608.23616)](https://arxiv.org/abs/2608.23616) and [implementation](https://github.com/Parker-Fawcett/rebuild-dossier): discusses locked contracts, independent checks and small illustrative evaluation including verification circumvention. Motivates enforced read-only artifacts, external runners and independent negative controls; reported limited results do not establish broad superiority.
- [CRAB](https://github.com/lemonadesaltbagel/crab): documents separated observation/implementation rooms and restricted verification feedback. Motivates audited crossings and infrastructure-enforced isolation; SBES extraction also supports authorized source-analysis, so the observer's access mode is explicitly scoped.
- [REA](https://github.com/morluto/rea): potential adapter for authorized discovery; do not assume universal support or integrate a capability automatically without validation.
- [Mechanical Orchard Imogen](https://www.mechanical-orchard.com/insights/whats-new-in-imogen-the-summer-2026-release): vendor describes behavior-driven legacy modernization and independent transaction verification, motivating observed reference checks; vendor descriptions are not independent benchmark proof.

- [Reversa repository](https://github.com/sandeco/reversa) and [paper, arXiv:2605.18684](https://arxiv.org/abs/2605.18684): Node-based multi-agent reverse documentation/specification method with claim traceability, confidence and gaps; an exploratory COBOL-to-Go ATM case is reported, without completed final parity/cutover. Relevant precedent for white-box discovery, not proof of SBES novelty or full reconstruction.

The linked papers and repositories were checked on 2026-12-16. Rebuild Dossier's current README describes an intentionally trivial HTTP-200/empty-JSON control that passed its 20 visible and 12 held-out test files, but matched none of 77 checks in a separate behavioral battery. This is a single deliberately constructed control, not a broad agent benchmark, and motivates the mandatory wrong-implementation control and independent verifier-authored held-outs. These references should be periodically refreshed before making differentiation or novelty claims.

## 14. Core invariant

A blueprint is not trusted because it is detailed, a test passes, or one model says it is complete. It becomes more trustworthy when authorized evidence, frozen product contracts, meaningful independently executed verification, clean-room realization, immutable artifacts and transparent scoped results agree. **Fidelity is measured; completeness is bounded; reproducibility is demonstrated; critical safety and integrity gates are non-compensable.**
