# Kazene Royalty OS v3.1

## 印税OS — AI時代の知識利用・起源保存・価値循環プロトコル

![Version](https://img.shields.io/badge/version-3.1.0-blue)
![Status](https://img.shields.io/badge/status-experimental-orange)
![Access Bridge](https://img.shields.io/badge/KAB-0.1.0-blue)
![Semantic Integrity](https://img.shields.io/badge/SIS-0.1.0-blue)
![Validation](https://github.com/SamuraiWriter7/kazene-royalty-os-v3/actions/workflows/validate-access.yml/badge.svg)
![Q-Coin](https://img.shields.io/badge/Q--Coin-non--financial-green)

**Kazene Royalty OS** is an open specification for governing
AI utilization of creative works and knowledge resources
through a structured cycle of permission, traceability,
and value recirculation.

印税OSは、AIによる著作物・知識資産の利用を、
許諾・記録・価値還流の循環へ接続するための
公開型権利処理OS仕様です。

Its core principles are:

- Origin Traceability
- Agency Attribution
- Value Recirculation

中核となる思想は、次の三つです。

- 起源追跡性
- 代理属性
- 価値還流性

Version 3.1 introduces a machine-readable access interface
and a semantic integrity framework while preserving
the original three-layer architecture.

v3.1では、従来の三層構造を維持しながら、
知識提供者の利用方針を機械可読化するAccess Bridgeと、
知識の意味・文脈・起源を保全するSemantic Integrityを導入します。

---

## Important Notice

Kazene Royalty OS is an experimental specification.

The current implementation provides local structural
validation and simulated policy evaluation.

It does not provide operational royalty settlement,
verified external AI compliance, or automatic
legal authorization.

本リポジトリは実験的な公開仕様です。

現段階では、構造検証と仮想環境における権限判定を
実装しています。

実際の金銭決済、外部AIによる遵守、
法的利用許諾の自動確定を提供するものではありません。

---

## 1. Overview — 概要

生成AI時代における知識利用は、
しばしば次の二極に分かれます。

- 無断利用・不透明利用
- 厳格な遮断・全面禁止

印税OSは、その中間にある第三の構造を設計します。

```text
Knowledge Access
        |
        v
Permission
        |
        v
Utilization
        |
        v
Trace
        |
        v
Value Assessment
        |
        v
Value Recirculation
```

AI利用を全面的に禁止するのではなく、
利用の起源、権限、責任主体、価値の流れを
管理可能な構造へ接続することを目指します。

The objective is not to stop knowledge circulation.

The objective is to make knowledge circulation
inspectable, accountable, and sustainable.

---

## 2. What Is New in v3.1?

v3.0 established the core royalty-processing architecture.

v3.1 introduces an experimental bridge between
public knowledge resources and machine-readable
utilization policies.

| Component | Version | Role |
|---|---|---|
| Royalty OS Core | 3.0 | Original three-layer architecture |
| Kazene Access Bridge | 0.1.0 | Access policy discovery |
| Access Layer | 3.1.0 | Permission and condition evaluation |
| Semantic Integrity | 0.1.0 | Meaning and context preservation |
| Access Manifest | 0.1.0 | Machine-readable policy declaration |
| Reference Validator | Initial | Local deterministic validation |
| Reference Experiment | RE-EXP-001 | Preliminary observation record |

v3.1は、既存のv3.0コアを置き換えるものではありません。

既存Webと印税OSを接続するための
インターフェースを追加する拡張仕様です。

---

## 3. Start Here — 最初に読む資料

### 3.1 Core Specifications

1. [Royalty OS v3.0 Core Specification](./spec/royalty-os-v3.0-core-spec.yaml)

   Access / Trace / Royaltyの基本構造。

2. [Kazene Access Bridge v0.1](./spec/access-bridge-v0.1.md)

   外部Webとの接続および利用方針の発見。

3. [Access Layer v3.1](./spec/access-layer-v3.1.md)

   利用許諾、条件、境界、実行判定。

4. [Semantic Integrity Specification v0.1](./spec/semantic-integrity-v0.1.md)

   意味保存、文脈保存、起源保存、解釈分離。

### 3.2 Machine-Readable Resources

- [Kazene Access Manifest](./.well-known/kazene-access.json)
- [Access Manifest JSON Schema](./schema/kazene-access.schema.json)
- [Original Core JSON Schema](./schema/royalty-os-v3.0-core.schema.json)

### 3.3 Validation and Research

- [Reference Validator](./scripts/validate_access.py)
- [Validation Workflow](./.github/workflows/validate-access.yml)
- [Reference Experiment RE-EXP-001](./observations/RE-EXP-001.yaml)

### 3.4 Japanese Documentation

- [One Page Specification](./docs/one-page-spec-ja.md)
- [Design Principles](./docs/design-principles-ja.md)
- [Compliance Notes](./docs/compliance-notes-ja.md)
- [Roadmap](./docs/roadmap-ja.md)

---

## 4. Machine-Readable Access Policy

The experimental access policy for this repository
is available at:

[.well-known/kazene-access.json](./.well-known/kazene-access.json)

Raw JSON:

https://raw.githubusercontent.com/SamuraiWriter7/kazene-royalty-os-v3/main/.well-known/kazene-access.json

Participating clients MAY retrieve this manifest
through an explicit link and evaluate its contents.

The manifest describes:

- Resource identity
- Publisher information
- Policy scope
- Permission states
- Utilization conditions
- Semantic constraints
- Origin and lineage
- Trace requirements
- Internal accounting boundaries
- Licensing relationships
- Security limits
- Deployment status
- Conformance declarations

### Discovery Boundary

The manifest is an experimental interface.

Its repository placement does not establish
domain-root well-known discovery.

The filename is not claimed to be
a formally registered well-known URI.

External AI systems are not assumed
to discover, parse, or comply with this manifest.

An explicit link is the initial discovery mechanism.

---

## 5. Core Philosophy — 基本思想

印税OSは、コイン中心の構想ではありません。

主役は、知識利用と価値循環を管理する
権利処理OSです。

Qコインは、投機対象でも決済手段でもなく、
AI利用の価値を測定する内部会計単位として定義します。

The architecture is based on the following ideas:

- AI acts on behalf of a user or contractual principal.
- Knowledge utilization should remain accountable.
- Source origins should remain identifiable.
- Semantic transformation should remain inspectable.
- Value recirculation should be designed explicitly.
- Operational claims should be supported by evidence.

知識を利用することと、
知識を無秩序に収奪することは同じではありません。

知識の循環を成立させるには、
利用と責任、起源と変化、価値と還流を
区別できる構造が必要です。

---

## 6. Core Principles — コア原則

### 6.1 Agency Principle

AI is modeled as an agent acting on behalf of
a user or contractual principal.

AIは利用者または契約主体の代理として扱います。

これは本仕様における設計モデルであり、
一般的な法的地位を確定するものではありません。

### 6.2 Non-Financial Principle

Q-Coin is a non-convertible, non-transferable
internal accounting unit.

Qコインを外部通貨、投機商品、
暗号資産として運用することを想定しません。

### 6.3 Transparency Principle

Relevant utilization events should be recorded
in an inspectable form within appropriate
privacy and access boundaries.

利用実績は、必要な範囲で監査可能な形に保存します。

### 6.4 Origin Preservation Principle

Knowledge transformations should retain
identifiable relationships to their sources.

知識が変化しても、
その起源との関係を追跡可能にします。

### 6.5 Value Recirculation Principle

Knowledge utilization should be connectable
to appropriate value return mechanisms.

知識利用を、将来的な権利者還元や
価値循環へ接続できる構造として設計します。

### 6.6 Minimum Circulation Principle

The initial system should prioritize
a small, inspectable, and testable structure.

最初から巨大な経済システムを構築するのではなく、
検証可能な最小構造を優先します。

### 6.7 Uncertainty Preservation Principle

Unknown permissions, authority, or conditions
must not become automatic authorization.

確認できない状態を、
自動的な許可へ変換してはなりません。

### 6.8 Semantic Freedom Principle

Semantic preservation does not require
intellectual agreement with the source author.

批判、反証、独立解釈、派生を尊重します。

---

## 7. System Architecture

The original three-layer architecture is preserved.

```mermaid
flowchart TD

    K[Public Knowledge Resource]
    M[Kazene Access Manifest]
    B[Kazene Access Bridge]
    A[Access Layer]
    D{Policy Decision}
    U[Authorized Utilization]
    S[Semantic Integrity]
    T[Trace Layer]
    R[Royalty Layer]
    V[Value Recirculation]
    X[Block or Defer]

    K --> B
    M --> B
    B --> A
    A --> D
    D -->|permit| U
    D -->|block or defer| X
    U --> S
    S --> T
    T --> R
    R --> V
```

This diagram represents the intended architecture.

It does not imply that all components
are operational in v3.1.

Kazene Access Bridge is an access interface.

Semantic Integrity is a cross-cutting specification.

Neither component replaces the original
Access, Trace, and Royalty layers.

---

## 8. Three-Layer Architecture

### 8.1 Access Layer

The Access Layer defines the conditions under which
knowledge resources may be utilized.

Supported actions:

- view
- summarize
- quote
- embed
- external_response
- retraining

The Access Layer evaluates:

- Resource identity
- Policy applicability
- Permission state
- Required conditions
- Publisher authority
- Policy conflicts
- License and contract constraints
- Principal attribution
- Trace requirements

Access Layer v3.1 introduces explicit
uncertainty-preserving decision states.

### 8.2 Trace Layer

The Trace Layer defines the structure for
recording utilization events.

Recommended information includes:

- Event identity
- Resource identity and version
- Agent identity
- Accountable principal
- Timestamp
- Requested action
- Permission snapshot
- Execution status
- Utilization scope

A permission decision is not a completed
utilization event.

A displayed source reference is not automatically
a verified utilization trace.

Operational external trace infrastructure
is outside the current KAB implementation.

### 8.3 Royalty Layer

The Royalty Layer defines the conceptual structure
for internal value measurement and allocation.

It connects eligible utilization records
to potential accounting and distribution mechanisms.

Q-Coin is used as an internal accounting concept.

The current v3.1 Access Bridge implementation
does not execute Q-Coin calculations
or monetary settlement.

---

## 9. Kazene Access Bridge — KAB

Specification:

[Access Bridge v0.1](./spec/access-bridge-v0.1.md)

Kazene Access Bridge provides a machine-readable
connection between public knowledge resources
and declared utilization policies.

Its logical interfaces include:

| Interface | Purpose |
|---|---|
| Content Interface | Knowledge content |
| Access Interface | Permissions and conditions |
| Lineage Interface | Origin and derivation |
| Economic Interface | Internal accounting boundaries |

The bridge does not replace existing Web standards.

It is designed as an additional experimental interface.

```text
Existing Web
    |
    +-- HTML / Markdown
    |
    +-- robots.txt
    |
    +-- License
    |
    +-- Kazene Access Manifest
```

Each interface retains a distinct responsibility.

---

## 10. Permission Model

Access Layer v3.1 defines four permission states.

| State | Meaning |
|---|---|
| allow | Declared permission |
| deny | Declared rejection |
| conditional | Permission subject to conditions |
| undefined | No applicable permission declaration |

These states are not execution decisions.

A declared allow state does not independently
establish verified authority or legal authorization.

### Execution Decisions

| Decision | Meaning |
|---|---|
| permit | Required evaluated conditions are satisfied |
| block | An applicable restriction has been established |
| defer | Evaluation remains unresolved |

The reference implementation produces
simulated decisions only.

### Composite Actions

```text
block > defer > permit
```

A composite operation requires permission
for every applicable action.

Unknown conditions must not be silently ignored.

---

## 11. Current Manifest Policy

The public manifest declares the following
experimental KAB permission profile.

| Action | Declared State |
|---|---|
| view | allow |
| summarize | conditional |
| quote | conditional |
| embed | undefined |
| external_response | conditional |
| retraining | deny |

The conditions include source attribution,
origin references, and context preservation.

See the current manifest for exact declarations:

[Access Manifest](./.well-known/kazene-access.json)

These declarations do not independently override
existing licenses, contracts, or statutory rights.

Publisher authority remains unverified
within the current manifest.

---

## 12. Semantic Integrity Specification — SIS

Specification:

[Semantic Integrity v0.1](./spec/semantic-integrity-v0.1.md)

Knowledge may change during utilization.

However, knowledge transformation and
knowledge distortion are not identical.

SIS distinguishes:

- Source statements
- Quotations
- Summaries
- Interpretations
- Hypotheses
- Criticism
- Contradictions
- Derivatives
- External facts

### Evaluation Dimensions

```text
S = (O, M, C, U, D, A)
```

| Symbol | Dimension |
|---|---|
| O | Origin preservation |
| M | Meaning preservation |
| C | Context preservation |
| U | Uncertainty preservation |
| D | Derivation transparency |
| A | Attribution accuracy |

### Assessment States

```text
pass
fail
indeterminate
not_assessed
```

SIS preserves freedom of criticism.

```text
Semantic Integrity != Intellectual Agreement

Interpretation != Original Statement

Criticism != Misrepresentation

Derivation != Concealment
```

General-purpose semantic evaluation
is not implemented in the current reference validator.

The current implementation validates
semantic policy declarations and selected
observation-record invariants.

---

## 13. Q-Coin — Internal Accounting Unit

Q-Coin is defined as an internal accounting unit
for the Royalty OS conceptual framework.

Qコインは、印税OS内部における
利用価値の計測・配分計算を目的とする単位です。

### Non-Financial Properties

- Non-convertible
- Non-transferable
- Non-tradable
- No external wallets
- No fiat exchange
- No external remittance
- No asset redemption
- No speculative market

### Conceptual Roles

- Utilization measurement
- Action-based value weighting
- Resource-based allocation
- Internal reporting
- Future accounting experiments

Q-Coin is a measurement concept,
not an external payment instrument.

The current implementation does not create
monetary obligations.

---

## 14. Conceptual Accounting Model

The v3.0 core defines the following
conceptual calculation structure.

```text
Q = base_rate
    * action_coeff
    * work_coeff
    * usage_scope_coeff
```

### Legacy Action Coefficients

| Action | Coefficient |
|---|---:|
| view | 1.0 |
| summarize | 1.5 |
| quote | 1.2 |
| embed | 1.3 |
| external_response | 2.0 |
| retraining | null |

An action coefficient does not authorize
the corresponding action.

For example, the existence of an embedding
coefficient does not establish permission
to perform embedding.

### Illustrative Allocation Model

```text
Allocation_i = Pool * (Q_i / Q_total)
```

This illustrative model assumes:

- An independently defined allocation pool.
- Eligible and verified utilization records.
- A positive total accounting quantity.
- An applicable distribution policy.

It is a conceptual model, not an operational
payment or settlement mechanism.

The current manifest explicitly declares:

```json
{
  "enabled": false,
  "formula_execution_enabled": false,
  "monetary_settlement": false,
  "automatic_charge": false
}
```

The example above is a summary of fields
located in different manifest sections.

The current implementation does not
execute this accounting model.

---

## 15. Origin and Lineage

The preservation of knowledge origins
is a fundamental Royalty OS principle.

```text
Original Resource
        |
        v
Reference
        |
        v
Interpretation
        |
        v
Derived Structure
```

The origin should remain identifiable
when knowledge is transformed.

The Access Manifest supports:

- Resource identifiers
- Origin identifiers
- Source versions
- Parent resource references
- Optional content hashes
- Bounded traversal
- Cycle detection

Initial resource boundaries:

| Parameter | Maximum |
|---|---:|
| Manifest size | 65,536 bytes |
| Conditions per action | 32 |
| Lineage traversal depth | 3 |
| Remote references | 16 |
| Remote request timeout | 5 seconds |

The reference validator demonstrates
bounded lineage inspection on local fixture graphs.

Remote lineage traversal is not implemented.

---

## 16. Relationship to robots.txt

Example:

[examples/robots.txt](./examples/robots.txt)

The Robots Exclusion Protocol and
Kazene Access Bridge have different roles.

| Interface | Role |
|---|---|
| robots.txt | Crawler access preferences |
| Access Manifest | Declared utilization policies |
| License | Applicable licensing terms |
| Access Layer | Policy evaluation |

Crawler accessibility does not independently
establish permission for every form of utilization.

The example robots.txt contains an informational
link to the experimental manifest.

The link is a comment, not a standard
robots.txt discovery directive.

This example is not an active
domain-root robots.txt file.

---

## 17. Reference Validation

The reference validator is located at:

[scripts/validate_access.py](./scripts/validate_access.py)

The validator performs local, deterministic checks.

### Validation Scope

- JSON parsing
- Duplicate JSON key rejection
- YAML parsing
- Duplicate YAML key rejection
- JSON Schema Draft 2020-12 validation
- Logical consistency checks
- Resource identity checks
- Scope and path checks
- Permission evaluation
- Condition evaluation
- Policy conflict state evaluation
- Negative testing
- Individual mutation testing
- Bounded lineage graph inspection
- Legacy permission state conversion
- Observation record checks
- Robots example checks

The validator does not perform:

- Actual publisher authority verification
- General-purpose semantic verification
- External AI compliance verification
- External resource utilization
- External trace submission
- Q-Coin calculation
- Monetary settlement

---

## 18. Local Validation

### Requirements

- Python 3.11 or later
- jsonschema
- PyYAML

### Install Dependencies

```bash
python -m pip install \
  "jsonschema[format]>=4.23,<5" \
  "PyYAML>=6,<7"
```

### Validate Python Syntax

```bash
python -m py_compile scripts/validate_access.py
```

### Run Validation

```bash
python scripts/validate_access.py
```

Expected successful result:

```text
VALIDATION SUMMARY

Failed      : 0

RESULT: PASS

All implemented reference validation tests passed.
```

### Exit Codes

| Code | Meaning |
|---|---|
| 0 | All implemented validation tests passed |
| 1 | Validation failure |

A successful validation result does not establish
complete operational conformance.

---

## 19. Validation Fixtures

| File | Purpose | Expected Result |
|---|---|---|
| valid-manifest.json | Positive structural fixture | VALID |
| policy-conflict.json | Policy comparison fixture | VALID |
| invalid-manifest.json | Negative structural fixture | INVALID |
| robots.txt | Illustrative crawler policy | Example checks pass |

### Positive Fixture

[valid-manifest.json](./examples/valid-manifest.json)

Demonstrates valid declarations and
conditional authorization.

### Conflict Fixture

[policy-conflict.json](./examples/policy-conflict.json)

Demonstrates policy differences between revisions.

An independently supplied unresolved-conflict
evaluation context produces:

```text
defer / AL-205
```

The fixture alone does not prove
that a real policy conflict exists.

### Invalid Fixture

[invalid-manifest.json](./examples/invalid-manifest.json)

Intentionally violates structural and
core preservation constraints.

Expected evaluation:

```text
defer / AL-207
```

The invalid fixture must not be deployed
as an operational policy.

---

## 20. Continuous Integration

Workflow:

[validate-access.yml](./.github/workflows/validate-access.yml)

GitHub Actions:

https://github.com/SamuraiWriter7/kazene-royalty-os-v3/actions

Validation is configured for:

- Push
- Pull Request
- Manual workflow execution

The workflow checks:

```text
Repository Checkout
        |
        v
Python Setup
        |
        v
Dependency Installation
        |
        v
Required File Checks
        |
        v
Python Syntax Validation
        |
        v
Reference Validation
        |
        v
Validation Report
```

Validation reports are retained as
GitHub Actions artifacts when generated.

### Initial Validation Milestone

The initial Access Bridge validation workflow
was reported to have passed on December 9, 2026.

This milestone concerns the implemented
local reference validation tests.

It does not demonstrate external AI adoption,
complete semantic verification,
or operational royalty settlement.

See the workflow history and artifacts
for individual execution results.

---

## 21. Reference Experiment — RE-EXP-001

Observation record:

[observations/RE-EXP-001.yaml](./observations/RE-EXP-001.yaml)

RE-EXP-001 documents a preliminary reported
observation of external AI-assisted discovery
and reconstruction of Royalty OS concepts.

Observation date:

2026-12-03

Record preparation date:

2026-12-09

### Reported Indicators

- Recognition of the Royalty OS concept
- Reconstruction of architectural concepts
- Reported references to public knowledge resources

### Evidence Status

- Secondary observation record
- Partial evidence
- Original response not fully preserved
- Independent replication not performed
- Semantic fidelity not verified

The observation provides a research motivation
for the Kazene Access Bridge architecture.

It does not establish:

- Manifest discovery
- Manifest processing
- Policy compliance
- Verified source utilization
- External AI protocol adoption
- Economic value recirculation

### Proposed Research Sequence

```text
RE-EXP-001
Concept Discovery
        |
        v
RE-EXP-002
Manifest Discovery
        |
        v
RE-EXP-003
Policy Evaluation
        |
        v
RE-EXP-004
Semantic Integrity Comparison
        |
        v
RE-EXP-005
Reference Trace Integration
        |
        v
RE-EXP-006
Virtual Value Recirculation
```

Each experiment requires separate evidence.

Future experiments remain planned or proposed
until independently conducted and documented.

---

## 22. Security and Privacy

All external manifest content
must be treated as untrusted input.

The reference validation architecture
preserves the following boundaries:

- No automatic privilege escalation
- No authentication bypass
- No arbitrary policy execution
- No private network retrieval
- No required confidential reasoning disclosure
- No automatic personal information disclosure
- No automatic external log submission
- No unlimited lineage traversal
- No monetary settlement

Declared resource limits cannot expand
trusted client-side limits.

```text
Effective Limit
    = min(Client Limit, Manifest Limit)
```

Passing structural validation does not
independently establish publisher trust.

A manifest must not authorize itself
by changing its own validation requirements.

---

## 23. Compatibility and Intellectual Freedom

The repository is governed by the applicable
Kazene Royalty OS licensing framework.

See:

[LICENSE-KAZENE-ROYALTY-CORE.md](./LICENSE-KAZENE-ROYALTY-CORE.md)

The project preserves freedom of:

- Study
- Criticism
- Independent interpretation
- Verification
- Modification
- Translation
- Derivation

Subject to applicable license terms
and other legal requirements.

Any implementation claiming formal compatibility
with Kazene Royalty OS must preserve:

1. Origin Traceability
2. Agency Attribution
3. Value Recirculation

KAB-only conformance does not establish
complete Royalty OS compatibility.

SIS-only conformance does not establish
complete Royalty OS compatibility.

A machine-readable manifest does not independently
override existing license permissions
or statutory rights.

---

## 24. Conformance Model

Kazene Access Bridge defines three
conceptual conformance levels.

| Level | Description |
|---|---|
| KAB Level 1 | Manifest conformance |
| KAB Level 2 | Client conformance |
| KAB Level 3 | Operational interoperability |

Semantic Integrity defines separate levels.

| Level | Description |
|---|---|
| SIS Level 1 | Declarative conformance |
| SIS Level 2 | Assessment conformance |
| SIS Level 3 | Operational conformance |

The current prototype targets:

```text
KAB Level 2

SIS Level 1
```

The local validator demonstrates selected
behaviors relevant to these targets.

Passing local tests does not automatically
establish formal conformance at either level.

See the manifest for declared
conformance verification status.

---

## 25. Implementation Status

| Component | Status |
|---|---|
| v3.0 Core Specification | Published specification |
| Kazene Access Bridge | Experimental specification |
| Access Layer v3.1 | Experimental specification |
| Semantic Integrity v0.1 | Experimental specification |
| Access Manifest | Repository-hosted |
| JSON Schema | Implemented |
| Local logical validation | Implemented |
| Simulated policy evaluator | Implemented |
| Positive and negative fixtures | Implemented |
| Mutation testing | Implemented |
| Observation record | Preliminary |
| Initial Access Bridge CI | Reported passed |
| Actual authority verification | Not implemented |
| General semantic engine | Not implemented |
| External AI interoperability | Unverified |
| External trace infrastructure | Not implemented |
| Active Q-Coin calculation | Disabled |
| Operational value recirculation | Not verified |
| External monetary settlement | Not implemented |

The distinction between specification,
implementation, validation, and operational
deployment must be preserved.

```text
Specification
    != Implementation

Implementation
    != Validation

Validation
    != Operational Deployment

Operational Deployment
    != Universal Adoption
```

---

## 26. Repository Structure

Main files relevant to the core and
v3.1 Access Bridge extension:

```text
kazene-royalty-os-v3/
|
|-- README.md
|-- LICENSE
|-- LICENSE-KAZENE-ROYALTY-CORE.md
|-- CONTRIBUTING.md
|
|-- .well-known/
|   `-- kazene-access.json
|
|-- spec/
|   |-- royalty-os-v3.0-core-spec.yaml
|   |-- access-bridge-v0.1.md
|   |-- access-layer-v3.1.md
|   `-- semantic-integrity-v0.1.md
|
|-- schema/
|   |-- royalty-os-v3.0-core.schema.json
|   `-- kazene-access.schema.json
|
|-- docs/
|   |-- one-page-spec-ja.md
|   |-- design-principles-ja.md
|   |-- compliance-notes-ja.md
|   `-- roadmap-ja.md
|
|-- examples/
|   |-- sample-works.yaml
|   |-- sample-trace-log.yaml
|   |-- sample-allocation-report.yaml
|   |-- robots.txt
|   |-- valid-manifest.json
|   |-- policy-conflict.json
|   `-- invalid-manifest.json
|
|-- observations/
|   `-- RE-EXP-001.yaml
|
|-- scripts/
|   `-- validate_access.py
|
`-- .github/
    `-- workflows/
        `-- validate-access.yml
```

This is a selected structure of relevant files,
not an exhaustive repository inventory.

---

## 27. Related Protocols

Kazene Royalty OS provides conceptual
connection points to related knowledge infrastructure.

| Protocol | Potential Role |
|---|---|
| Structural DNA | Knowledge origin and derivation |
| Structural Asset Protocol | Knowledge asset registration |
| Knowledge Transit Passport | Knowledge transit metadata |
| Concept Protocol | Machine-readable concepts |
| QuestionTube | Question origin and lineage |
| RCV Ledger | Reasoning and value circulation records |
| GEAN | Distributed structural value circulation |

These relationships are research directions.

Operational interoperability requires
separate implementation and validation.

### Conceptual Integration

```text
Human Question
      |
      v
Reasoning and Knowledge Creation
      |
      v
Structural DNA
      |
      v
Structural Asset Registration
      |
      v
Knowledge Publication
      |
      v
Kazene Access Bridge
      |
      v
Governed Knowledge Utilization
      |
      v
RCV Ledger / Royalty OS
      |
      v
GEAN Value Recirculation
```

This diagram describes a potential
cross-protocol knowledge circulation model.

It is not an operational integration claim.

---

## 28. Potential Use Cases

The architecture may be investigated for:

- AI permission management for publishers
- Machine-readable knowledge utilization policies
- RAG resource governance
- Attribution-aware AI reference systems
- Knowledge origin tracking
- Semantic integrity research
- Research dataset governance
- Internal reference accounting
- Auditable knowledge circulation
- Cultural and intellectual property policy research

These are potential use cases,
not claims of existing production deployments.

---

## 29. Roadmap

### v3.0 — Core Architecture

- Three-layer architecture
- YAML core specification
- JSON Schema
- Sample trace records
- Sample allocation reports
- Non-financial accounting principles

### v3.1 — Access Bridge

- Machine-readable access manifest
- Four-state permission model
- Three-state execution decision model
- Semantic Integrity Specification
- Local reference validation
- Negative and mutation testing
- Preliminary reference observation
- Continuous integration

### Future v3.x — Experimental Verification

- Manifest discovery experiments
- Repeated reference observations
- Dedicated semantic assessment fixtures
- Evidence-linked trace experiments
- Cross-protocol identity validation
- Improved reproducibility

### Future v4.x — Accounting Experiments

- Internal accounting simulations
- Versioned calculation profiles
- Eligibility rules
- Evidence-linked value assessment
- Allocation analysis

### Future v5.x — Interface Development

- API design
- Client integration
- Reference dashboards
- Audit reports
- Interoperability testing

### Longer-Term Research

- Publisher and platform collaboration
- Contract and governance research
- Institutional interoperability
- Sustainable knowledge circulation

The roadmap is provisional.

Later versions depend on experimental
evidence and resource availability.

---

## 30. Contribution

Contributions are welcome.

Potential contribution areas include:

- Specification review
- JSON Schema improvement
- Security analysis
- Permission evaluation tests
- Semantic integrity research
- Observation methodology
- Origin preservation
- Internal accounting models
- Legal and publishing perspectives
- Translation and documentation

See:

[CONTRIBUTING.md](./CONTRIBUTING.md)

The project welcomes independent criticism
and alternative architectural proposals.

---

## 31. Known Limitations

Kazene Royalty OS v3.1 does not independently
provide:

- Universal external AI adoption
- Universal policy enforcement
- Automatic legal authorization
- Verified rights-holder identity
- Complete semantic understanding
- General factual verification
- Operational external tracking
- Verified economic value recirculation
- Automatic compensation
- Monetary settlement

The current validation results apply only
to the implemented reference tests
and their declared scope.

Actual business deployment requires
separate technical, contractual, legal,
and operational evaluation.

---

## 32. License

See:

- [LICENSE](./LICENSE)
- [Kazene Royalty OS Core Preservation License](./LICENSE-KAZENE-ROYALTY-CORE.md)

The access manifest is not a replacement
for the applicable license text.

Formal compatibility claims must preserve
the core architectural principles.

---

## 33. Core Statement

```text
Access != Authorization

Authorization != Utilization

Utilization != Verified Trace

Reference != Economic Value

Economic Value != Monetary Obligation

Semantic Integrity != Intellectual Agreement

Knowledge Circulation != Knowledge Extraction
```

Knowledge should remain free to evolve.

Its origin should remain identifiable.

Its utilization should remain accountable.

Its transformation should remain distinguishable.

Its value circulation should remain inspectable.

---

## 34. 結語

印税OSは、AIによる知識利用を
全面的に禁止するための仕様ではありません。

知識が利用されるとき、その起源を残す。

知識が変化するとき、原典との関係を残す。

AIが代理として動くとき、責任主体を明確にする。

価値が発生したとき、その還流経路を設計する。

v3.0では、許諾・記録・分配の骨格を定義しました。

v3.1では、その骨格を既存Webへ接続する
機械可読なインターフェースを追加しました。

これから必要なのは、仕様の量産だけではなく、
観測、検証、改善を積み重ねることです。

知識を閉じるのではなく、
知識の循環を設計する。

それがKazene印税OSの基本思想です。

---

**Kazene Royalty OS v3.1.0**

Experimental Knowledge Utilization and Value Recirculation Specification

Kazene Access Bridge v0.1.0

Semantic Integrity Specification v0.1.0

December 2026
