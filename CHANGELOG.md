# Changelog

All notable changes to Kazene Royalty OS are documented
in this file.

このファイルは、Kazene印税OSの思想・仕様・構造・
サンプル・検証ルールの主要な変更履歴を記録します。

The project preserves three core principles:

- Origin Traceability
- Agency Attribution
- Value Recirculation

本リポジトリは、AIによる著作物および知識資産の利用を、
許諾・記録・価値還流の循環へ接続するための
公開型権利処理OS仕様です。

---

## [Unreleased]

### Planned

- Explicit access manifest discovery experiments
- Repeated external AI reference observations
- Evidence-linked semantic integrity assessments
- Improved policy evaluation fixtures
- Reference trace integration experiments
- Internal accounting simulations
- Cross-protocol interoperability validation

Future changes remain subject to experimental evidence
and implementation feasibility.

---

## [3.1.0] - 2026-12-09

### Kazene Access Bridge and Semantic Integrity

Version 3.1 extends the original Royalty OS core
with a machine-readable access interface,
semantic integrity declarations, and a deterministic
reference validation framework.

印税OS v3.1は、既存の三層構造を維持しながら、
知識提供者の利用方針を機械可読化し、
外部AIとの接続可能性を検証するための拡張仕様です。

### Added

#### Core Extension Specifications

- `spec/access-bridge-v0.1.md`
  - Introduced Kazene Access Bridge (KAB).
  - Defined an experimental interface between
    public knowledge and declared utilization policies.
  - Distinguished content discovery from policy discovery.
  - Defined bounded discovery and validation requirements.

- `spec/access-layer-v3.1.md`
  - Extended the original Access Layer.
  - Introduced four permission states.
  - Introduced three execution decision states.
  - Defined condition evaluation and conflict handling.
  - Preserved uncertainty in authorization decisions.
  - Defined legacy permission conversion principles.

- `spec/semantic-integrity-v0.1.md`
  - Introduced Semantic Integrity Specification (SIS).
  - Defined semantic preservation requirements.
  - Distinguished source statements, interpretations,
    hypotheses, criticism, and derivatives.
  - Preserved freedom of criticism and independent reasoning.
  - Defined semantic evaluation states and uncertainty codes.
  - Introduced evidence-linked assessment concepts.

#### Machine-Readable Access Interface

- `.well-known/kazene-access.json`
  - Introduced the experimental Kazene Access Manifest.
  - Declared resource identity and publisher information.
  - Defined policy scope and utilization conditions.
  - Declared semantic preservation requirements.
  - Included origin and lineage information.
  - Declared trace and internal accounting boundaries.
  - Preserved existing licensing relationships.
  - Distinguished declared policy from verified implementation.

- `schema/kazene-access.schema.json`
  - Introduced JSON Schema Draft 2020-12 validation.
  - Defined supported permission structures.
  - Defined conditional validation rules.
  - Fixed initial non-financial accounting invariants.
  - Defined security and resource boundaries.
  - Rejected contradictory deployment declarations.
  - Introduced conformance declaration consistency checks.

#### Validation Examples

- `examples/robots.txt`
  - Added an illustrative crawler access policy.
  - Added an informational access manifest reference.
  - Distinguished crawler accessibility from
    knowledge utilization authorization.
  - Preserved compatibility with ordinary robots.txt syntax.

- `examples/valid-manifest.json`
  - Added a synthetic positive validation fixture.
  - Demonstrated all four permission states.
  - Included conditional quotation limits.
  - Included a noncommercial utilization condition.

- `examples/policy-conflict.json`
  - Added a structurally valid policy comparison fixture.
  - Demonstrated differing policies for the same resource.
  - Supported unresolved-conflict evaluation tests.

- `examples/invalid-manifest.json`
  - Added an intentionally invalid validation fixture.
  - Included structural, semantic, security,
    licensing, and accounting boundary violations.
  - Supported negative validation testing.

#### Research Observation

- `observations/RE-EXP-001.yaml`
  - Added the initial retrospective reference observation.
  - Recorded reported external AI-assisted discovery
    and reconstruction of Royalty OS concepts.
  - Separated reported observations from interpretations.
  - Preserved missing evidence and uncertainty.
  - Defined candidate future reference experiments.
  - Excluded unsupported compliance and economic claims.

#### Reference Implementation

- `scripts/validate_access.py`
  - Added local JSON Schema validation.
  - Added JSON and YAML parsing safeguards.
  - Added duplicate key detection.
  - Added file size limits.
  - Added logical consistency validation.
  - Added repository reference checks.
  - Added deterministic simulated policy evaluation.
  - Added condition and expiration evaluation.
  - Added policy conflict state evaluation.
  - Added composite decision aggregation.
  - Added legacy permission state conversion.
  - Added bounded local lineage graph inspection.
  - Added positive and negative fixture tests.
  - Added individual mutation tests.
  - Added observation record consistency checks.
  - Added robots.txt example checks.

#### Continuous Integration

- `.github/workflows/validate-access.yml`
  - Added an independent Access Bridge validation workflow.
  - Added Push and Pull Request triggers.
  - Added manual workflow execution.
  - Added Python 3.11 environment setup.
  - Added dependency installation and checks.
  - Added required file checks.
  - Added Python syntax validation.
  - Added reference validator execution.
  - Added validation report artifacts.
  - Added success and failure summaries.
  - Applied read-only repository permissions.
  - Applied execution time limits.

### Changed

- Updated `README.md` for Kazene Royalty OS v3.1.
- Added direct access manifest discovery links.
- Added descriptions of KAB and SIS.
- Expanded documentation of the permission model.
- Clarified the distinction between declarations,
  execution decisions, and utilization records.
- Clarified the relationship between crawler access,
  utilization policies, and existing licenses.
- Clarified Q-Coin's non-financial accounting boundary.
- Added implementation and validation status tables.
- Added documentation of RE-EXP-001.
- Added continuous integration documentation.
- Reorganized the development roadmap around
  observation, validation, and incremental experiments.
- Corrected Markdown formatting in the previous README.
- Replaced historical license-selection guidance
  with references to the existing licensing framework.

### Defined

#### Permission States

```text
allow
deny
conditional
undefined
```

Permission declarations do not independently
establish execution authorization.

#### Execution Decisions

```text
permit
block
defer
```

Unknown authority, undefined permissions,
unresolved conflicts, and insufficient evidence
must not become automatic authorization.

#### Composite Decision Precedence

```text
block > defer > permit
```

Composite utilization requires all applicable
actions to be evaluated.

#### Semantic Integrity Dimensions

```text
S = (O, M, C, U, D, A)
```

- O: Origin preservation
- M: Meaning preservation
- C: Context preservation
- U: Uncertainty preservation
- D: Derivation transparency
- A: Attribution accuracy

These dimensions constitute a conceptual
evaluation framework.

A universal quantitative semantic score
is not defined in this release.

#### Semantic Assessment States

```text
pass
fail
indeterminate
not_assessed
```

Semantic declarations do not independently
prove semantic fidelity.

#### Resource Boundaries

| Resource | Maximum |
|---|---:|
| Manifest size | 65,536 bytes |
| Conditions per action | 32 |
| Lineage traversal depth | 3 |
| Remote references | 16 |
| Declared remote request timeout | 5 seconds |

Effective resource limits cannot exceed
trusted client-side boundaries.

Remote traversal is not implemented
in the current reference validator.

### Preserved

The following v3.0 architectural principles remain unchanged.

- Access Layer
- Trace Layer
- Royalty Layer
- Origin Traceability
- Agency Attribution
- Value Recirculation
- Non-Financial Principle
- Minimum Circulation Principle

The original v3.0 core specification remains available:

`spec/royalty-os-v3.0-core-spec.yaml`

The original accounting coefficients remain preserved
in the declarative v3.1 manifest profile.

| Action | Coefficient |
|---|---:|
| view | 1.0 |
| summarize | 1.5 |
| quote | 1.2 |
| embed | 1.3 |
| external_response | 2.0 |
| retraining | null |

The preservation of an accounting coefficient
does not authorize the corresponding action.

### Security

- Preserved read-only GitHub Actions permissions.
- Rejected automatic privilege escalation.
- Rejected authentication bypass declarations.
- Rejected executable policy declarations.
- Rejected unsupported private network access declarations.
- Rejected automatic external log submission.
- Rejected required confidential reasoning disclosure.
- Rejected unsupported personal information disclosure.
- Enforced bounded local validation.
- Rejected invalid manifest self-authorization.
- Preserved uncertainty when verification is incomplete.

### Intellectual Freedom

- Preserved independent criticism.
- Preserved independent interpretation.
- Preserved independent verification.
- Preserved derivative knowledge development.
- Rejected mandatory intellectual agreement.
- Distinguished semantic preservation
  from philosophical or ideological agreement.

The access manifest does not independently
override existing licenses or statutory rights.

### Economic Boundaries

Q-Coin remains a non-financial internal accounting unit.

The following remain outside the current implementation:

- Fiat conversion
- User-to-user Q-Coin transfer
- External wallets
- External token markets
- Asset redemption
- Automatic financial charges
- Operational monetary settlement

Internal accounting formula execution remains disabled
in the current Access Bridge manifest.

No monetary obligation is created solely
by publishing, discovering, or validating the manifest.

### Validation

The initial Access Bridge GitHub Actions workflow
was reported to have passed on December 9, 2026.

The validation milestone covers the implemented
local reference tests.

Validation scope includes:

- JSON Schema meta-validation
- Public manifest validation
- Positive fixture validation
- Conflict fixture validation
- Invalid manifest rejection
- Logical consistency checks
- Simulated permission evaluation
- Condition boundary testing
- Individual mutation testing
- Local lineage cycle detection
- Resource limit testing
- Observation record consistency
- Robots.txt example checks

Validation results should be interpreted within
the scope of the implemented reference tests.

Passing CI does not establish:

- Verified publisher authority
- General semantic fidelity
- Actual external AI compliance
- Operational KAB interoperability
- Full Royalty OS compatibility
- Verified economic value recirculation

### Research

Added RE-EXP-001 as the initial retrospective
reference observation record.

Observation date:

2026-12-03

Record preparation date:

2026-12-09

The observation concerns reported external AI-assisted
discovery and reconstruction of Royalty OS concepts.

Evidence remains partial.

The original response is not fully preserved.

Independent replication has not been performed.

The observation does not establish manifest discovery,
policy compliance, verified utilization,
or economic value recirculation.

### Compatibility

Version 3.1 preserves the original
three-layer Royalty OS architecture.

Kazene Access Bridge is introduced
as an additional interface.

Semantic Integrity is introduced
as a cross-cutting specification.

Neither component replaces the original
Access, Trace, and Royalty layers.

The new permission model extends the legacy
Boolean representation.

Legacy permission mapping:

```text
true    -> allow

false   -> deny

missing -> undefined
```

Conditional and undefined states cannot always
be converted back to legacy Boolean permissions
without information loss.

The v3.1 extension is architecturally compatible
with the original core principles.

Complete implementation-level backward compatibility
has not been established.

### Conformance Targets

```text
KAB Level 2

SIS Level 1
```

The current implementation demonstrates
selected behaviors relevant to these targets.

Formal conformance remains subject
to additional evidence and validation.

### Limitations

This release does not provide:

- Production royalty processing
- Automatic legal authorization
- Universal access policy enforcement
- Verified external AI adoption
- General-purpose semantic assessment
- Operational external reference tracking
- Verified value distribution
- Monetary settlement

The access manifest remains experimental.

Repository placement does not establish
domain-root well-known deployment.

### Milestone

Version 3.0 established the conceptual core
of royalty-processing architecture.

Version 3.1 introduces an experimentally
validated local access-policy framework.

```text
Core Specification
        |
        v
Machine-Readable Declaration
        |
        v
Structural Validation
        |
        v
Simulated Policy Evaluation
        |
        v
Future Operational Experiments
```

印税OS v3.1は、
権利処理の概念仕様から、
知識利用方針を機械的に検証できる
実験的インターフェースへの移行を示します。

---

## [3.0.0] - 2026-03-21

### Added

- `README.md` を追加
- `CONTRIBUTING.md` を追加
- `LICENSE` を追加
- `CITATION.cff` を追加
- `spec/royalty-os-v3.0-core-spec.yaml` を追加
- `schema/royalty-os-v3.0-core.schema.json` を追加
- `examples/sample-trace-log.yaml` を追加
- `examples/sample-allocation-report.yaml` を追加

### Defined

- 印税OS v3.0 を、AIアクセスを許諾・ログ・分配の
  正規循環へ変換する権利処理OSとして定義
- Qコインを非換金・非譲渡・内部会計単位として定義
- AIを利用者または契約主体の代理エージェントとして
  扱う原則を定義
- Access / Trace / Royalty の3レイヤー構造を定義
- 安全線と危険線を明文化
- YAML仕様、JSON Schema、サンプルログ、
  分配レポートの最小構成を公開

### Notes

- v3.0 は完成版ではなく、公開可能な
  Core Specification として位置づける
- 今後は v3.x 系で仕様の微調整、
  サンプル拡張、検証ルール整備を進める
- v7.0 は将来的な決定版 /
  Civilization Specification を想定

---

## Versioning Policy

Kazene Royalty OS uses a three-part
versioning structure.

```text
MAJOR.MINOR.PATCH
```

### Major

Large architectural or philosophical changes.

Examples:

- Fundamental changes to the layer architecture
- Fundamental changes to the Q-Coin definition
- Changes to the agency attribution principle
- Incompatible changes to core protocols

### Minor

Additive or architectural extensions that
preserve the core design principles.

Examples:

- New protocol interfaces
- New permission states
- Additional semantic constraints
- New machine-readable declarations
- Additional validation mechanisms
- New experimental interfaces

A minor version does not automatically guarantee
complete implementation-level backward compatibility.

Any incompatible behavior or lossy conversion
should be documented explicitly.

### Patch

Corrections and limited improvements.

Examples:

- Typographical corrections
- Documentation clarification
- Validation bug fixes
- Non-breaking fixture corrections
- Implementation consistency improvements

Changes to required fields or accepted
permission structures must be evaluated
for compatibility impact.

### Component Versioning

Individual extension specifications
may use independent version numbers.

| Component | Current Version |
|---|---|
| Kazene Royalty OS | 3.1.0 |
| Royalty OS Core | 3.0.0 |
| Kazene Access Bridge | 0.1.0 |
| Access Layer | 3.1.0 |
| Semantic Integrity | 0.1.0 |
| Access Manifest Schema | 0.1.0 |
| Observation Record | 0.1.0 |

A component version must not be confused
with the parent system version.

---

## Development Roadmap

### Future v3.x — Experimental Verification

- Manifest discovery experiments
- Repeated reference observations
- Dedicated observation schemas
- Semantic assessment fixtures
- Evidence preservation
- Reference trace experiments
- Legacy compatibility improvements
- Work, publisher, and contract scope examples

### Future v4.x — Internal Accounting Experiments

- Versioned accounting formulas
- Verified utilization eligibility
- Internal Q-Coin calculation
- Virtual allocation simulation
- Evidence-linked accounting receipts
- Accounting consistency validation

### Future v5.x — Interface Development

- API specification
- Compatible reference clients
- Audit interfaces
- Author and publisher dashboards
- Cross-protocol integration experiments

### Longer-Term Research

- Publisher and platform collaboration
- Contract model research
- Institutional governance
- Interoperability validation
- Sustainable knowledge circulation

### Civilization Specification

The long-term Civilization Specification
remains a research objective.

Its development depends on demonstrated
technical, institutional, and operational feasibility.

The roadmap does not constitute
a guaranteed implementation schedule.

---

## Core Invariants

The following architectural principles
must remain distinguishable throughout
future development.

```text
Access != Authorization

Authorization != Utilization

Utilization != Verified Trace

Reference != Economic Value

Economic Value != Monetary Obligation

Semantic Integrity != Intellectual Agreement

Declaration != Implementation

Implementation != Validation

Validation != Operational Adoption
```

---

## Notes on History

This changelog is not merely a record
of software modifications.

It is also a record of structural evolution.

この変更履歴は、単なる更新記録ではなく、
印税OSの構造的な系譜を可視化するログです。

```text
2026-03-21

v3.0.0
Core Architecture
        |
        v

2026-12-09

v3.1.0
Machine-Readable Access Interface
        |
        v

Future
Evidence-Linked Knowledge Circulation
```

The objective is not unlimited expansion.

The objective is gradual development
through specification, observation,
validation, and accountable improvement.

思想の震源を残し、
仕様の変化を残し、
検証の結果を残す。

印税OS自身の進化もまた、
起源追跡性の対象となります。

---

Kazene Royalty OS

Origin Traceability
Agency Attribution
Value Recirculation
