# Kazene Access Bridge v0.1

## Specification Metadata

| Field | Value |
|---|---|
| Specification | Kazene Access Bridge |
| Abbreviation | KAB |
| Version | 0.1.0 |
| Parent System | Kazene Royalty OS v3.1 |
| Base Specification | Kazene Royalty OS v3.0 |
| Status | Experimental Specification |
| Type | Declarative Access Interface |
| Maturity | Prototype |
| Settlement | Not Implemented |

---

## 1. Abstract

Kazene Access Bridge (KAB) is a declarative interface
designed to connect existing web-based knowledge resources
with the Access Layer of Kazene Royalty OS.

KAB enables knowledge providers to publish machine-readable
policies describing:

- resource identity;
- access permissions;
- semantic integrity requirements;
- origin and lineage information;
- trace requirements;
- internal accounting conditions.

KAB does not replace existing web infrastructure,
copyright law, licensing systems, or contractual mechanisms.

Its purpose is to establish a minimum interoperable bridge
between knowledge publication and governed AI utilization.

---

## 2. 概要

Kazene Access Bridge（以下KAB）は、既存Web上の知識資産と
印税OSのAccess Layerを接続するための宣言型インターフェースである。

従来のWebでは、知識の内容を公開することが中心であった。

KABでは、知識の内容に加えて、
知識提供者が提示する利用方針を機械可読形式で公開する。

KABは、知識そのものを管理する巨大なシステムではない。

知識と、その利用条件を接続するための
最小限の橋渡し構造である。

---

## 3. Design Objectives

KAB defines the following objectives.

| ID | Objective |
|---|---|
| KAB-O01 | Machine-readable access policies |
| KAB-O02 | Explicit permission evaluation |
| KAB-O03 | Preservation of origin information |
| KAB-O04 | Semantic integrity |
| KAB-O05 | Agency attribution |
| KAB-O06 | Connection to internal accounting |
| KAB-O07 | Backward compatibility |
| KAB-O08 | Bounded resource consumption |

KAB MUST prioritize minimum sufficient functionality
over unnecessary implementation complexity.

---

## 4. Non-Goals

KAB v0.1 does not attempt to implement:

- global AI access enforcement;
- autonomous copyright enforcement;
- mandatory adoption by external AI providers;
- complete knowledge ownership verification;
- universal AI tracking;
- blockchain infrastructure;
- cryptocurrency;
- external payments;
- automatic monetary settlement;
- unlimited recursive lineage tracking.

Publication of a KAB manifest does not guarantee
that external AI systems will discover or comply with it.

---

## 5. Architectural Position

KAB is an external interface to the existing Access Layer.

It is not an independent fourth layer of Royalty OS.

```text
External Web
     |
     v
AI Agent / Client
     |
     v
Kazene Access Bridge
     |
     v
+----------------------------+
| Kazene Royalty OS          |
|                            |
| Access Layer               |
|      |                     |
| Trace Layer                |
|      |                     |
| Royalty Layer              |
+----------------------------+
```

The existing three-layer architecture MUST be preserved.

KAB extends the accessibility of the architecture
without replacing its core.

---

## 6. Normative Language

The following terms are used throughout this specification.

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
on external systems that have not adopted KAB.

---

## 7. Four Knowledge Interfaces

A KAB-compatible resource is described through
four logical interfaces.

### 7.1 Content Interface

Defines the knowledge resource itself.

Examples:

- documents;
- specifications;
- articles;
- concepts;
- schemas;
- research materials.

The content MAY remain in its existing publication format.

KAB does not require migration of the original content.

### 7.2 Access Interface

Defines the declared conditions of resource utilization.

Examples:

- viewing;
- summarization;
- quotation;
- embedding;
- external response generation;
- retraining.

### 7.3 Lineage Interface

Defines the resource origin and derivation relationships.

Examples:

- resource identifier;
- origin URI;
- resource version;
- parent resource;
- structural identifier.

### 7.4 Economic Interface

Defines optional conditions for internal value measurement
and future value recirculation.

Examples:

- accounting unit;
- calculation profile;
- evaluation conditions;
- recirculation mechanism reference.

The Economic Interface MUST NOT independently
create a monetary obligation.

---

## 8. Access Manifest

The default manifest filename is:

```text
kazene-access.json
```

The recommended repository placement is:

```text
.well-known/kazene-access.json
```

A KAB manifest SHOULD contain the following logical sections.

| Section | Purpose |
|---|---|
| protocol | Protocol identification |
| version | Manifest specification version |
| resource | Resource identity |
| publisher | Policy publisher |
| permissions | Declared access policies |
| semantic_constraints | Semantic integrity requirements |
| lineage | Origin and derivation information |
| trace | Trace requirements and availability |
| royalty | Internal accounting conditions |
| license | Applicable license references |
| deployment | Publication information |

The precise field definitions and validation constraints
are specified separately in:

```text
schema/kazene-access.schema.json
```

---

## 9. Resource Identification

Every resource MUST have a stable identifier.

Supported identification approaches MAY include:

- UUID-based identifiers;
- canonical resource URIs;
- explicitly defined namespace identifiers;
- externally registered structural identifiers.

Example identifiers:

```text
urn:uuid:7d0f6d5a-42ef-4a8a-9c37-51bbf3e4d612
```

```text
https://example.org/resources/royalty-os
```

An identifier MUST NOT be presented as proof of:

- copyright ownership;
- legal authority;
- authorship authenticity;
- resource integrity.

These properties require independent verification.

Resource identifiers SHOULD remain stable across
compatible resource revisions.

Resource versions SHOULD be recorded separately.

---

## 10. Policy Publisher

The manifest MUST identify the entity publishing
the access policy.

The policy publisher MAY be:

- an author;
- a publisher;
- a rights holder;
- an authorized representative;
- an accountable operating entity.

A declared publisher identity MUST NOT be treated
as verified authority solely because it appears in a manifest.

Where authority cannot be established,
the client SHOULD record the authority status as unknown
and suspend automated KAB-authorized utilization.

---

## 11. Permission Model

KAB defines four permission states.

| State | Meaning |
|---|---|
| allow | Explicitly permitted |
| deny | Explicitly denied under the declared policy |
| conditional | Permitted subject to stated conditions |
| undefined | No explicit policy determination |

### 11.1 Allow

The requested action is explicitly permitted
within the applicable policy scope.

The client MUST still evaluate applicable license,
authorization, and contractual constraints.

### 11.2 Deny

The requested action is explicitly denied
under the declared KAB policy.

A conforming client MUST NOT execute the action
through the KAB authorization path.

This state does not independently invalidate
permissions granted by applicable law or other legal instruments.

### 11.3 Conditional

The requested action is permitted only when
all applicable conditions are satisfied.

If a required condition cannot be evaluated,
the client MUST suspend automated utilization.

### 11.4 Undefined

The requested action has no explicit permission declaration.

Undefined MUST NOT be interpreted as allow.

Undefined MUST NOT be represented as an explicit denial.

The client MUST suspend automated authorization
under the KAB policy until the uncertainty is resolved.

---

## 12. Supported Actions

KAB v0.1 adopts the action vocabulary
of the existing Royalty OS v3.0 Access Layer.

| Action | Description |
|---|---|
| view | View or read a resource |
| summarize | Generate a summary |
| quote | Reproduce a limited portion |
| embed | Create or store an embedding |
| external_response | Utilize the resource in an external response |
| retraining | Utilize the resource for model training or retraining |

Commercial and non-commercial utilization
SHOULD be represented as policy scope conditions.

An unknown action MUST be treated as undefined.

New action types MUST NOT silently inherit
permissions from unrelated actions.

---

## 13. Backward Compatibility

Existing Royalty OS v3.0 permission definitions
use Boolean enabled fields.

KAB introduces a four-state permission model
without modifying the existing core schema.

### 13.1 Legacy Mapping

| v3.0 enabled | KAB state |
|---|---|
| true | allow |
| false | deny |
| missing | undefined |

This mapping applies to the permission state only.

Existing scope restrictions and contractual conditions
MUST remain applicable.

A legacy true value MUST NOT override
additional restrictions associated with the resource.

### 13.2 Reverse Mapping

KAB conditional and undefined states
cannot be represented losslessly
through the existing Boolean permission model.

A client MUST NOT silently convert them to true.

An adapter SHOULD preserve the original KAB state
and record any information loss.

### 13.3 Legacy Core Preservation

The following existing files remain independent
of the KAB manifest schema:

```text
spec/royalty-os-v3.0-core-spec.yaml
schema/royalty-os-v3.0-core.schema.json
```

KAB-specific extensions MUST be defined separately.

---

## 14. Policy Evaluation

KAB separates policy declaration
from policy evaluation.

A manifest declares the provider's intended policy.

A compatible client evaluates the policy
against a specific utilization request.

### 14.1 Evaluation Inputs

A policy evaluation SHOULD include:

- resource identifier;
- resource version;
- requested action;
- agent identifier;
- accountable principal;
- policy version;
- intended usage scope;
- applicable conditions;
- known license constraints.

### 14.2 Evaluation Results

The evaluator MUST distinguish permission states
from execution decisions.

| Decision | Meaning |
|---|---|
| permit | KAB authorization requirements satisfied |
| block | Explicit policy restriction applies |
| defer | Additional information or verification required |

### 14.3 Evaluation Rules

| Condition | Decision |
|---|---|
| Valid allow and applicable checks satisfied | permit |
| Applicable deny | block |
| Conditional and all conditions satisfied | permit |
| Conditional and a condition is not satisfied | block |
| Conditional and a condition cannot be evaluated | defer |
| Undefined permission | defer |
| Missing or invalid manifest | defer |
| Unresolved authority | defer |
| Unresolved policy conflict | defer |

A permit decision indicates that the KAB evaluation
has succeeded within its defined scope.

It does not constitute a universal legal authorization.

---

## 15. Policy Conflict Resolution

Policy conflicts MAY arise between:

- access manifests;
- existing licenses;
- contractual agreements;
- resource-specific policies;
- repository-level policies;
- applicable legal requirements.

A KAB manifest MUST NOT be assumed
to override these instruments automatically.

When a client cannot resolve a policy conflict,
it MUST suspend automated KAB authorization.

Within the KAB policy evaluation process,
an applicable explicit denial MUST NOT be bypassed
by a less specific permission.

However, KAB policy evaluation MUST NOT be represented
as a final determination of legal rights.

The following principle applies:

```text
Policy Declaration
    != Legal Determination
    != Technical Enforcement
```

---

## 16. Semantic Integrity

KAB recognizes semantic integrity
as an important property of knowledge utilization.

A compatible client SHOULD preserve:

- original meaning;
- relevant context;
- distinction between source statements and inference;
- origin attribution;
- uncertainty;
- specification maturity.

A compatible client MUST NOT knowingly represent
its own generated interpretation as an original statement
of the resource author.

Semantic integrity MUST NOT be interpreted
as a prohibition against:

- criticism;
- independent interpretation;
- verification;
- contradiction;
- academic debate;
- alternative hypotheses.

Meaning preservation does not require agreement.

Detailed requirements are defined separately in:

```text
spec/semantic-integrity-v0.1.md
```

---

## 17. Agency Attribution

KAB inherits the agency principle
of Kazene Royalty OS.

An AI agent is treated within this architecture
as acting on behalf of an accountable principal.

```text
Principal
    |
    v
AI Agent
    |
    v
Knowledge Resource
```

The principal MAY be:

- an individual user;
- an organization;
- a contractual entity;
- an accountable operator.

The client SHOULD preserve sufficient information
to associate authorized utilization
with its accountable principal.

Public disclosure of personal information
is not required by this specification.

Sensitive identifiers SHOULD be minimized
or replaced with appropriate internal identifiers.

KAB does not define the general legal status
of artificial intelligence.

---

## 18. Origin and Lineage

KAB SHOULD preserve the distinction between:

- original resource;
- derived resource;
- referenced resource;
- generated interpretation.

Lineage information MAY include:

```text
resource_id
origin_uri
resource_version
parent_resource_ids
content_hash
```

A hash MAY support integrity verification
when compared against a trusted reference.

A hash alone MUST NOT be interpreted
as proof of authorship or ownership.

### 18.1 Bounded Lineage Traversal

Lineage traversal MUST be bounded.

A client MUST establish a finite traversal limit.

The recommended default maximum depth is three.

Implementations MAY apply a smaller depth
when required by resource constraints.

Clients MUST detect repeated identifiers
and MUST NOT continue indefinitely through cycles.

Incomplete lineage MUST be reported as incomplete
rather than represented as fully verified.

---

## 19. Trace Interface

KAB separates trace requirements
from trace implementation availability.

A manifest MAY declare that reference logging
is requested or required for KAB-authorized utilization.

This declaration does not demonstrate
that a functioning trace service exists.

### 19.1 Implementation Status

| Status | Meaning |
|---|---|
| not_implemented | No trace service implemented |
| local | Local trace recording available |
| external | External trace service declared |
| unknown | Trace availability not established |

An external declaration MUST NOT be interpreted
as evidence that the service is reachable or trustworthy.

### 19.2 Minimum Access Record

A KAB prototype MAY generate a local access record
containing:

```text
event_id
timestamp
resource_id
resource_version
agent_id
principal_id
requested_action
policy_version
permission_state
decision
policy_snapshot
```

If a required trace condition cannot be fulfilled,
the client MUST suspend the relevant authorized action.

### 19.3 Relationship to Royalty OS Trace Layer

A KAB access record is not automatically
a complete Royalty OS v3.0 trace log.

Conversion into the existing Trace Layer
MUST preserve its required fields.

Unavailable values MUST NOT be fabricated.

The existing Trace Layer remains authoritative
for full Royalty OS trace conformance.

---

## 20. Economic Interface

KAB provides a connection point
to the Royalty Layer of Kazene Royalty OS.

KAB v0.1 does not implement payment processing.

### 20.1 Q-Coin

Q-Coin retains its existing definition
as an internal accounting unit.

The following properties MUST be preserved:

```text
exchangeable_to_fiat: false
transferable_between_users: false
external_wallet_supported: false
market_tradable: false
redeemable_as_asset: false
```

Q-Coin MUST NOT be represented by a KAB implementation
as cryptocurrency, an investment product,
or an externally transferable asset.

### 20.2 Internal Calculation

KAB MAY reference the existing calculation model:

```text
Q = base_rate
    * action_coeff
    * work_coeff
    * usage_scope_coeff
```

The calculation profile and its version
SHOULD be identifiable.

Calculation inputs MUST NOT be fabricated.

An action with an undefined calculation coefficient
MUST NOT be assigned an arbitrary monetary value.

### 20.3 Settlement Boundary

For KAB v0.1:

```text
calculation: optional
virtual_accounting: optional
external_payment: not_implemented
monetary_settlement: not_implemented
```

Publishing a manifest or recording a reference event
does not, by itself, create a payment obligation.

Any future monetary settlement requires
a separately established legal and operational basis.

---

## 21. Manifest Discovery

KAB supports two initial discovery approaches.

### 21.1 Explicit Discovery

A knowledge resource MAY provide a direct link
to its access manifest.

Example repository documentation:

```markdown
## AI Access Policy

Machine-readable access policy:

[Kazene Access Manifest](./.well-known/kazene-access.json)
```

Explicit discovery is the recommended method
for repository-based prototypes.

### 21.2 Web Deployment

A publisher MAY deploy the manifest
at the following web path:

```text
https://example.org/.well-known/kazene-access.json
```

The publisher MUST verify the actual deployed URL
before claiming web discovery availability.

Placement within a Git repository does not automatically
establish publication at the domain root.

The manifest MUST NOT automatically apply
to unrelated resources hosted on the same domain.

Applicable resource scope MUST be declared explicitly.

### 21.3 Discovery Status

| Status | Meaning |
|---|---|
| repository_only | Available within a repository |
| web_published | Published at a verified web URL |
| unknown | Deployment not verified |

The kazene-access.json well-known name
is an experimental project convention.

KAB does not claim formal registration
as an Internet well-known URI standard.

---

## 22. Relationship to robots.txt

KAB and robots.txt serve different purposes.

| Interface | Primary Purpose |
|---|---|
| robots.txt | Crawler access preferences |
| KAB Manifest | Resource utilization policy |
| License | Legal permission conditions |
| Trace Layer | Utilization recording |
| Royalty Layer | Value accounting and allocation |

KAB MUST NOT be treated as a replacement
for robots.txt.

A KAB permission MUST NOT be used
to bypass authentication, paywalls,
or applicable crawler restrictions.

Similarly, crawler accessibility MUST NOT be interpreted
as automatic permission for all subsequent uses.

---

## 23. Security and Privacy

A KAB manifest is untrusted external data
until appropriately validated.

A compatible client MUST NOT execute arbitrary commands
embedded in a manifest.

A compatible client MUST NOT:

- execute manifest-provided scripts automatically;
- disclose private user information;
- grant additional system permissions;
- transfer funds;
- bypass authentication;
- perform unlimited recursive fetching;
- fabricate trace records;
- claim unsupported verification results.

Clients SHOULD apply:

- input size limits;
- request timeouts;
- schema validation;
- URL validation;
- traversal depth limits;
- duplicate detection;
- protected local logging.

Remote references MUST NOT automatically authorize
access to private network resources.

Manifest text MUST NOT override
the security policies of the consuming system.

---

## 24. Reference Workflow

A minimum KAB workflow consists of:

```text
1. Discover resource
        |
2. Discover manifest
        |
3. Validate manifest
        |
4. Identify applicable resource and policy
        |
5. Evaluate authority and conditions
        |
6. Determine execution decision
        |
        +--- block ---> Stop
        |
        +--- defer ---> Suspend
        |
        +--- permit
                 |
7. Execute within authorized scope
                 |
8. Record utilization as applicable
                 |
9. Optional internal value measurement
                 |
10. Terminate
```

A conforming client MUST distinguish:

- manifest validation success;
- permission evaluation success;
- actual utilization success;
- trace recording success;
- accounting calculation success.

Success at one stage MUST NOT be represented
as success at every subsequent stage.

---

## 25. External Protocol Integration

KAB MAY provide future connection points
to related knowledge and reasoning protocols.

| Protocol | Potential Role |
|---|---|
| Knowledge Transit Passport | Knowledge transit metadata |
| Structural DNA | Structural identification and lineage |
| Structural Asset Protocol | Structural asset registration |
| RCV Ledger | Reference and value circulation events |
| GEAN | Distributed value circulation |

These integrations are conceptual extension points.

KAB v0.1 does not require these external protocols
to be installed or operational.

Interoperability MUST NOT be claimed
until separately demonstrated.

---

## 26. Conformance Levels

KAB defines three experimental conformance levels.

### Level 1: Manifest Conformance

Requirements:

- identifiable resource;
- machine-readable manifest;
- valid permission states;
- schema validation;
- declared implementation boundaries.

### Level 2: Client Conformance

Includes Level 1 and:

- deterministic permission evaluation;
- conditional policy evaluation;
- conflict detection;
- bounded lineage traversal;
- explicit block and defer decisions;
- local evaluation records;
- security boundary enforcement.

### Level 3: Operational Interoperability

Includes Level 2 and:

- verified web discovery;
- independent client integration;
- observable policy handling;
- functional trace integration where required.

Level 3 requires operational evidence.

KAB v0.1 primarily targets Level 1 and Level 2.

Full Royalty OS compatibility remains subject
to its core preservation requirements.

KAB conformance alone is insufficient
to establish complete Royalty OS compatibility.

---

## 27. Minimum Validation Requirements

A reference validator SHOULD test at least:

| Test ID | Scenario | Expected Result |
|---|---|---|
| KAB-T01 | Valid manifest | Valid |
| KAB-T02 | Invalid permission state | Invalid |
| KAB-T03 | Missing resource identifier | Invalid |
| KAB-T04 | Explicit allow with satisfied checks | permit |
| KAB-T05 | Explicit deny | block |
| KAB-T06 | Conditional permission satisfied | permit |
| KAB-T07 | Conditional permission not satisfied | block |
| KAB-T08 | Conditional permission unverifiable | defer |
| KAB-T09 | Undefined permission | defer |
| KAB-T10 | Unresolved license conflict | defer |
| KAB-T11 | Lineage traversal limit reached | Stop traversal |
| KAB-T12 | Circular lineage | Stop traversal |
| KAB-T13 | External payment enabled | Invalid |
| KAB-T14 | Missing manifest | defer |
| KAB-T15 | Unresolved publisher authority | defer |
| KAB-T16 | Unknown action | defer |
| KAB-T17 | Required trace unavailable | defer |

The reference validation workflow SHOULD be located at:

```text
.github/workflows/validate-access.yml
```

Passing automated validation demonstrates
only the behavior covered by the implemented tests.

It does not prove external AI compliance,
legal enforceability, or economic viability.

---

## 28. Experimental Observation

KAB development MAY include observations
of external AI systems referencing publicly available
Royalty OS knowledge resources.

Observation records SHOULD distinguish:

- observed behavior;
- captured evidence;
- observation time;
- source environment;
- interpretation;
- unverified hypotheses.

The initial observation record is intended to be:

```text
observations/RE-EXP-001.yaml
```

External AI references MUST NOT automatically
be treated as evidence of:

- KAB manifest discovery;
- KAB policy compliance;
- verified attribution;
- accounting participation;
- monetary value recirculation.

---

## 29. Core Preservation

KAB preserves the three core principles
of Kazene Royalty OS:

### Origin Traceability

Knowledge origin MUST be recordable
and independently inspectable where possible.

### Agency Attribution

AI utilization MUST remain attributable
to an accountable principal within the architecture.

### Value Recirculation

Reference events SHOULD remain connectable
to an inspectable value treatment mechanism.

A manifest-only prototype does not establish
that these principles have been fully implemented.

Claims of complete Royalty OS compatibility
require substantive preservation of all three principles.

---

## 30. License Relationship

This specification is intended to operate
within the existing licensing framework
of Kazene Royalty OS.

See:

```text
LICENSE-KAZENE-ROYALTY-CORE.md
```

KAB MUST NOT silently replace
the permissions already established
by an applicable license.

The Core Preservation License remains relevant
to claims of Royalty OS compatibility.

The legal enforceability of a specific manifest
requires separate assessment.

---

## 31. Implementation Roadmap

### Phase 1: Specification

- Access Bridge specification
- Access Layer extension
- Semantic Integrity specification

### Phase 2: Machine-Readable Manifest

- kazene-access.json
- JSON Schema
- permission vocabulary
- resource identity
- implementation status declarations

### Phase 3: Validation

- valid manifest example
- invalid manifest example
- policy conflict example
- permission evaluation
- lineage boundary validation
- GitHub Actions

### Phase 4: Observation

- external reference observations
- explicit manifest discovery experiments
- independent client evaluation
- documented limitations

### Future Phases

- verified reference receipts
- external trace adapters
- Structural DNA integration
- Knowledge Transit Passport integration
- internal value circulation experiments

External payment and monetary settlement
are outside the scope of this roadmap's minimum prototype.

---

## 32. Known Limitations

KAB v0.1 has the following limitations:

- no universal discovery mechanism;
- no mandatory external AI adoption;
- no independent authority verification infrastructure;
- no global access enforcement;
- no guaranteed lineage completeness;
- no automated legal interpretation;
- no implemented monetary settlement;
- no demonstrated universal interoperability.

These limitations MUST remain visible
in documentation and experimental results.

---

## 33. Final Principle

The Web traditionally communicates knowledge.

Kazene Access Bridge communicates
the declared intentions associated with knowledge utilization.

```text
HTML
    = Knowledge Content

robots.txt
    = Crawler Preferences

Kazene Access Manifest
    = Declared Utilization Policy

Structural DNA
    = Structural Origin

Kazene Royalty OS
    = Permission, Trace, and Value Recirculation
```

KAB is not intended to control the entire Web.

It is intended to make knowledge utilization
more explicit, inspectable, and accountable
within participating systems.

Knowledge publication should not require
the disappearance of the knowledge provider's intentions.

---

## 34. Conclusion

Kazene Access Bridge v0.1 establishes
a minimum declarative connection
between existing web resources
and Kazene Royalty OS.

Its objective is not maximum control.

Its objective is minimum sufficient structure
for transparent and governed knowledge utilization.

The bridge is small.

The knowledge circulation it may enable
is potentially much larger.

---

Kazene Access Bridge v0.1.0

Experimental Specification

Part of Kazene Royalty OS v3.1
