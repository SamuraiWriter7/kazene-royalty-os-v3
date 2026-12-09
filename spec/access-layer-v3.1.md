# Kazene Royalty OS — Access Layer v3.1

## Specification Metadata

| Field | Value |
|---|---|
| Specification | Kazene Access Layer |
| Version | 3.1.0 |
| Parent System | Kazene Royalty OS |
| Base Version | 3.0 |
| Interface | Kazene Access Bridge v0.1 |
| Status | Experimental Specification |
| Type | Declarative Permission and Evaluation Model |
| Enforcement | Client-side Policy Evaluation |
| Settlement | Out of Scope |

---

## 1. Abstract

The Kazene Access Layer v3.1 extends the existing
Royalty OS v3.0 permission model into a machine-readable,
condition-aware access policy architecture.

The specification separates:

- permission declaration;
- resource scope;
- condition evaluation;
- publisher authority;
- policy conflict resolution;
- execution decisions;
- evaluation records.

The Access Layer does not independently establish
legal ownership, contractual authority, or monetary obligations.

Its purpose is to provide a transparent and deterministic
policy evaluation structure for participating AI systems.

---

## 2. 概要

印税OS Access Layer v3.1は、
既存の許諾管理構造を拡張し、
知識資産の利用条件を機械可読形式で定義する。

従来のv3.0では、主としてBoolean形式によって
利用の可否を表現していた。

v3.1では、利用方針そのものと、
具体的な利用要求に対する実行判定を分離する。

これにより、許可・拒否だけでなく、
条件付き許可や未確定状態を扱うことが可能になる。

本仕様の目的は、知識の流通を停止させることではない。

知識利用の境界を明確にし、
透明性と検証可能性を確保することである。

---

## 3. Design Principles

| ID | Principle |
|---|---|
| AL-P01 | Explicit Permission |
| AL-P02 | Declaration and Decision Separation |
| AL-P03 | Scope Awareness |
| AL-P04 | Conditional Authorization |
| AL-P05 | Uncertainty Preservation |
| AL-P06 | Conflict Awareness |
| AL-P07 | Agency Attribution |
| AL-P08 | Backward Compatibility |
| AL-P09 | Bounded Evaluation |
| AL-P10 | Non-Financial Access Governance |

The Access Layer MUST NOT interpret the absence
of a restriction as automatic authorization.

The Access Layer MUST NOT interpret uncertainty
as verified prohibition.

Unknown information MUST remain distinguishable
from confirmed information.

---

## 4. Architectural Position

The existing three-layer architecture is preserved.

```text
External Resource
        |
        v
Kazene Access Bridge
        |
        v
+------------------------------+
| Access Layer v3.1            |
|                              |
| Resource Identification      |
| Permission Declaration       |
| Scope Evaluation             |
| Condition Evaluation         |
| Authority Evaluation         |
| Conflict Resolution          |
| Execution Decision           |
+------------------------------+
        |
        v
Trace Layer
        |
        v
Royalty Layer
```

The Access Layer determines whether a requested
utilization may proceed through the Royalty OS
authorization path.

The Trace Layer records relevant utilization events.

The Royalty Layer processes eligible accounting records.

Each layer remains logically independent.

---

## 5. Normative Language

| Term | Meaning |
|---|---|
| MUST | Mandatory requirement |
| MUST NOT | Prohibited behavior |
| SHOULD | Recommended requirement |
| SHOULD NOT | Discouraged behavior |
| MAY | Optional behavior |

These requirements apply to implementations claiming
conformance with this specification.

They do not independently impose obligations
on systems that have not adopted this protocol.

---

## 6. Formal Access Model

An access evaluation is defined as:

```text
E = evaluate(R, A, P, C, S, L, T)
```

Where:

| Symbol | Meaning |
|---|---|
| R | Resource |
| A | Requested action |
| P | Declared permission |
| C | Evaluation context |
| S | Applicable scope |
| L | License and authority constraints |
| T | Trace requirements |

The evaluation returns:

```text
E = (decision, reason_codes)
```

The decision belongs to:

```text
D = {permit, block, defer}
```

The permission state belongs to:

```text
P = {allow, deny, conditional, undefined}
```

Permission and decision are distinct variables.

```text
P != D
```

A declared permission does not automatically determine
the final execution decision.

---

## 7. Resource Model

A resource represents an identifiable knowledge asset.

Supported resource categories MAY include:

- document;
- article;
- specification;
- concept;
- dataset;
- schema;
- software;
- research material;
- creative work.

A resource descriptor SHOULD contain:

```json
{
  "id": "urn:uuid:7d0f6d5a-42ef-4a8a-9c37-51bbf3e4d612",
  "name": "Example Knowledge Resource",
  "type": "concept-specification",
  "version": "1.0.0",
  "uri": "https://example.org/resources/example",
  "maturity": "prototype"
}
```

The resource identifier MUST be stable within its
declared identity scope.

A resource identifier does not independently prove
authorship, ownership, or authority.

The resource version SHOULD be maintained separately
from the persistent resource identifier.

---

## 8. Action Registry

The following action vocabulary is inherited
from Royalty OS v3.0.

| Action | Description |
|---|---|
| view | Read or inspect a resource |
| summarize | Generate a summary |
| quote | Reproduce a portion of a resource |
| embed | Generate or store an embedding |
| external_response | Use a resource in an external response |
| retraining | Use a resource for model training or retraining |

An unknown action MUST resolve to undefined.

New actions MUST NOT inherit unrelated permissions.

### 8.1 Action Independence

The permission granted for one action MUST NOT
automatically authorize another action.

Examples:

```text
view = allow
```

Does not imply:

```text
retraining = allow
```

Similarly:

```text
summarize = allow
```

Does not imply:

```text
external_response = allow
```

### 8.2 Composite Actions

A utilization request MAY require multiple actions.

Example:

```text
Read resource
    |
Summarize resource
    |
Generate external response
```

Required permissions:

```text
view
summarize
external_response
```

Every applicable action MUST be evaluated.

An action sequence MUST NOT proceed through KAB
unless all required actions receive permit decisions.

---

## 9. Permission States

The Access Layer defines four permission states.

```text
allow
deny
conditional
undefined
```

### 9.1 Allow

The declared policy explicitly permits the action.

Example:

```json
{
  "state": "allow"
}
```

An allow state remains subject to:

- applicable scope;
- publisher authority;
- license constraints;
- contractual constraints;
- trace requirements;
- security boundaries.

### 9.2 Deny

The declared policy explicitly denies the action.

Example:

```json
{
  "state": "deny"
}
```

A conforming client MUST NOT execute the action
through the KAB authorization path.

This does not independently invalidate permissions
established by applicable law or other legal instruments.

### 9.3 Conditional

The declared policy permits an action only if
specified conditions are satisfied.

Example:

```json
{
  "state": "conditional",
  "conditions": [
    {
      "type": "attribution_required",
      "value": true
    }
  ]
}
```

All declared conditions MUST be evaluated.

### 9.4 Undefined

No explicit permission determination is available.

Example:

```json
{
  "state": "undefined"
}
```

Undefined MUST NOT be interpreted as allow.

Undefined MUST NOT be represented as an explicit denial.

A missing action declaration MUST resolve to undefined.

---

## 10. Permission Structure

Each permission is represented by an independent object.

Example:

```json
{
  "permissions": {
    "view": {
      "state": "allow"
    },
    "summarize": {
      "state": "conditional",
      "conditions": [
        {
          "type": "attribution_required",
          "value": true
        }
      ]
    },
    "quote": {
      "state": "conditional",
      "conditions": [
        {
          "type": "attribution_required",
          "value": true
        },
        {
          "type": "maximum_quote_characters",
          "value": 300
        }
      ]
    },
    "embed": {
      "state": "undefined"
    },
    "external_response": {
      "state": "conditional",
      "conditions": [
        {
          "type": "origin_reference_required",
          "value": true
        }
      ]
    },
    "retraining": {
      "state": "deny"
    }
  }
}
```

This example is illustrative.

It does not establish the actual legal permissions
of the Royalty OS repository or any external resource.

The final machine-readable constraints are defined in:

```text
schema/kazene-access.schema.json
```

---

## 11. Scope Model

Permission scope defines the boundaries
within which a policy applies.

The following dimensions MAY be supported.

| Scope Dimension | Description |
|---|---|
| resource | Applicable resource identity |
| version | Applicable resource version |
| principal | Accountable user or organization |
| purpose | Declared utilization purpose |
| usage | Commercial or non-commercial use |
| time | Policy validity interval |
| contract | Applicable contractual context |

### 11.1 Usage Categories

```text
commercial
noncommercial
reference_only
archive_only
unknown
```

Unknown usage MUST NOT automatically satisfy
a restricted usage condition.

### 11.2 Resource Scope

A manifest MUST identify the resource or resources
to which it applies.

A repository-level manifest MUST NOT automatically
authorize unrelated repositories.

A domain-level manifest MUST NOT automatically
authorize unrelated third-party content.

### 11.3 Scope Evaluation

Scope evaluation returns:

```text
match
mismatch
unknown
```

| Scope Result | Meaning |
|---|---|
| match | Request falls within declared scope |
| mismatch | Request falls outside declared scope |
| unknown | Applicable scope cannot be established |

An explicit scope mismatch MUST produce block
when the scope is an applicable restriction.

Uncertainty about whether a policy applies
MUST produce defer.

---

## 12. Condition Model

A condition is a machine-readable requirement
associated with a permission.

The minimum condition structure is:

```json
{
  "type": "condition_identifier",
  "value": true
}
```

Conditions MUST be interpreted as data.

Conditions MUST NOT be treated as executable code.

### 12.1 Condition Evaluation States

Every condition evaluation returns one of:

```text
satisfied
unsatisfied
unknown
```

| State | Meaning |
|---|---|
| satisfied | Requirement can be fulfilled or has been fulfilled |
| unsatisfied | Requirement cannot be fulfilled or has failed |
| unknown | Available evidence is insufficient |

For requirements that apply to future execution,
satisfied means that the client can enforce the
requirement during execution.

It does not mean that the future action has already
been completed.

---

## 13. Condition Registry

The following condition types form the initial
Access Layer v3.1 vocabulary.

| Condition Type | Value Type | Meaning |
|---|---|---|
| attribution_required | Boolean | Attribution must be preserved |
| origin_reference_required | Boolean | Source reference must be retained |
| context_preservation_required | Boolean | Relevant source context must be preserved |
| trace_required | Boolean | Required utilization record must be supported |
| maximum_quote_characters | Integer | Maximum permitted quotation length |
| noncommercial_only | Boolean | Commercial utilization is excluded |
| principal_required | Boolean | Accountable principal must be established |
| valid_until | Timestamp | Policy expiration boundary |

Unknown condition types MUST NOT be silently ignored.

An unknown condition MUST return unknown.

### 13.1 Boolean Conditions

A Boolean condition with value true
activates the corresponding requirement.

A Boolean condition with value false
does not impose that requirement.

A false value MUST NOT be interpreted
as an instruction to conceal attribution,
destroy lineage, or bypass logging.

Independent license and core requirements
remain applicable.

### 13.2 Quotation Length

The maximum_quote_characters value MUST be
a non-negative integer.

The evaluation compares the proposed cumulative
quotation length against the declared limit.

For the reference implementation,
quotation length is measured in Unicode code points.

Repeated quotations within the same utilization
request SHOULD be counted cumulatively.

A quotation limit is a declared policy condition.

It MUST NOT be presented as a universal determination
of legally permissible quotation length.

### 13.3 Expiration

The valid_until condition MUST use an explicit
timezone-aware timestamp.

The condition is satisfied only when:

```text
evaluation_time < valid_until
```

At or after the expiration boundary,
the condition is unsatisfied.

If the evaluation time is unavailable or invalid,
the result is unknown.

---

## 14. Condition Composition

KAB v0.1 adopts conjunction as its default
condition composition model.

```text
C = C1 AND C2 AND ... AND Cn
```

All required conditions MUST be satisfied
before a conditional permission can produce permit.

| Condition Results | Combined Result |
|---|---|
| All satisfied | satisfied |
| At least one unsatisfied | unsatisfied |
| No unsatisfied, at least one unknown | unknown |

An empty condition list MUST NOT be accepted
for a conditional permission.

Such a permission declaration is invalid.

Complex Boolean expressions, arbitrary predicates,
and executable policy scripts are outside
the minimum prototype scope.

---

## 15. Evaluation Context

Permission evaluation requires an explicit context.

Example:

```json
{
  "request_id": "request-001",
  "resource_id": "urn:uuid:7d0f6d5a-42ef-4a8a-9c37-51bbf3e4d612",
  "resource_version": "1.0.0",
  "action": "quote",
  "agent_id": "agent-001",
  "principal_id": "principal-001",
  "usage": "noncommercial",
  "quote_characters": 120,
  "capabilities": {
    "attribution": true,
    "origin_reference": true,
    "context_preservation": true,
    "local_trace": true
  },
  "evaluation_time": "2026-12-09T00:00:00Z"
}
```

The evaluation context is separate
from the published access manifest.

A client MUST NOT allow a manifest to fabricate
or overwrite its trusted evaluation context.

Client capability declarations are not,
by themselves, independent proof of actual execution.

---

## 16. Authority Evaluation

Publisher authority is evaluated separately
from resource identity.

The Access Layer defines:

```text
verified
unverified
invalid
```

| State | Meaning |
|---|---|
| verified | Authority established for the relevant scope |
| unverified | Authority has not been established |
| invalid | Available evidence establishes a relevant authority failure |

A publisher identity appearing in a manifest
does not establish verified authority.

An HTTPS connection alone does not establish
copyright ownership or contractual authority.

Authority verification MAY consider:

- trusted publication channels;
- established contractual records;
- verified publisher credentials;
- trusted resource metadata;
- independently validated signatures.

The prototype MAY use simulated authority states
for deterministic validation tests.

Simulated authority MUST NOT be represented
as real-world verification.

---

## 17. License Relationship

The Access Layer MUST distinguish:

```text
Policy Declaration
License Permission
Contractual Authorization
Applicable Law
Technical Execution
```

These are related but independent concepts.

A manifest MUST NOT automatically:

- revoke previously granted license permissions;
- establish copyright ownership;
- create contractual consent;
- override statutory rights;
- establish a payment obligation.

The existing Royalty OS Core Preservation License
remains relevant to compatibility claims.

See:

```text
LICENSE-KAZENE-ROYALTY-CORE.md
```

A restrictive manifest does not necessarily
invalidate broader permissions available
through an independent legal basis.

The Access Layer evaluates the KAB authorization path,
not every possible legal utilization path.

---

## 18. Policy Conflict Model

A policy conflict exists when applicable information
contains unresolved or incompatible requirements.

Examples:

- conflicting permission declarations;
- inconsistent resource scope;
- conflicting license information;
- inconsistent authority claims;
- incompatible contractual requirements;
- inconsistent policy versions.

Conflict status is represented as:

```text
none
resolved
unresolved
```

| Status | Meaning |
|---|---|
| none | No identified conflict |
| resolved | Conflict resolved using an established rule |
| unresolved | Conflict remains undetermined |

An unresolved conflict MUST prevent permit.

A client MUST NOT silently select the most permissive
policy merely to complete a utilization request.

---

## 19. Policy Specificity

Policies MAY be declared at different resource scopes.

```text
Domain
   |
Repository
   |
Resource
   |
Resource Version
```

A more specific policy MAY refine a broader policy.

However, specificity alone does not establish
authority to override an existing restriction.

A less specific allow declaration MUST NOT bypass
an applicable explicit denial.

Where policy precedence cannot be established,
the result MUST be defer.

The client SHOULD retain the policy identifiers
used in the evaluation record.

---

## 20. Execution Decision Model

The Access Layer defines three execution decisions.

```text
permit
block
defer
```

### 20.1 Permit

All applicable KAB authorization requirements
have been satisfied.

The action MAY proceed within its evaluated scope.

A permit decision does not independently establish
universal legal authorization.

### 20.2 Block

An applicable explicit restriction
or confirmed condition failure prevents execution
through the KAB authorization path.

### 20.3 Defer

Required information, authority, conditions,
or policy applicability remains unresolved.

The action MUST NOT automatically proceed.

Defer is a distinct state.

It is not equivalent to block.

```text
block = confirmed restriction

defer = unresolved authorization
```

---

## 21. Decision Matrix

| Permission | Scope | Conditions | Additional Checks | Decision |
|---|---|---|---|---|
| allow | match | satisfied or absent | satisfied | permit |
| allow | match | unknown | satisfied | defer |
| allow | mismatch | any | any | block |
| deny | match | any | no unresolved applicability conflict | block |
| conditional | match | satisfied | satisfied | permit |
| conditional | match | unsatisfied | satisfied | block |
| conditional | match | unknown | satisfied | defer |
| undefined | any | any | any | defer |
| any | unknown | any | any | defer |
| any | any | any | unresolved conflict | defer |
| any | any | any | unverified authority | defer |
| any | any | any | confirmed invalid authority | block |
| any | any | any | missing required trace capability | defer |

The matrix describes the minimum policy evaluation
behavior expected from conforming clients.

Manifest validity, policy applicability, and authority
MUST be established before a permission declaration
is treated as an applicable authorization rule.

Independent technical security controls MAY prevent
execution regardless of the KAB decision.

---

## 22. Reference Evaluation Algorithm

The following algorithm defines the reference
decision order for the minimum implementation.

```text
START

1. Validate manifest.

   If missing, unsupported, or invalid:
       return defer

2. Verify resource identity and policy applicability.

   If applicability is unknown:
       return defer

   If manifest does not describe the requested resource:
       return defer

3. Evaluate publisher authority.

   If authority is invalid:
       return block

   If authority is unverified:
       return defer

4. Evaluate policy conflicts.

   If conflict is unresolved:
       return defer

5. Resolve requested action permission.

   If action is unknown:
       return defer

   If action declaration is missing:
       return defer

   If permission state is undefined:
       return defer

6. Evaluate applicable scope restrictions.

   If scope restriction is violated:
       return block

   If scope is unknown:
       return defer

7. Evaluate permission state.

   If permission is deny:
       return block

8. Evaluate all permission conditions.

   If any condition is unsatisfied:
       return block

   If any condition is unknown:
       return defer

9. Evaluate applicable license and contract constraints.

   If an applicable restriction is confirmed:
       return block

   If required information is unresolved:
       return defer

10. Evaluate mandatory principal and trace requirements.

    If an accountable principal cannot be established:
        return defer

    If required trace capability is unavailable:
        return defer

11. Return permit.

END
```

The reference algorithm is a policy evaluator.

Actual execution remains subject to independent
system security controls and resource limits.

---

## 23. Composite Decision Aggregation

A utilization sequence MAY require several actions.

Let:

```text
D1, D2, ..., Dn
```

represent the decisions of the required actions.

The aggregate decision is determined as follows:

| Individual Decisions | Aggregate Decision |
|---|---|
| All permit | permit |
| At least one block | block |
| No block, at least one defer | defer |

The aggregate precedence is:

```text
block > defer > permit
```

This precedence applies to execution decisions
within a composite utilization request.

It MUST NOT be interpreted as a universal rule
for resolving legal or licensing conflicts.

---

## 24. Reason Codes

Every evaluation result SHOULD contain
at least one machine-readable reason code.

| Code | Meaning |
|---|---|
| AL-000 | Authorization requirements satisfied |
| AL-101 | Explicit permission denial |
| AL-102 | Condition unsatisfied |
| AL-103 | Scope restriction violated |
| AL-104 | Confirmed authority failure |
| AL-105 | Applicable license or contract restriction |
| AL-201 | Permission undefined |
| AL-202 | Condition evaluation unknown |
| AL-203 | Scope applicability unknown |
| AL-204 | Publisher authority unverified |
| AL-205 | Unresolved policy conflict |
| AL-206 | Manifest missing |
| AL-207 | Manifest invalid |
| AL-208 | Unknown action |
| AL-209 | Required trace capability unavailable |
| AL-210 | Resource identity or applicability unresolved |
| AL-211 | Accountable principal unresolved |
| AL-212 | License or contract information unresolved |
| AL-213 | Unsupported specification version |
| AL-214 | Evaluation resource limit reached |

Reason codes SHOULD remain stable across
backward-compatible specification revisions.

Human-readable explanations MAY accompany reason codes.

Human-readable explanations MUST NOT replace
machine-readable decision values.

---

## 25. Evaluation Record

A reference evaluation result MAY be represented as:

```json
{
  "evaluation_id": "evaluation-001",
  "request_id": "request-001",
  "resource_id": "urn:uuid:7d0f6d5a-42ef-4a8a-9c37-51bbf3e4d612",
  "resource_version": "1.0.0",
  "policy_version": "0.1.0",
  "action": "quote",
  "permission_state": "conditional",
  "scope_result": "match",
  "authority_status": "verified",
  "conflict_status": "none",
  "condition_results": [
    {
      "type": "attribution_required",
      "result": "satisfied"
    },
    {
      "type": "maximum_quote_characters",
      "result": "satisfied"
    }
  ],
  "decision": "permit",
  "reason_codes": [
    "AL-000"
  ],
  "evaluated_at": "2026-12-09T00:00:00Z",
  "execution_status": "not_started"
}
```

This example represents a simulated evaluation.

It does not demonstrate real-world authority verification.

### 25.1 Evaluation and Execution Separation

A successful evaluation does not establish
that utilization has occurred.

Execution status SHOULD distinguish:

```text
not_started
completed
failed
aborted
unknown
```

A permit decision with execution_status not_started
MUST NOT be counted as a completed utilization event.

---

## 26. Policy Snapshot

The client SHOULD retain sufficient information
to identify the policy used in an evaluation.

A policy snapshot MAY contain:

```text
manifest_uri
manifest_version
resource_id
resource_version
retrieved_at
content_hash
permission_state
applicable_conditions
```

A subsequent policy revision MUST NOT silently
alter the recorded basis of a previous evaluation.

The historical record does not guarantee
that the original authorization remains valid
for future utilization.

A content hash supports integrity checking
only when compared with a trusted reference.

---

## 27. Backward Compatibility

The existing Royalty OS v3.0 core permission model
remains supported.

### 27.1 Forward Conversion

Legacy example:

```yaml
view:
  enabled: true
  coeff: 1.0

retraining:
  enabled: false
  coeff: null
```

Equivalent permission states:

```json
{
  "view": {
    "state": "allow"
  },
  "retraining": {
    "state": "deny"
  }
}
```

The existing calculation coefficients remain
part of their accounting context.

Permission conversion MUST NOT alter
the original accounting coefficient.

### 27.2 Conversion Table

| Legacy State | v3.1 State |
|---|---|
| enabled: true | allow |
| enabled: false | deny |
| permission missing | undefined |

Legacy scope and contractual conditions
MUST remain applicable after conversion.

### 27.3 Reverse Conversion

| v3.1 State | Legacy Representation |
|---|---|
| allow | enabled: true |
| deny | enabled: false |
| conditional | Not losslessly representable |
| undefined | Not losslessly representable |

Conditional and undefined MUST NOT
be silently converted to enabled: true.

If a legacy execution gate requires a Boolean result,
a non-permit decision MAY be represented as false
for that execution gate only.

The original permission state MUST remain preserved.

A false execution gate MUST NOT be recorded
as an explicit policy denial unless the source
policy actually declares deny.

---

## 28. Semantic Integrity Boundary

The Access Layer MAY declare semantic conditions.

Examples:

```json
{
  "type": "context_preservation_required",
  "value": true
}
```

```json
{
  "type": "origin_reference_required",
  "value": true
}
```

These conditions MUST NOT be interpreted
as requiring agreement with the resource author.

The following activities remain distinct
from deliberate semantic misrepresentation:

- criticism;
- independent interpretation;
- verification;
- contradiction;
- comparative analysis;
- hypothesis formation.

Detailed semantic integrity requirements
are defined separately in:

```text
spec/semantic-integrity-v0.1.md
```

The minimum validator MAY evaluate whether
a client declares the required capabilities.

It MUST NOT claim that capability declarations
prove semantic fidelity of generated content.

---

## 29. Trace Integration

An access evaluation record and a utilization trace
are distinct records.

```text
Access Evaluation
        |
        v
Execution Decision
        |
        v
Actual Utilization
        |
        v
Utilization Trace
```

The following events MAY be recorded:

- permission evaluation;
- denied utilization attempt;
- deferred utilization attempt;
- completed utilization;
- failed utilization;
- aborted utilization.

A completed utilization MUST NOT be fabricated
from an evaluation event.

Where trace recording is mandatory,
the client MUST establish that the required
recording mechanism is available before execution.

A failed mandatory trace operation after execution
MUST be recorded as an incomplete or failed workflow,
where recording remains possible.

It MUST NOT be represented as full compliance.

The existing Trace Layer remains authoritative
for full Royalty OS trace requirements.

---

## 30. Royalty Layer Integration

Permission evaluation is not a royalty calculation.

```text
Permission State
    != Execution Decision
    != Completed Utilization
    != Accounting Event
    != Monetary Settlement
```

The Access Layer MAY provide the Royalty Layer
with relevant policy and utilization references.

A reference evaluator MUST NOT independently:

- transfer Q-Coin between users;
- create externally tradable assets;
- initiate monetary payments;
- create financial obligations;
- convert Q-Coin into legal tender.

Only eligible utilization records SHOULD be
forwarded for usage-based accounting.

Blocked and deferred requests MAY be recorded
for operational analysis.

They MUST NOT be misrepresented
as completed knowledge utilization.

---

## 31. Security Requirements

A published manifest is untrusted input.

A conforming evaluator MUST NOT:

- execute commands embedded in policy data;
- evaluate arbitrary source code;
- follow unrestricted remote references;
- disclose private principal information;
- modify its own security policy;
- bypass authentication;
- grant elevated system privileges;
- initiate unauthorized external communication.

Unknown condition types MUST produce unknown.

Invalid policy structures MUST produce defer.

The evaluator SHOULD operate independently
from general-purpose language generation.

A language model MAY assist interpretation,
but deterministic policy decisions SHOULD be
handled by a constrained evaluation component.

---

## 32. Evaluation Resource Boundaries

The Access Layer MUST operate within finite
evaluation resource limits.

Recommended initial reference limits:

| Resource | Recommended Limit |
|---|---|
| Manifest size | 64 KiB |
| Conditions per action | 32 |
| Lineage traversal depth | 3 |
| Remote request timeout | 5 seconds |
| Remote references per evaluation | 16 |

These limits are prototype configuration defaults.

They are not universal protocol requirements.

Implementations MAY adopt stricter limits.

When an evaluation limit is reached,
the client MUST terminate or suspend
the affected evaluation.

An incomplete authorization evaluation
MUST produce defer rather than permit.

Reason code:

```text
AL-214
```

---

## 33. Privacy and Data Minimization

Agency attribution MUST NOT require
unnecessary public disclosure of identity.

A client SHOULD use appropriate internal identifiers.

Public manifests SHOULD NOT contain:

- private user credentials;
- authentication secrets;
- private principal identifiers;
- confidential usage histories;
- personal financial information.

Trace records SHOULD be protected according
to their sensitivity and operational requirements.

The Access Layer does not require public access
to private evaluation records.

---

## 34. Policy Versioning

The following versions SHOULD remain distinguishable:

```text
Access Layer Version
Manifest Schema Version
Resource Version
Policy Revision
Calculation Profile Version
```

Example:

```text
Access Layer: 3.1.0
Manifest Specification: 0.1.0
Resource Version: 1.0.0
Policy Revision: 1
```

A policy revision MUST NOT be confused
with a protocol specification revision.

A client encountering an unsupported mandatory
protocol version MUST suspend authorization.

Unknown extensions MUST NOT expand permissions.

Security-relevant unknown requirements
MUST NOT be silently ignored.

---

## 35. Reference Validation Cases

The minimum reference validator SHOULD cover
the following cases.

| ID | Scenario | Expected Result |
|---|---|---|
| AL-T01 | Valid allow | permit |
| AL-T02 | Explicit deny | block |
| AL-T03 | Conditional satisfied | permit |
| AL-T04 | Conditional unsatisfied | block |
| AL-T05 | Conditional unknown | defer |
| AL-T06 | Undefined permission | defer |
| AL-T07 | Missing action | defer |
| AL-T08 | Unknown action | defer |
| AL-T09 | Scope restriction violated | block |
| AL-T10 | Scope unknown | defer |
| AL-T11 | Unverified authority | defer |
| AL-T12 | Invalid authority | block |
| AL-T13 | Unresolved policy conflict | defer |
| AL-T14 | Manifest missing | defer |
| AL-T15 | Invalid permission structure | defer |
| AL-T16 | Required trace unavailable | defer |
| AL-T17 | Unknown condition type | defer |
| AL-T18 | Empty conditional condition list | Invalid manifest |
| AL-T19 | Quotation limit exceeded | block |
| AL-T20 | Expired condition | block |
| AL-T21 | Missing evaluation time | defer |
| AL-T22 | All composite actions permitted | permit |
| AL-T23 | Composite action contains block | block |
| AL-T24 | Composite action contains defer | defer |
| AL-T25 | Legacy enabled true conversion | allow |
| AL-T26 | Legacy enabled false conversion | deny |
| AL-T27 | Conditional reverse conversion | Preserve state |
| AL-T28 | Resource mismatch | defer |
| AL-T29 | Evaluation resource limit reached | defer |
| AL-T30 | Accountable principal missing | defer |
| AL-T31 | Unsupported protocol version | defer |
| AL-T32 | Permit without execution | Not a completed usage event |

Validation of semantic fidelity, legal authority,
and real-world compliance requires additional evidence.

---

## 36. Conformance Requirements

An Access Layer v3.1 reference evaluator MUST support:

1. Four permission states.
2. Three execution decisions.
3. Explicit action vocabulary.
4. Scope evaluation.
5. Three-state condition evaluation.
6. Condition conjunction.
7. Authority status evaluation.
8. Policy conflict detection.
9. Machine-readable reason codes.
10. Finite evaluation boundaries.
11. Legacy permission conversion.
12. Evaluation and execution separation.

A reference evaluator MAY use simulated inputs
for authority, license, and contract status.

Such inputs MUST be explicitly identified
as simulation or externally supplied evaluation context.

Passing reference tests does not establish
real-world authorization infrastructure.

Full Royalty OS compatibility additionally requires
substantive origin traceability, agency attribution,
and value recirculation.

---

## 37. Implementation Scope

The minimum implementation consists of:

```text
.well-known/
  kazene-access.json

schema/
  kazene-access.schema.json

examples/
  valid-manifest.json
  policy-conflict.json
  invalid-manifest.json

scripts/
  validate_access.py

.github/
  workflows/
    validate-access.yml
```

The initial implementation SHOULD prioritize
local and deterministic evaluation.

External network discovery,
distributed authorization infrastructure,
and payment systems are not required
for the minimum prototype.

---

## 38. Known Limitations

Access Layer v3.1 does not independently provide:

- verified global resource ownership;
- universal legal interpretation;
- mandatory external AI compliance;
- automated semantic truth verification;
- comprehensive contractual verification;
- guaranteed external trace delivery;
- actual royalty settlement;
- universal cross-platform interoperability.

The Access Layer provides an inspectable framework
for evaluating declared utilization policies.

It does not provide a universal authority
over knowledge utilization.

---

## 39. Final Principle

Knowledge accessibility and knowledge authorization
are different concepts.

A resource may be technically accessible
without every possible utilization being authorized.

Similarly, a restrictive protocol declaration
does not independently eliminate rights
available through another legal basis.

```text
Accessible
    != Authorized

Authorized
    != Executed

Executed
    != Recorded

Recorded
    != Recirculated
```

Each transition requires its own conditions,
evidence, and verification.

The purpose of the Access Layer is to make
these boundaries explicit.

---

## 40. Conclusion

Kazene Access Layer v3.1 extends the original
Boolean permission model into a structured
authorization architecture.

It preserves the existing Royalty OS foundation
while introducing:

- conditional permissions;
- uncertainty-aware evaluation;
- explicit scope boundaries;
- authority verification states;
- conflict-aware decisions;
- bounded execution governance.

The Access Layer is not designed
to maximize control over knowledge.

It is designed to make the conditions
of knowledge utilization visible,
inspectable, and accountable.

Knowledge circulation begins
with explicit boundaries.

---

Kazene Access Layer v3.1.0

Experimental Specification

Part of Kazene Royalty OS v3.1
