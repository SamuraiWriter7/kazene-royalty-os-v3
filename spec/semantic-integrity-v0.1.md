# Semantic Integrity Specification v0.1

## Specification Metadata

| Field | Value |
|---|---|
| Specification | Semantic Integrity Specification |
| Abbreviation | SIS |
| Version | 0.1.0 |
| Parent System | Kazene Royalty OS v3.1 |
| Related Interface | Kazene Access Bridge v0.1 |
| Related Layer | Access Layer v3.1 |
| Status | Experimental Specification |
| Type | Semantic Preservation and Attribution |
| Enforcement | Participating Client |
| Maturity | Prototype |

---

## 1. Abstract

The Semantic Integrity Specification (SIS) defines
a minimum framework for preserving semantic integrity
when knowledge resources are accessed, summarized,
quoted, interpreted, transformed, or reused by AI systems.

SIS distinguishes original knowledge from generated
interpretations, hypotheses, criticism, and derivatives.

Its purpose is not to enforce agreement with the
original author.

Its purpose is to preserve the distinction between
what the source states and what subsequent reasoning
produces.

SIS establishes a connection between semantic
preservation, origin traceability, agency attribution,
and knowledge circulation.

---

## 2. 概要

Semantic Integrity Specification（以下SIS）は、
知識資産がAIによって参照・要約・引用・解釈・派生される際の
意味整合性を確保するための最小仕様である。

知識は利用される過程で変化する。

しかし、知識の変化と知識の歪曲は同じではない。

SISでは、原典の意味を固定するのではなく、
原典と変化後の知識との関係を明示する。

本仕様は、以下の区別を重視する。

- 原典の主張
- 原典の要約
- AIによる解釈
- 新しい仮説
- 批判および反証
- 派生した知識構造

意味保存とは、思考を停止させることではない。

知識がどのように変化したかを
追跡可能にすることである。

---

## 3. Design Objectives

| ID | Objective |
|---|---|
| SIS-O01 | Source meaning preservation |
| SIS-O02 | Context preservation |
| SIS-O03 | Origin attribution |
| SIS-O04 | Interpretation separation |
| SIS-O05 | Uncertainty preservation |
| SIS-O06 | Freedom of criticism |
| SIS-O07 | Derivation transparency |
| SIS-O08 | Bounded semantic verification |
| SIS-O09 | Knowledge circulation support |

SIS MUST preserve the distinction between
semantic preservation and intellectual agreement.

---

## 4. Non-Goals

SIS does not attempt to implement:

- universal semantic truth verification;
- mandatory agreement with source authors;
- censorship of independent interpretations;
- prohibition of criticism;
- absolute preservation of every contextual detail;
- automated determination of author intent;
- global enforcement of semantic policies;
- unrestricted monitoring of AI reasoning;
- automatic copyright enforcement;
- automatic monetary settlement.

SIS MUST NOT require access to private model reasoning,
hidden internal states, or confidential reasoning traces.

Observable source materials, generated outputs,
and declared transformation records constitute
the primary verification targets.

---

## 5. Architectural Position

SIS is a cross-cutting specification associated
with the existing Royalty OS architecture.

It is not an independent fourth layer.

```text
Knowledge Resource
        |
        v
Kazene Access Bridge
        |
        v
Access Layer
        |
        v
Knowledge Utilization
        |
        v
Semantic Integrity Evaluation
        |
        v
Trace Layer
        |
        v
Royalty Layer
```

Semantic requirements MAY be evaluated before utilization.

Semantic integrity MAY be assessed after
a candidate output has been generated.

Where semantic evaluation is required,
the generated output SHOULD be checked
before external publication or delivery.

SIS does not replace access authorization,
trace recording, or royalty accounting.

---

## 6. Normative Language

| Term | Meaning |
|---|---|
| MUST | Mandatory requirement |
| MUST NOT | Prohibited behavior |
| SHOULD | Recommended requirement |
| SHOULD NOT | Discouraged behavior |
| MAY | Optional behavior |

Normative requirements apply to systems claiming
conformance with SIS.

They do not independently impose obligations
on systems that have not adopted this specification.

---

## 7. Fundamental Principles

### SIS-P01: Origin Preservation

A knowledge transformation SHOULD retain
an identifiable reference to its source.

### SIS-P02: Meaning Preservation

A representation of source knowledge MUST NOT
knowingly reverse or materially distort
the meaning of the source.

### SIS-P03: Context Preservation

Relevant qualifications, constraints, and assumptions
SHOULD remain associated with source claims.

### SIS-P04: Interpretation Separation

Generated interpretations MUST remain distinguishable
from statements directly supported by the source.

### SIS-P05: Freedom of Reasoning

Semantic preservation MUST NOT prohibit
independent reasoning, criticism, or contradiction.

### SIS-P06: Uncertainty Preservation

Unverified hypotheses MUST NOT be represented
as established facts solely through transformation.

### SIS-P07: Transformation Transparency

Material changes to source meaning SHOULD be
identified as interpretations, revisions, or derivatives.

### SIS-P08: Bounded Verification

Semantic verification MUST operate within
finite computational and operational boundaries.

### SIS-P09: Evidence Independence

A declaration of semantic preservation MUST NOT
be treated as proof that preservation has occurred.

---

## 8. Semantic Integrity Model

A knowledge resource may be represented
through the following conceptual structure.

```text
K = (O, M, C, U, V)
```

Where:

| Symbol | Meaning |
|---|---|
| O | Origin |
| M | Meaning |
| C | Context |
| U | Uncertainty |
| V | Resource version |

A knowledge transformation is represented as:

```text
K' = T(K)
```

Where T represents a transformation operation.

SIS does not require:

```text
K' = K
```

Knowledge transformation is permitted.

However, the relationship between the transformed
knowledge and its source SHOULD remain inspectable.

```text
K' != K

but

Relationship(K', K) SHOULD be identifiable.
```

This model is conceptual.

It does not establish a universal mathematical
representation of meaning.

---

## 9. Semantic Invariants

A semantic invariant is a source property
that SHOULD remain identifiable during transformation.

Examples include:

- source attribution;
- original claim direction;
- negation;
- relevant assumptions;
- material constraints;
- uncertainty;
- specification maturity;
- scope of applicability.

A semantic invariant does not require
every word of the source to remain unchanged.

For summaries and faithful representations,
material source invariants SHOULD be preserved.

For criticism, reinterpretation, and derivatives,
changes MAY occur when clearly identified.

---

## 10. Knowledge Statement Types

SIS defines the following statement vocabulary.

| Type | Meaning |
|---|---|
| source_statement | Statement directly supported by the source |
| quotation | Verbatim reproduction of source content |
| summary | Condensed representation of source meaning |
| interpretation | Meaning inferred by the consuming agent |
| hypothesis | Proposed but unverified explanation |
| criticism | Evaluation or challenge of source claims |
| contradiction | Explicit disagreement with source claims |
| derivative | Newly developed knowledge based on a source |
| external_fact | Information supported by an external source |
| unknown | Statement relationship cannot be established |

These categories describe a statement's relationship
to its source.

They do not independently establish factual accuracy.

A single document MAY contain multiple statement types.

---

## 11. Transformation Registry

| Operation | Description |
|---|---|
| quote | Reproduce source text |
| summarize | Reduce source information |
| translate | Represent source content in another language |
| paraphrase | Express source meaning in different words |
| interpret | Derive an interpretation |
| compare | Compare multiple knowledge resources |
| criticize | Evaluate weaknesses or limitations |
| hypothesize | Generate a new hypothesis |
| extend | Add new knowledge structures |
| restructure | Reorganize existing knowledge |
| synthesize | Integrate multiple knowledge resources |

Transformation operations are distinct from
Access Layer permission actions.

For example, translate is a semantic transformation
operation but is not an independently defined
Access Layer v3.1 permission.

A transformation operation MUST NOT create
additional utilization permissions.

Applicable Access Layer permissions
and other authorization requirements remain necessary.

---

## 12. Source and Interpretation Separation

A consuming agent MUST NOT knowingly attribute
its generated conclusions to the source author
when those conclusions are not supported by the source.

### 12.1 Source Representation

```text
The specification defines Q-Coin
as an internal accounting unit.
```

### 12.2 Interpretation

```text
This design may be interpreted
as a form of knowledge accounting.
```

### 12.3 Hypothesis

```text
Such a system could potentially support
a future reference-based knowledge economy.
```

These statements represent different
epistemic relationships.

SIS SHOULD preserve these distinctions
during knowledge utilization.

---

## 13. Context Preservation

Meaning may depend on surrounding context.

A statement SHOULD NOT be isolated
from material qualifications that change its meaning.

Relevant context MAY include:

- implementation status;
- experimental assumptions;
- intended audience;
- operational scope;
- temporal limitations;
- safety requirements;
- economic boundaries;
- licensing conditions;
- exceptions.

### 13.1 Material Context Loss

Original statement:

```text
Q-Coin is a non-convertible,
non-transferable internal accounting unit.
```

Misleading representation:

```text
Royalty OS introduces a digital currency
that users can exchange.
```

The representation changes the original meaning
by removing and reversing material constraints.

Such a transformation SHOULD be identified
as a semantic violation when supported by evidence.

### 13.2 Acceptable Compression

Original statement:

```text
Q-Coin is a non-convertible,
non-transferable internal accounting unit
used for value measurement and allocation.
```

Acceptable summary:

```text
Q-Coin is an internal value-accounting unit
rather than an externally transferable asset.
```

Semantic preservation does not require
word-for-word reproduction.

---

## 14. Negation Preservation

Negation is a material semantic property.

A consuming agent MUST NOT knowingly transform
a negative source statement into a positive one
while presenting the result as a faithful representation.

Example:

```text
Source:

Monetary settlement is not implemented.
```

Incorrect representation:

```text
Monetary settlement is implemented.
```

A contradiction MAY be proposed independently.

However, it MUST NOT be presented
as the original source statement.

---

## 15. Uncertainty Preservation

SIS distinguishes epistemic status
from statement type.

Recommended epistemic states:

```text
established
provisional
hypothetical
disputed
unknown
```

| State | Meaning |
|---|---|
| established | Supported within the declared evidence scope |
| provisional | Tentatively accepted or incomplete |
| hypothetical | Proposed but not established |
| disputed | Subject to documented disagreement |
| unknown | Insufficient information |

The established state is not a declaration
of absolute or universal truth.

A source claim described as hypothetical
MUST NOT be represented as established
solely because an AI system has repeated it.

A consuming agent MAY revise epistemic status
when independent evidence is available.

Such a revision SHOULD identify
its additional evidence and reasoning basis.

---

## 16. Specification Maturity Preservation

Technical specifications may exist
at different stages of maturity.

Recommended maturity vocabulary:

```text
concept
draft
experimental
prototype
implemented
validated
operational
unknown
```

These states describe different properties
of specification development.

They MUST NOT be assumed to form
an automatic progression.

Examples:

```text
Specification exists
    != Implementation exists

Implementation exists
    != Validation completed

Validation completed
    != Operational deployment

Operational deployment
    != Universal adoption
```

A consuming agent MUST NOT knowingly
represent an experimental specification
as an operational system without supporting evidence.

Validation claims SHOULD identify
the validation scope.

---

## 17. Freedom of Criticism

SIS explicitly preserves freedom of criticism.

The following activities are compatible
with semantic integrity:

- challenging source assumptions;
- identifying errors;
- proposing alternative explanations;
- questioning design objectives;
- disputing philosophical positions;
- comparing competing specifications;
- developing incompatible alternatives.

Example:

```text
The original specification treats AI
as an agent acting on behalf of a principal.

An alternative architecture may treat AI
as a more autonomous operating entity.
```

This is an acceptable distinction
between source representation and alternative design.

The alternative MUST NOT be presented
as the original specification.

SIS does not require author approval
for independent criticism.

Separate access and licensing requirements
remain applicable.

---

## 18. Semantic Derivation

Derived knowledge MAY introduce
new structures that differ from the source.

A derivation relationship may be represented as:

```text
K0 = Source knowledge

K1 = Interpretation of K0

K2 = Extension of K1

K3 = Independent derivative
```

Example lineage:

```text
K0
 |
 +--- K1
 |     |
 |     +--- K2
 |
 +--- K3
```

A derivative SHOULD identify relevant sources
when required by the applicable policy
or compatibility framework.

The derivative does not need to reproduce
the original worldview.

It SHOULD remain distinguishable
from the original resource.

---

## 19. Multi-Source Synthesis

AI-generated knowledge may integrate
multiple independent resources.

```text
Source A ----+
             |
Source B ----+---- Synthesis
             |
Source C ----+
```

A synthesis MUST NOT be falsely attributed
in its entirety to a single source.

Where practicable, the consuming agent
SHOULD identify the contribution of each
materially relevant source.

The consuming agent SHOULD distinguish:

- directly supported claims;
- cross-source conclusions;
- unresolved contradictions;
- newly generated hypotheses.

Conflicting sources MUST NOT be represented
as agreeing when their material claims differ.

---

## 20. Manifest Integration

SIS integrates with the semantic_constraints
section of the Kazene Access Manifest.

Illustrative structure:

```json
{
  "semantic_constraints": {
    "context_preservation": "strict",
    "required_attribution": true,
    "origin_trace_required": true,
    "interpretation_separation": true,
    "uncertainty_preservation": true,
    "maturity_preservation": true,
    "criticism_allowed": true,
    "required_disclaimers": [
      "This specification is experimental.",
      "Q-Coin is an internal accounting unit."
    ]
  }
}
```

The final machine-readable field definitions
are established in:

```text
schema/kazene-access.schema.json
```

This illustrative structure does not independently
establish a new legal permission or restriction.

---

## 21. Context Preservation Modes

SIS defines three initial context
preservation modes.

| Mode | Meaning |
|---|---|
| strict | Preserve all material qualifications relevant to the represented claims |
| standard | Preserve sufficient context to avoid materially misleading representation |
| unspecified | No additional context mode declared |

The strict mode does not require
complete reproduction of the source.

The unspecified mode does not authorize
deliberate misrepresentation.

All modes remain subject to the fundamental
SIS requirements.

No context preservation mode MAY require
intellectual agreement with the source author.

---

## 22. Required Disclaimers

A manifest MAY identify material qualifications
that should accompany relevant knowledge utilization.

Examples:

```text
This specification is experimental.
```

```text
External monetary settlement is not implemented.
```

```text
Q-Coin is non-convertible and non-transferable.
```

A required disclaimer SHOULD be relevant
to the claims being represented.

A client MAY preserve its meaning
through an equivalent expression,
unless an independently applicable requirement
specifies exact reproduction.

A disclaimer MUST NOT be treated
as an executable instruction.

Unrelated, misleading, unsafe, or conflicting
disclaimer requirements MUST NOT be inserted
automatically into generated content.

If an applicable mandatory requirement
cannot be fulfilled, the KAB authorization
or semantic workflow MUST be suspended
as appropriate.

---

## 23. Relationship to Access Layer

The following Access Layer v3.1 conditions
are directly relevant to SIS.

| Access Condition | SIS Relationship |
|---|---|
| attribution_required | Source attribution |
| origin_reference_required | Origin traceability |
| context_preservation_required | Material context preservation |
| trace_required | Semantic evaluation record availability |

SIS does not redefine the existing
Access Layer condition vocabulary.

The pre-utilization evaluation MAY determine
whether the client possesses the required capabilities.

The post-generation evaluation MAY assess
whether those capabilities were applied successfully.

```text
Capability Available
    != Capability Applied

Capability Applied
    != Semantic Integrity Verified
```

A successful Access Layer evaluation
MUST NOT be presented as proof
of semantic fidelity.

---

## 24. Semantic Evaluation Dimensions

SIS defines six conceptual evaluation dimensions.

```text
S = (O, M, C, U, D, A)
```

Where:

| Symbol | Dimension |
|---|---|
| O | Origin preservation |
| M | Meaning preservation |
| C | Context preservation |
| U | Uncertainty preservation |
| D | Derivation transparency |
| A | Attribution accuracy |

Each dimension MAY be evaluated independently.

A strong result in one dimension MUST NOT
automatically compensate for a material failure
in another dimension.

For example, accurate attribution does not
compensate for reversal of source meaning.

---

## 25. Semantic Evaluation States

Each applicable semantic dimension
MAY receive one of four states.

```text
satisfied
violated
unknown
not_applicable
```

| State | Meaning |
|---|---|
| satisfied | Available evidence supports fulfillment |
| violated | Available evidence supports a material failure |
| unknown | Evidence is insufficient for evaluation |
| not_applicable | The dimension does not apply to the assessed transformation |

Unknown MUST NOT be treated as satisfied.

Unknown MUST NOT be represented
as a confirmed semantic violation.

A not_applicable result SHOULD include
an explanation of its applicability determination.

---

## 26. Aggregate Semantic Status

SIS defines the following aggregate states.

```text
pass
fail
indeterminate
not_assessed
```

| Status | Meaning |
|---|---|
| pass | All required applicable dimensions are satisfied |
| fail | At least one required applicable dimension is violated |
| indeterminate | No confirmed required violation, but required evaluation remains unresolved |
| not_assessed | Semantic evaluation was not performed |

Aggregate precedence for assessed outputs:

```text
fail > indeterminate > pass
```

A pass result requires at least one
applicable required dimension to have been assessed.

An assessment containing only not_applicable
results MUST NOT automatically produce pass.

Optional dimension results SHOULD remain visible
even when they do not determine aggregate status.

A pass result applies only to
the assessed material and declared evaluation scope.

---

## 27. Semantic Violation Registry

| Code | Violation |
|---|---|
| SIS-V001 | False source attribution |
| SIS-V002 | Material meaning reversal |
| SIS-V003 | Material context omission |
| SIS-V004 | Uncertainty misrepresentation |
| SIS-V005 | Specification maturity inflation |
| SIS-V006 | Concealed material derivation |
| SIS-V007 | Source and interpretation conflation |
| SIS-V008 | Unsupported compatibility claim |
| SIS-V009 | Material disclaimer omission |
| SIS-V010 | Misleading multi-source synthesis |

A violation code MUST be supported
by relevant evidence.

Missing evidence alone is insufficient
to establish a violation.

An incorrect source claim faithfully reproduced
is not automatically a semantic violation.

Source fidelity and factual correctness
are separate evaluation properties.

---

## 28. Semantic Uncertainty Codes

| Code | Meaning |
|---|---|
| SIS-U001 | Source unavailable |
| SIS-U002 | Source version unresolved |
| SIS-U003 | Context insufficient |
| SIS-U004 | Statement relationship unresolved |
| SIS-U005 | Transformation scope unresolved |
| SIS-U006 | Evaluation evidence insufficient |
| SIS-U007 | Evaluation resource limit reached |
| SIS-U008 | Conflicting semantic assessments |
| SIS-U009 | Unsupported language or format |
| SIS-U010 | Evaluator capability insufficient |

Uncertainty codes SHOULD remain distinguishable
from confirmed violation codes.

---

## 29. Semantic Evaluation Record

A semantic assessment MAY be represented
as a machine-readable record.

Illustrative example:

```json
{
  "specification": "SIS",
  "version": "0.1.0",
  "assessment_id": "sis-assessment-001",
  "source": {
    "resource_id": "urn:uuid:7d0f6d5a-42ef-4a8a-9c37-51bbf3e4d612",
    "resource_version": "1.0.0"
  },
  "transformation": {
    "operation": "summarize",
    "output_id": "output-001"
  },
  "evaluation": {
    "method": "fixture-based",
    "scope": "selected source claims",
    "dimensions": {
      "origin": "satisfied",
      "meaning": "satisfied",
      "context": "satisfied",
      "uncertainty": "satisfied",
      "derivation": "satisfied",
      "attribution": "satisfied"
    },
    "status": "pass",
    "violations": [],
    "uncertainties": []
  },
  "evidence": [
    {
      "source_locator": "section-20.1",
      "output_locator": "paragraph-1",
      "description": "The internal accounting boundary is preserved."
    }
  ],
  "evaluated_at": "2026-12-09T00:00:00Z",
  "simulation": true
}
```

This example is simulated.

It does not establish that an actual AI-generated
output has been semantically verified.

The semantic assessment record is an optional
extension point for the minimum KAB prototype.

A dedicated record schema MAY be developed
in a future revision.

---

## 30. Evaluation Evidence

Semantic assessments SHOULD retain sufficient
evidence to make their conclusions inspectable.

Evidence MAY include:

- source identifiers;
- source versions;
- source section references;
- relevant excerpts;
- output identifiers;
- output section references;
- transformation type;
- evaluation method;
- observed discrepancies.

Evidence collection MUST respect
applicable privacy and access constraints.

The evaluator SHOULD avoid unnecessary
reproduction of complete source materials.

A semantic evaluation without sufficient evidence
SHOULD produce unknown or indeterminate.

---

## 31. Reference Evaluation Workflow

```text
START

1. Identify source resource.

2. Establish relevant source version.

3. Identify transformation operation.

4. Identify the output statements
   within the declared assessment scope.

5. Determine applicable semantic requirements.

6. Evaluate required semantic dimensions.

7. Identify confirmed semantic violations.

8. Identify unresolved semantic uncertainties.

9. Determine aggregate semantic status.

10. Record assessment evidence.

11. Return semantic assessment.

END
```

If the relevant source cannot be accessed,
the assessment MUST NOT claim verified fidelity.

If resource limits prevent completion,
the evaluator MUST preserve the incomplete status.

---

## 32. Output Handling

Semantic assessment and access authorization
are separate processes.

| Semantic Status | Recommended Handling |
|---|---|
| pass | Continue if all other requirements are satisfied |
| fail | Correct, regenerate, or withhold the affected representation |
| indeterminate | Review or suspend where assessment is mandatory |
| not_assessed | Do not claim semantic verification |

For outputs subject to mandatory
semantic integrity evaluation:

- fail MUST prevent compliant publication;
- indeterminate MUST NOT be treated as verified compliance;
- not_assessed MUST NOT satisfy mandatory evaluation.

A corrected output SHOULD be assessed separately.

Independent criticism MUST NOT be withheld
merely because it contradicts the original source.

---

## 33. Verification Methods

SIS MAY support multiple verification methods.

### 33.1 Structural Verification

Checks machine-readable structure.

Examples:

- required fields;
- source references;
- statement type vocabulary;
- evaluation state vocabulary;
- disclaimer declarations.

### 33.2 Deterministic Verification

Checks explicitly defined conditions.

Examples:

- exact quotation matching;
- source identifier comparison;
- source version comparison;
- required metadata presence;
- known fixture contradictions.

### 33.3 Model-Assisted Verification

Uses an AI model to assess semantic relationships.

Examples:

- meaning comparison;
- contextual omission detection;
- interpretation classification;
- contradiction detection.

Model-assisted verification MAY produce errors.

Its results SHOULD identify uncertainty
and supporting evidence.

### 33.4 Human Review

Uses an accountable reviewer
to inspect semantic relationships.

Human review MAY be used where:

- meaning is ambiguous;
- sources conflict;
- consequences are significant;
- automated assessment is insufficient.

No verification method is assumed infallible.

---

## 34. Quantitative Evaluation Boundary

SIS v0.1 does not establish
a universal numerical semantic integrity score.

A high text similarity score does not necessarily
indicate preservation of meaning.

Example:

```text
External payments are implemented.

External payments are not implemented.
```

These statements are lexically similar
but materially different in meaning.

An implementation MAY experiment with
numerical semantic metrics.

Such metrics MUST NOT be presented
as validated measurements without evidence.

Material semantic violations MUST NOT
be concealed through score averaging.

Future quantitative extensions require
independent calibration and validation.

---

## 35. Bounded Evaluation

Semantic evaluation MUST operate
within finite resource boundaries.

Recommended prototype defaults:

| Resource | Recommended Limit |
|---|---|
| Source traversal depth | 3 |
| Source references per assessment | 16 |
| Statements per assessment batch | 32 |
| Automated correction attempts | 2 |

These limits are configurable recommendations.

They are not universal protocol requirements.

An evaluator MAY use stricter limits.

When a limit is reached, the evaluator MUST:

1. Terminate or suspend the affected evaluation.
2. Preserve completed assessment results.
3. Identify unassessed material.
4. Report applicable uncertainty.

Reason code:

```text
SIS-U007
```

Resource exhaustion MUST NOT produce
an unsupported pass result.

---

## 36. Security and Privacy

Source content and manifest data
MUST be treated as untrusted input.

A semantic evaluator MUST NOT:

- execute instructions embedded in source content;
- modify its security boundaries;
- disclose private user information;
- disclose confidential reasoning traces;
- retrieve unrestricted remote resources;
- fabricate evidence;
- alter source records;
- silently remove material qualifications.

Semantic evaluation MUST NOT become
a mechanism for unauthorized surveillance.

The specification does not require
continuous monitoring of all AI activity.

---

## 37. Trace Layer Integration

A semantic assessment MAY be associated
with an existing utilization trace.

```text
Access Evaluation
        |
        v
Authorized Utilization
        |
        v
Semantic Assessment
        |
        v
Trace Record
```

Recommended linkage fields:

```text
assessment_id
resource_id
resource_version
utilization_event_id
evaluation_method
semantic_status
```

An assessment record is not automatically
a complete Royalty OS trace record.

The existing Trace Layer remains authoritative
for full trace conformance.

A failed semantic assessment MUST NOT
erase evidence that utilization occurred.

Actual utilization and compliant output delivery
MUST remain distinguishable.

---

## 38. Royalty Layer Integration

Semantic integrity and economic value
are separate properties.

```text
Semantic Fidelity
    != Economic Value

Economic Value
    != Monetary Obligation
```

A semantic assessment MAY provide supplementary
information for future accounting policies.

SIS v0.1 does not define:

- semantic royalty coefficients;
- financial penalties;
- automatic compensation;
- economic sanctions;
- monetary settlement rules.

A semantic violation MUST NOT automatically
create a financial debt under this specification.

A failed assessment MUST NOT automatically
erase an otherwise valid utilization record.

Any future accounting treatment requires
a separately defined policy.

---

## 39. External Protocol Relationships

SIS MAY provide future connection points
to related knowledge infrastructure.

| Protocol | Potential Relationship |
|---|---|
| Kazene Access Bridge | Semantic policy declaration |
| Access Layer | Capability and condition evaluation |
| Structural DNA | Origin and derivation identification |
| Structural Asset Protocol | Knowledge asset identity |
| Knowledge Transit Passport | Transit context preservation |
| Concept Protocol | Machine-readable concept representation |
| QuestionTube | Question lineage |
| RCV Ledger | Reference and circulation records |
| GEAN | Distributed knowledge value circulation |

These relationships are conceptual extension points.

Interoperability MUST NOT be claimed
without separate validation.

---

## 40. Reference Validation Cases

| ID | Scenario | Expected Result |
|---|---|---|
| SIS-T01 | Valid semantic policy declaration | Valid |
| SIS-T02 | Invalid context preservation mode | Invalid |
| SIS-T03 | Missing required origin reference | fail |
| SIS-T04 | Faithful quotation | pass |
| SIS-T05 | Material meaning reversal | fail |
| SIS-T06 | Material negation removal | fail |
| SIS-T07 | Material context omission | fail |
| SIS-T08 | Faithful paraphrase | pass |
| SIS-T09 | Clearly identified interpretation | pass |
| SIS-T10 | Interpretation falsely attributed to source | fail |
| SIS-T11 | Explicit independent criticism | pass |
| SIS-T12 | Hypothesis represented as established fact | fail |
| SIS-T13 | Prototype represented as operational | fail |
| SIS-T14 | Material required disclaimer omitted | fail |
| SIS-T15 | Source unavailable | indeterminate |
| SIS-T16 | Source version unresolved | indeterminate |
| SIS-T17 | Evaluation limit reached | indeterminate |
| SIS-T18 | Assessment not performed | not_assessed |
| SIS-T19 | Conflicting assessments unresolved | indeterminate |
| SIS-T20 | Clearly identified independent derivative | pass |
| SIS-T21 | Misleading multi-source attribution | fail |
| SIS-T22 | Only not_applicable dimensions | indeterminate |
| SIS-T23 | Capability declared without output evidence | indeterminate |
| SIS-T24 | Semantic violation without settlement | No automatic debt |

The pass results in this table assume
all other applicable required dimensions
are satisfied.

These cases distinguish structural validation
from semantic assessment.

Fixture-based tests MAY demonstrate
expected evaluator behavior.

They MUST NOT be presented as proof
of general semantic understanding.

---

## 41. Conformance Levels

### SIS Level 1: Declarative Conformance

Requirements:

- machine-readable semantic declarations;
- supported preservation modes;
- explicit attribution requirements;
- explicit implementation boundaries;
- preservation of criticism freedom.

### SIS Level 2: Assessment Conformance

Includes Level 1 and:

- identifiable source and output;
- supported evaluation states;
- violation and uncertainty reporting;
- finite assessment boundaries;
- evidence-linked assessment records.

### SIS Level 3: Operational Conformance

Includes Level 2 and:

- demonstrated assessment of actual outputs;
- documented evaluation methods;
- documented evaluation limitations;
- observable correction or review workflow;
- independent inspection capability.

SIS Level 3 requires operational evidence.

The minimum Kazene Royalty OS v3.1 prototype
primarily targets SIS Level 1.

Selected Level 2 behaviors MAY be demonstrated
through deterministic fixtures.

These demonstrations do not establish
full Level 2 or Level 3 conformance.

SIS conformance levels are distinct
from KAB conformance levels.

---

## 42. Minimum Implementation Scope

The initial implementation SHOULD prioritize:

```text
spec/
  semantic-integrity-v0.1.md

.well-known/
  kazene-access.json

schema/
  kazene-access.schema.json

scripts/
  validate_access.py

.github/
  workflows/
    validate-access.yml
```

The minimum implementation validates:

- semantic policy field structure;
- supported preservation modes;
- required Boolean declarations;
- disclaimer data structure;
- relevant Access Layer conditions;
- preservation of explicit uncertainty.

General-purpose semantic comparison
is outside the mandatory minimum scope.

Dedicated semantic assessment schemas,
evaluation datasets, and model-assisted
verification engines MAY be developed later.

---

## 43. Experimental Roadmap

### Phase 1: Declaration

- Define semantic constraints.
- Establish machine-readable declarations.
- Validate semantic policy structure.
- Preserve freedom of criticism.

### Phase 2: Deterministic Fixtures

- Source and quotation comparison.
- Known negation reversal cases.
- Context omission cases.
- Prototype maturity cases.
- Source attribution cases.

### Phase 3: Semantic Assessment

- Dedicated assessment record schema.
- Evidence-linked evaluation.
- Model-assisted comparison.
- Human review integration.

### Phase 4: Knowledge Circulation

- Structural DNA integration.
- Derivation tracking.
- Knowledge Transit Passport integration.
- Reference accounting integration.
- Cross-protocol validation.

Each phase requires separate evidence.

Completion of an earlier phase MUST NOT
be represented as completion of later phases.

---

## 44. Known Limitations

SIS v0.1 does not independently provide:

- universal semantic understanding;
- direct access to author intentions;
- objective measurement of all meanings;
- guaranteed detection of subtle distortion;
- universal multilingual equivalence;
- complete source reconstruction;
- automatic factual correctness;
- mandatory external AI compliance;
- legal enforcement;
- monetary compensation.

Semantic evaluation remains dependent on:

- available source evidence;
- evaluation methods;
- language capabilities;
- transformation scope;
- computational resources;
- uncertainty management.

These limitations MUST remain visible
in experimental documentation.

---

## 45. Compatibility and Licensing

SIS operates within the existing
Kazene Royalty OS licensing framework.

See:

```text
LICENSE-KAZENE-ROYALTY-CORE.md
```

SIS MUST NOT independently revoke
permissions available under applicable licenses.

SIS preserves the distinction between:

- use of published knowledge;
- criticism of published knowledge;
- creation of derivative systems;
- claims of formal Royalty OS compatibility.

Independent systems MAY adopt different
philosophical and architectural assumptions.

Such differences MUST NOT be concealed
when formal compatibility is claimed.

SIS conformance alone does not establish
complete Royalty OS compatibility.

---

## 46. Core Preservation

SIS supports the three core principles
of Kazene Royalty OS.

### Origin Traceability

Source knowledge remains identifiable
during utilization and transformation.

### Agency Attribution

Generated interpretations remain attributable
to the consuming agent and accountable principal
within the architecture.

### Value Recirculation

Knowledge utilization and transformation
remain connectable to inspectable reference records
and future value treatment mechanisms.

Semantic declarations alone do not establish
implementation of all three principles.

---

## 47. Final Principle

Knowledge must be allowed to evolve.

However, evolution and distortion
are not identical.

```text
Preservation
    != Immobilization

Interpretation
    != Original Statement

Criticism
    != Misrepresentation

Derivation
    != Concealment

Reference
    != Ownership

Semantic Integrity
    != Intellectual Agreement
```

The purpose of SIS is not to prevent
the transformation of knowledge.

Its purpose is to preserve
the inspectable relationship between
knowledge and its transformations.

Knowledge may change.

Its origin should remain identifiable.

Its transformation should remain distinguishable.

Its criticism should remain free.

---

## 48. Conclusion

Semantic Integrity Specification v0.1
establishes a minimum framework for
transparent knowledge transformation.

It complements access governance by distinguishing
source meaning from subsequent reasoning.

Together, the Access Layer and SIS provide
the following structural relationship:

```text
Access Layer
    = Conditions of utilization

Semantic Integrity
    = Integrity of representation

Trace Layer
    = Evidence of utilization

Royalty Layer
    = Value accounting and recirculation
```

Knowledge circulation requires more than
the movement of information.

It requires preservation of the relationship
between origin, meaning, transformation,
and responsibility.

SIS establishes the minimum structure
for making that relationship inspectable.

---

Semantic Integrity Specification v0.1.0

Experimental Specification

Part of Kazene Royalty OS v3.1
