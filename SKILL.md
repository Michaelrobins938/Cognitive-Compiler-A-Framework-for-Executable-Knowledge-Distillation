---
name: skill-engineering-stack
version: 5.5
description: |
  A multi‑pass compiler that transforms natural‑language sources (texts or person‑corpora)
  into a formal, typed, executable generative model. The pipeline consists of:
    - Front‑end extraction: Nuwa (persons) extracts cognitive decision functions;
      Cangjie (texts) extracts conceptual generative machinery.
    - Type checking and evidence graph construction
    - Verification (recurrence, transfer, exclusivity, fidelity, consistency, compression),
      executed by a blinded, isolated verifier — see Section 3.5
    - Evolutionary optimization via the Leonardo Lab kernel (population‑based, multi‑objective,
      with mutation, counterfactual simulation, invariant filtering, Pareto selection,
      leverage discovery, and persistent archive), with fitness scoring isolated from
      mutation proposal — see 4.12
    - Algebraic composition (sequence, parallel, merge, switch, nest)
    - Lowering (GMIR‑H → GMIR‑L)
    - Code generation (executable artifacts and optional skills), gated on actual
      test‑harness execution by an isolated Execution Grader — see 7.3
    - Guard‑rail pressure‑testing of any emitted skill by a two‑role red team
      (bait generator ≠ bait grader) — see Pass 7.5
    - Final consolidation: all outputs are assembled into a single, self‑contained
      `FULL_REPORT.md`, cross‑checked against underlying artifacts by an isolated
      Consolidation Auditor before any section may be labeled verified — see 8.x
  Grounded in a formal calculus with an axiomatic ontology, a metric space over generators,
  a predicate language (GML) for invariants, and operational/denotational/axiomatic semantics
  with proven semantic preservation and compression non‑dominance.
  Skills (SKILL.md) are optional derivatives, emitted only on explicit user request.
  Every artifact includes machine‑readable provenance. No output may present narrated,
  single‑context, or unexecuted work as independently verified.
  Self‑graded verification is a hard ceiling, not a disclosure option: no self‑graded
  artifact may be promoted past its origin pass, marked EXECUTED, or emitted as a
  verified skill (see Section 5, Rule 3).
  Triggers:
    - "extract the generative model of <book>"
    - "reverse‑engineer <text> into machinery"
    - "build the stack for <source>"
    - "把 XX 拆成生成模型"
    - "formal model of <book>"
    - "extract the decision function of <person>"
    - "model <person>'s mind"
    - "evolve the formal model"
    - "compose cognitive DNA with formal machinery"
    - "instantiate the formal model as code"
    - "run the compiler on <source>"
  Do NOT call for: "summarize <book>", "review <book>", "distill <book> into atomic skills".
---
# skill-engineering-stack v5.5 — Generative Model Compiler

## 0.0 Patch Notes (v5.4 → v5.5)

This revision closes eight holes in v5.4 where verification, grading, or guard‑rail
checks were asserted in prose but had no enforcing mechanism, or had an explicit
escape hatch that let a single context pass its own work. Nothing in v5.4's pass
architecture, numbering, or artifacts was removed — the fixes are additive gates and
new agent roles layered onto the existing pipeline.

| # | Hole in v5.4 | Fix in v5.5 |
|---|---|---|
| 1 | Rule 3 permitted self‑grading if merely "disclosed," with no consequence | Rule 3 rewritten as a hard ceiling: self‑graded = non‑promotable, everywhere (§5) |
| 2 | Verifier (Pass 3) had no defined input boundary — could read extractor's own reasoning | New §3.5 Verifier Blinding Protocol: verifier sees only the candidate, cited evidence, and raw source — never the producing agent's notes |
| 3 | F2 (transfer) and F4 (fidelity) checks had no procedure — verdicts could be asserted | §3.5 defines concrete, loggable procedures for both, with a mandatory search log |
| 4 | Pass 4 (Leonardo Lab) had no isolation requirement — mutation proposer could score its own variant | New §4.12 Evaluator Isolation + Hard Gate 8 in §4.11 |
| 5 | "Bait tolerance = 0" (Quality Red Line #6) was asserted with no implementing pass | New Pass 7.5 Guard‑Rail / Red‑Team Pressure Test, two‑role (bait generator ≠ bait grader) |
| 6 | Pass 7's "not self‑graded" gate never specified who runs the tests | New §7.3 Execution Verification — isolated Execution Grader must actually execute the harness |
| 7 | Pass 8 checked artifact *presence*, not *correctness* of reported numbers | New §8.x Consolidation Integrity Check — isolated auditor cross‑checks report numbers against source artifacts |
| 8 | Resume invariant only hashed the source file — silent artifact substitution between passes was undetectable | Provenance header gains `input_hash`; §8 Resume Invariant now re‑verifies it on every resume |

## 0. Philosophy and Scope
This specification is an execution contract for a compiler that transforms natural‑language sources into executable generative models. The compiler is structured as a series of passes over a stable intermediate representation (GMIR). The system is designed to represent **deterministic, probabilistic, and adaptive transition systems over typed attributed graphs**, with explicit invariant enforcement expressed in the Generative Model Logic (GML). It can represent finite‑state machines, Petri nets, graph transformation systems, production rules, frame‑based cognitive architectures, and stochastic processes (via probabilistic generators). It is not designed for continuous differential equations unless discretized.
The compiler preserves the original dual‑front‑end design:
- **Nuwa** extracts cognitive decision functions from person‑corpora (interviews, writings, biographies).
- **Cangjie** extracts conceptual generative machinery from text‑corpora (books, papers, transcripts).
Both front‑ends lower to GMIR, the stable ABI, enabling unified verification, evolution, composition, and code generation.
The evolutionary optimization is handled by the **Leonardo Lab kernel** – a stateful, archive‑based evolutionary search engine that provides heredity, variation, selection, and cumulative adaptation. This kernel replaces the abstract Darwin pass with a concrete runtime that manages populations, applies budgeted mutations, runs counterfactual simulations, filters by invariants, discovers leverage points, and persists all evolutionary history.
At the end of the pipeline, a final consolidation pass produces a **single, standalone `FULL_REPORT.md`** that contains every generated artifact, evidence, provenance, and log – making the entire compiler output portable and reviewable as one document. That report is only as trustworthy as the grading behind it, so Pass 8 now includes an integrity audit rather than a file‑existence check (see §8.x).

**Practical isolation implementations.** "Genuinely separate context" (Section 5, Rule 1) means one of: (a) a distinct subagent/tool invocation with no shared conversation history — e.g., a separate Task‑style subagent call, or a separate coding‑agent invocation scoped by its own `AGENTS.md`; (b) a fresh API call that receives only the specific inputs that role is entitled to (per §3.5's blinding rules), with no access to the producing context's transcript; or (c) where infrastructure only supports one live context, a sequential‑isolated run per Rule 2, where each step is checkpointed to disk and the *next* step is started fresh, re‑reading only the checkpoint file rather than continuing the same reasoning thread. A single conversation narrating "now I will act as the verifier" while retaining the extractor's own chain‑of‑thought in context satisfies none of these and must be logged as `SELF_GRADED`.

---
## 1. Formal Theory (The Calculus)
### 1.1 Ontology – Primitives, Types, and Axioms
**Primitive Sets:**
- `Entity` – a distinct object with a type (e.g., Person, Concept, Resource).
- `Attribute` – a property of an entity: `(e, name, value)`.
- `Relation` – a connection between entities: `(name, (e₁,...,eₙ))`.
- `Type` – a named set of entities with common attributes.
**Definition 1.1 (State):**
A state `S` is a triple `(E, Attr, Rel)` where:
- `E` is a finite set of typed entities.
- `Attr` is a set of attributes `(e, a, v)` where `e ∈ E` and each entity has exactly one value per attribute name.
- `Rel` is a set of relation instances `(r, (e₁,...,eₙ))` where every `eᵢ ∈ E`.
**Axiom 1 (State Well‑formedness):**
No dangling references; no duplicate attributes per entity.
**Definition 1.2 (Generator Context):**
A generator operates on a context `C`:
```
C = (State, History, Parameters, Randomness, Environment)
```
where:
- `State` is the current state (as above).
- `History` is an ordered list of previous states (for adaptive generators).
- `Parameters` is a map of tunable values.
- `Randomness` is a source of randomness (for probabilistic generators).
- `Environment` is a read‑only external state (e.g., time, sensors).
**Definition 1.3 (Generator):**
A generator is a function `G: C → C'` that transforms a context to a new context, with:
- A precondition `Pre: C → Bool`
- A set of postconditions `Post: C → Bool`
- A set of invariants `I: C → Bool` that must hold after the transition.
- A list of dependencies `D` (other generators it uses).
- An **epistemic status** (see 1.7).
**Definition 1.4 (Generator Class):**
- **Deterministic**: `G` depends only on `State` and `Parameters`.
- **Probabilistic**: `G` also uses `Randomness`.
- **Adaptive**: `G` also uses `History`.
**Axiom 2 (Generator Totality):**
For deterministic and probabilistic generators, `G` is total on its domain; for adaptive generators, `G` is defined for any finite history.
**Definition 1.5 (Well‑typed Generator):**
A generator is well‑typed iff:
1. It is a total function on `C` (or probabilistic distribution over `C`).
2. `∀ C : Pre(C) → Post(G(C))` (correctness).
3. `∀ C : I(C) → I(G(C))` (invariant preservation).
### 1.2 Typing Judgments
Let `Γ` be a typing context mapping entities to types. Typing judgments:
```
Γ ⊢ G : C → C         (deterministic)
Γ ⊢ G : C × Ω → C     (probabilistic)
Γ ⊢ G : C × Hist → C  (adaptive)
```
Composition rules enforce interface compatibility.
### 1.3 Simulation, Evaluation, and Metrics
**Definition 1.6 (Simulation):**
A simulation of `G` from initial context `C₀` is the trajectory `T = (C₀, C₁, ..., Cₙ)` where `Cᵢ₊₁ = G(Cᵢ)` (or sampled from distribution). Termination is required.
**Definition 1.7 (Evaluation Vector):**
The evaluation of a generator is a multi‑objective vector:
```
E(G, Evidence) = (C, A, N, R)
```
where:
- `C` = reconstruction coverage (fraction of source structures regenerated)
- `A` = empirical accuracy (fraction of correct outputs on test cases)
- `N` = transfer novelty (number of unexpected but valid outputs in new domains)
- `R` = robustness (variance under noise or perturbations)
Each component normalized to [0,1]. Pareto dominance is used for selection.
**Definition 1.8 (Metric over Generators):**
```
d(G₁,G₂) = α·d_edit + β·d_graph + γ·d_behavior
```
where:
- `d_edit` = Levenshtein distance between generator signatures (normalized)
- `d_graph` = Jaccard distance on dependency graphs
- `d_behavior` = L1 distance on outputs over a canonical benchmark set
- Default weights: α=0.3, β=0.3, γ=0.4
### 1.4 Merge Algebra
```
Merge = Adapt ∘ Resolve ∘ Override ∘ Union
```
- **Union**: combine generator sets.
- **Override**: keep higher‑fitness generator (Pareto dominance) if duplicate. Fitness used here must itself satisfy §4.12 (isolated evaluation); a self‑graded fitness score cannot break an Override tie.
- **Resolve**: if invariants conflict, attempt reconciliation; if impossible, reject.
- **Adapt**: insert wrappers if interfaces mismatch.
**Axiom 3 (Merge Soundness):** If `A` and `B` are well‑typed and `Merge(A, B)` succeeds, the result is well‑typed and preserves at least the intersection of their invariants.
### 1.5 Interface Contracts
Every generator declares an interface:
```yaml
interface:
  inputs:
    - name: <state_variable>
      type: <StateType>
  outputs:
    - name: <state_variable>
      type: <StateType>
  dependencies:
    - generator: <id>
      required_version: <semver>
  preconditions:
    - <predicate_in_GML>
  postconditions:
    - <predicate_in_GML>
```
Composition is allowed only if the output interface of `A` matches the input interface of `B` (for sequence) or they operate on the same state space (for parallel).
### 1.6 Semantic Correspondence (Theorems)
**Theorem 1 (Semantic Preservation):** For any valid source, the operational execution of the compiler computes the same denotation as the denotational semantics, provided extraction is sound and evaluation is monotonic.
**Theorem 2 (Closure under Composition):** If `A` and `B` are well‑typed and interface‑compatible, then `Compose(A, B)` is well‑typed.
**Theorem 3 (Compression Non‑Dominance):** The verification phase (F6) ensures that no accepted generator is dominated by a simpler generator within the evaluated hypothesis space.
### 1.7 Epistemic Status Ladder
Every generator carries an epistemic status:
- **Observed**: Directly stated or recorded in the source.
- **Extracted**: Repeated structural pattern inferred from multiple examples.
- **Inferred**: Logically derived from observed facts.
- **Latent**: Discovered through simulation or abduction.
- **Speculative**: Candidate requiring validation.
### 1.8 Evidence Graph
Evidence is a first‑class object:
```yaml
evidence:
  id: <string>
  type: explicit_quote | behavioral_example | contradiction | simulation_result | external_validation
  location: <source_reference>
  supports: <generator_id>
  reliability: <float>
  independence_group: <string>
```
The evidence graph is stored as `EVIDENCE_GRAPH.yaml` and used to compute provenance and confidence.
### 1.9 Predicate Language (GML – Generative Model Logic)
Invariants, preconditions, and postconditions are expressed in a first‑order predicate language over states and contexts. Syntax (subset):
```
Predicate ::= Atom | Not Predicate | And Predicate | Or Predicate | Exists(variable, Predicate) | Forall(variable, Predicate)
Atom ::= Relation(name, arguments) | Attribute(entity, name, value) | Comparison(expr, op, expr)
Expr ::= variable | constant | AttributeValue(entity, name) | Function(expr,...)
```
Example:
```
forall a in Agents:
    exists r in Resources:
        Relation(has_access, [a, r])
```
This language is machine‑checkable and used during simulation and verification.
---
## 2. Generative Model Intermediate Representation (GMIR)
GMIR is the stable ABI. Two levels are defined:
### 2.1 GMIR‑H (High‑level – Semantic)
Contains abstract generators, high‑level invariants (in GML), evidence graph, and domain ontology. This is the output of extraction and verification.
### 2.2 GMIR‑L (Low‑level – Executable)
Contains concrete algorithms, lowered predicates (to runtime checks), dependency graph resolved, and all parameters instantiated. This is the input to code generation.
### 2.3 GMIR Schema (Unified, with level‑specific fields)
```yaml
gmir_version: 1.0
level: H | L
source:
  type: text | person
  metadata:
    title: <string>
    author: <string>
    year: <int>
    domain: <string>
ontology:
  entities:
    - id: <string>
      type: <string>
      attributes: [<string>]
  relations:
    - name: <string>
      arity: <int>
generators:
  - id: <string>
    class: deterministic | probabilistic | adaptive
    signature:
      inputs: [<StateVariable>]
      outputs: [<StateVariable>]
    dependencies:
      - generator_id: <string>
        version: <semver>
    preconditions:
      - <predicate_in_GML>
    postconditions:
      - <predicate_in_GML>
    invariants:
      - <predicate_in_GML>
    epistemic_status: observed | extracted | inferred | latent | speculative
    evidence:
      - evidence_id: <string>
    interface:
      inputs: [<StateVariable>]
      outputs: [<StateVariable>]
    # For L‑level:
    implementation:
      language: <target>
      source: <code or pseudocode>
evidence_graph:
  - id: <string>
    type: explicit_quote | behavioral_example | contradiction | simulation_result | external_validation
    location: <source_reference>
    supports: <generator_id>
    reliability: <float>
    independence_group: <string>
validation:
  training_coverage: <float>
  holdout_accuracy: <float>
  transfer_accuracy: <float>
  robustness_score: <float>
provenance:
  execution_mode: EXECUTED | ISOLATED | SELF_GRADED | CONTRACT_ONLY | DESIGN_SKETCH
  verification_mode: INDEPENDENT | SELF_GRADED
  isolation_mode: CONCURRENT_ISOLATED | SEQUENTIAL_ISOLATED | SINGLE_CONTEXT_DISCLOSED
  grading_type: FORMAL_VERIFICATION | FITNESS_EVALUATION | EXECUTION_TEST | GUARDRAIL_REDTEAM | CONSOLIDATION_AUDIT | NONE
  verifier_context_id: <string>   # opaque id of the grading context; MUST differ from the producing context's id when verification_mode = INDEPENDENT
  generator_version: <semver>
  ontology_version: <semver>
  source_hash: <sha256>
  input_hash: <sha256>            # hash of the exact upstream artifact(s) this grading pass consumed — enables tamper/substitution detection on resume
  distance_metric_weights: {α: 0.3, β: 0.3, γ: 0.4}
```
**Note on `verification_mode`:** `SELF_GRADED` is not a peer of `INDEPENDENT` — it is a demotion. Any artifact carrying `SELF_GRADED` at any point in its lineage is capped at `STATUS: SELF_GRADED — NOT ADMISSIBLE AS VERIFIED` regardless of what later passes do to it, until a genuinely isolated context re‑grades it and overwrites the record (see §5, Rule 3).
---
## 3. Front‑End Extractor Registry
The compiler provides two specialized front‑ends, each with a set of role‑specific extraction agents. All agents must operate in isolated contexts (per Execution Integrity rules) and produce GMIR‑H candidates.
### 3.1 Nuwa Front‑End (Persons)
**Target:** Cognitive decision functions. Extracts how a person thinks, decides, and adapts.
#### Agent N1 – Cognitive Pattern Extractor
```
ROLE: Reasoning Pattern Discovery Agent
MISSION: Recover recurring cognitive transformations.
EXTRACT:
  Situation → Perception → Evaluation → Action
SEARCH:
  - Repeated problem solving
  - Recurring decisions
  - Similar reasoning structures
REJECT IF:
  - Only personality description
  - No repeated process
OUTPUT: Generator representing `Situation → Interpretation → Decision`
EVIDENCE: ≥2 independent decision instances
```
#### Agent N2 – Decision Function Extractor
```
ROLE: Decision Algorithm Reconstruction Agent
MISSION: Infer Decision(State) → Action
EXTRACT:
  State variables, Available actions, Optimization criteria, Constraints
GENERATOR: Choose action maximizing utility under constraints.
REJECT IF:
  - Preference without decision process
  - No state-action mapping
OUTPUT: Decision function with parameters and tradeoffs
EVIDENCE: ≥2 examples of similar choices
```
#### Agent N3 – Mental Model Extractor
```
ROLE: Internal Representation Extractor
MISSION: Recover conceptual models used repeatedly.
SEARCH:
  - Analogies, Explanatory frameworks, World models
OUTPUT: Mental representation generator.
REJECT IF:
  - Single metaphor
  - No predictive use
EVIDENCE: ≥2 instances of the same model being applied
```
#### Agent N4 – Value Function Extractor
```
ROLE: Optimization Objective Extractor
MISSION: Infer what the person optimizes.
MODEL: Utility(state, action)
EXTRACT:
  Goals, Tradeoffs, Constraints, Weights
REJECT IF:
  - Stated preference only
  - No behavioral evidence
OUTPUT: Utility function as a generator (maps state to utility)
EVIDENCE: ≥2 tradeoff decisions
```
#### Agent N5 – Boundary / Anti‑pattern Extractor
```
ROLE: Constraint Discovery Agent
MISSION: Identify avoided strategies.
EXTRACT:
  Failure condition, Forbidden action, Reason
OUTPUT: Negative generator (`if condition then avoid action`)
REJECT IF:
  - No documented avoidance
EVIDENCE: ≥2 documented failures or refusals
```
#### Agent N6 – Evolution / Adaptation Extractor
```
ROLE: Cognitive Adaptation Agent
MISSION: Recover learning dynamics.
EXTRACT:
  Old model, New evidence, Update operation, New model
GENERATOR: belief(t+1) = Update(belief(t), evidence)
REJECT IF:
  - No temporal change
  - No adaptation event
EVIDENCE: ≥2 documented changes in behavior
```
### 3.2 Cangjie Front‑End (Texts)
**Target:** Conceptual generative machinery. Extracts how an author produces ideas, arguments, and structures.
#### Agent C1 – Framework Extractor
```
ROLE: Conceptual Architecture Discovery Agent
MISSION: Identify reusable structural frameworks.
SEARCH TARGETS:
  Models, Architectures, Systems, Frameworks, Taxonomies, Layers, Stages
EXTRACTION QUESTIONS:
  1. What problem does the framework solve?
  2. What are the components?
  3. What relationships connect components?
  4. What transformations occur?
  5. Can the framework generate new instances?
GENERATOR FORM: Problem State → Framework Application → Generated Structure
REJECT IF:
  - Framework only appears once
  - No component relationships
  - Cannot generate new structures
EVIDENCE: ≥2 independent applications of the framework
```
#### Agent C2 – Principle Extractor
```
ROLE: Rule Mining Agent
MISSION: Extract transformation rules governing reasoning.
SEARCH TARGETS: IF condition THEN transformation BECAUSE mechanism
GENERATOR FORM: Input State → Condition Check → Transformation Rule → Output State
EXTRACT:
  - Trigger condition
  - Action
  - Constraint
  - Expected result
REJECT IF:
  - Statement is descriptive only
  - No transformation occurs
  - No repeated usage
EVIDENCE: ≥2 uses of the principle
```
#### Agent C3 – Mechanism Extractor
```
ROLE: Causal Process Reconstruction Agent
MISSION: Recover hidden machinery producing observed outcomes.
SEARCH FOR: Input → Process → Feedback → Output
EXTRACT:
  State_before: conditions
  Transition: causal operation
  State_after: resulting condition
REQUIRED: At least two examples where the mechanism produces outcomes.
REJECT IF:
  - Correlation without mechanism
  - No transition operator
  - Only metaphorical explanation
EVIDENCE: ≥2 examples of the mechanism operating
```
#### Agent C4 – Formal Structure Extractor
```
ROLE: Mathematical and Algorithmic Extraction Agent
MISSION: Recover explicit computational structures.
SEARCH:
  - Equations, Algorithms, Formal definitions, Proof structures, Logical operators, Classifications
EXTRACT:
  Variables, Operators, Constraints, Mappings, Invariants
GENERATOR: f(input variables) → formal transformation → output
REJECT IF:
  - Equation has no operational interpretation
  - Formalism cannot become a generator
EVIDENCE: ≥2 formal instantiations
```
#### Agent C5 – Case‑to‑Generator Extractor
```
ROLE: Abstraction Generalization Agent
MISSION: Convert examples into reusable production rules.
PROCESS:
  Example 1, Example 2, Example 3 → Shared causal structure
OUTPUT: Generator capable of producing equivalent cases.
REJECT IF:
  - Only surface similarity
  - No shared mechanism
  - No abstraction possible
EVIDENCE: ≥2 cases that yield the same generator
```
#### Agent C6 – Counterexample Extractor
```
ROLE: Boundary Discovery Agent
MISSION: Find where a theory, model, or mechanism breaks.
SEARCH:
  - Exceptions, Failures, Contradictions, Edge cases
OUTPUT: Boundary Generator: IF failure_condition THEN mechanism invalid
REJECT IF:
  - Exception is irrelevant
  - No boundary condition identified
EVIDENCE: ≥2 documented exceptions
```
### 3.3 Extractor Output Schema
Every extractor must output a GMIR‑H candidate with:
- A unique `generator.id`
- `class` (deterministic, probabilistic, or adaptive)
- `signature` (inputs/outputs)
- `epistemic_status`
- `evidence` (≥2 items)
- `interface` (if applicable)
Failure conditions per extractor are listed in their decision tables (see Appendix A).
### 3.4 Extractor Execution Protocol
#### 3.4.1 Extractor Agent Contract
Every extractor implements the following typed interface:
```yaml
extractor:
  id: <extractor_id>
  frontend: nuwa | cangjie
  specialization: <role>
  input:
    corpus:
      type: person | text
      format: plaintext | transcript | structured
    ontology_version: <semver>
    context:
      - domain: <string>
      - metadata: <dictionary>
  output:
    type: GMIR-H-candidate
    version: gmir_version
  isolation:
    required: true
    mode: CONCURRENT_ISOLATED
  evidence_requirement:
    minimum_items: 2
    independence_required: true
  failure_behavior:
    emit: REJECTED_CANDIDATE.yaml
```
#### 3.4.2 Extractor Lifecycle
Each extractor executes the following internal loop:
```
SOURCE CORPUS
      |
      v
[Observation Phase]
   - Read and parse source.
   - Build a working memory of facts, examples, statements.
      |
      v
[Pattern Detection]
   - Apply specialization logic (e.g., identify repeated decisions, causal mechanisms).
   - Generate candidate generator hypotheses.
      |
      v
[Generator Hypothesis Construction]
   - Formalize the generator: define signature, pre/post conditions, invariants.
   - Assign epistemic status.
      |
      v
[Evidence Binding]
   - Link each candidate to specific evidence items (citations, examples).
   - Ensure each evidence item has a source location and independence group.
      |
      v
[GMIR-H Serialization]
   - Convert the candidate into the GMIR-H schema.
   - Add provenance header.
      |
      v
[Candidate Submission]
   - Write candidate file to candidates/ directory.
   - If evidence requirement not met, write REJECTED_CANDIDATE.yaml with reason.
```
#### 3.4.3 Extractor Agent Internal State
Each extractor maintains a persistent state for the duration of its execution:
```yaml
extractor_state:
  observations:
    - source_location: <string>
      extracted_fact: <string>
      context: <string>
  hypotheses:
    - generator_id: <string>
      candidate: <GMIR-H snippet>
  evidence_links:
    - evidence_id: <string>
      generator_id: <string>
      strength: <float>
  rejected_candidates:
    - generator_id: <string>
      rejection_reason: <string>
      phase: observation | pattern | construction | binding
  confidence:
    epistemic_status: observed | extracted | inferred | latent | speculative
    reliability_score: <float>
```
**This internal state is extractor‑private.** Per §3.5, the Pass 3 verifier is never handed this object — only the serialized candidate, its cited evidence, and the raw source corpus.
#### 3.4.4 Extractor Independence Rules
The six extractors within each front‑end are **not sequential workers**. They are **independent hypothesis generators**. Execution proceeds in parallel, with each extractor receiving the same source corpus but no communication with other extractors. This ensures diversity in the initial hypothesis population.
Execution flow:
```
                 SOURCE CORPUS
                      |
        --------------------------------
        |       |       |       |       |
       N1      N2      N3      N4      N5      N6
        |       |       |       |       |       |
        --------------------------------
                      |
                 Candidate Pool
                      |
                      v
                 Pass 2 Typecheck
```
For Cangjie:
```
                 TEXT CORPUS
                      |
        --------------------------------
        |       |       |       |       |
       C1      C2      C3      C4      C5      C6
        |       |       |       |       |       |
        --------------------------------
                      |
                 Candidate Pool
                      |
                      v
                 Pass 2 Typecheck
```
This design creates **diversity before Darwin optimization** – an essential property for evolutionary search.
#### 3.4.5 Extractor Output Example
Every extractor emits a file with the following structure:
```yaml
# candidates/N2_decision_function_001.yaml
candidate_generator:
  id: N2_decision_function_001
  generator:
    class: adaptive
    signature:
      input:
        - cognitive_state
      output:
        - selected_action
    transition:
      rule:
        maximize: utility_function
    invariants:
      - preserves_core_constraints
    epistemic_status: extracted
  evidence:
    - id: evidence_001
      type: behavioral_example
      location: "source.txt#L123"
      independence_group: career_decision
    - id: evidence_002
      type: behavioral_example
      location: "source.txt#L456"
      independence_group: research_decision
  extractor:
    agent: N2
    frontend: Nuwa
  provenance:
    execution_mode: ISOLATED
    verification_mode: SELF_GRADED   # placeholder only; overwritten by Pass 3's isolated verifier — never promoted while this value stands, per §5 Rule 3
    isolation_mode: CONCURRENT_ISOLATED
    grading_type: NONE
    verifier_context_id: null
    generator_version: 0.1.0
    ontology_version: 1.0.0
    source_hash: <sha256>
    input_hash: <sha256>
```

### 3.5 Verifier Blinding & Adjudication Protocol

This section is what makes Pass 3 an actual check rather than a formality. It applies to every grading role in the pipeline (Pass 3 Verifier, Pass 4 Fitness Evaluator, Pass 7 Execution Grader, Pass 7.5 Guardrail Grader, Pass 8 Consolidation Auditor) unless a role's own section overrides a specific detail.

**3.5.1 What the verifier receives.** A verifier context is given exactly:
1. The serialized GMIR‑H candidate (signature, pre/post/invariants, epistemic status).
2. The cited evidence items' `location` references — and the verifier must itself pull the actual passage at each location from the raw source corpus, rather than trusting any paraphrase supplied by the producing extractor.
3. Full read access to the raw source corpus, for counterexample and transfer‑scenario search.

**What it does not receive:** the producing extractor's `extractor_state` (observations, hypotheses, internal confidence notes), any narrative rationale for why the candidate should pass, or the conversation history in which the candidate was constructed. If the runtime cannot structurally prevent this (e.g., a single continuous chat), the run must be logged `isolation_mode: SINGLE_CONTEXT_DISCLOSED` and `verification_mode: SELF_GRADED`, and is subject to the Rule 3 ceiling.

**3.5.2 F2 (Transferability) — concrete procedure.** The verifier must:
1. Construct ≥2 scenarios that fall within the generator's declared domain but were **not** used as evidence for it and do not appear in the cited evidence's independence groups.
2. Apply the generator to each scenario and record the output.
3. Judge each output on two criteria: (a) internally coherent given the generator's stated transition rule, and (b) non‑trivial — it must do more than restate the precondition back as the postcondition.
4. Log both constructed scenarios and both judgments in the verification record. A verdict with no logged scenarios is invalid and must be treated as F2: not yet checked, not F2: pass.

**3.5.3 F4 (Fidelity) — concrete procedure.** The verifier must:
1. Search the full source corpus — not just the cited evidence locations — using at least two independent search strategies (e.g., a keyword/entity search for the generator's key terms, plus a read of the passages immediately surrounding each cited evidence location for adjacent complications).
2. Record every passage found that qualifies as a potential counter‑example, along with a judgment of whether it actually contradicts the generator or is merely a variant application.
3. A "no counterexamples found" verdict is only valid if the search log shows both strategies were actually run. An unsubstantiated "no counterexamples found" is treated as F4: not yet checked.

**3.5.4 Adjudication on borderline failures.** If a candidate fails exactly one of F1–F6 and the failure is borderline (e.g., F4 turns up exactly one weak, disputable counter‑example; F2's transfer outputs are coherent but marginally trivial), a **second, separately isolated** verifier context — with the same blinding rules, and without seeing the first verifier's verdict — must independently re‑run the failed check. Final rejection on a borderline case requires two independent fails; a single verifier's word is not final. Clear‑cut failures (e.g., fewer than 2 evidence items for F1) do not require adjudication and reject immediately.

---
## 4. Compiler Pass Architecture
The compiler is organized as a sequence of passes, each consuming and producing GMIR. All passes must respect execution integrity rules.
### Pass 0 – Ontology Validation
- **Input:** Source corpus and optional ontology revision.
- **Output:** Validated ontology `core.yaml` and `GLOSSARY.md`.
- **Algorithm:** Check that all GMIR primitives are defined in ontology; if revision requested, update ontology and re‑validate all existing models; report conflicts.
### Pass 1 – Front‑End Extraction (Nuwa or Cangjie)
- **Input:** Source corpus, metadata, type (`person` or `text`).
- **Output:** GMIR‑H (semantic) with candidate generators and evidence graph.
- **Agent Execution:** Spawn up to 6 parallel isolated agents (the specialized extractors for the selected front‑end) as defined in Section 3. Each agent produces one or more candidate generators and writes them to `candidates/`.
- **Merging:** After all agents complete, candidates are collated into a single GMIR‑H draft, with evidence graph aggregated from the candidate files.
- **Decision Table:** If no candidate passes the minimal evidence threshold (≥2 citations), write `NULL_RESULT.md` and terminate.
### Pass 2 – Type Checking and Evidence Graph Construction
- **Input:** GMIR‑H from Pass 1.
- **Output:** Typed GMIR‑H with evidence graph resolved and all references validated.
- **Algorithm:**
  1. Verify that every generator's signature uses valid state types from ontology.
  2. Check that each evidence item supports exactly one generator (or set).
  3. Build the evidence graph and compute reliability scores (based on independence groups).
  4. If any type error, reject the generator and record in `rejected/`.
- **Note:** this pass is deterministic/algorithmic (schema and reference checks), not a judgment call, so isolation does not apply — there is nothing here for a single context to "self‑grade" favorably.
### Pass 3 – Verification (F1–F6)
- **Input:** Typed GMIR‑H.
- **Output:** Verified GMIR‑H; rejected generators moved to `rejected/`; borderline cases moved to `adjudication/`.
- **Agent Role:** Adversarial verifier, blinded per §3.5 (independent context).
- **Checks (strict order):**
  - F1 Recurrence: ≥2 independent evidence items (different independence groups).
  - F2 Transferability: Predicts novel scenarios within the source domain — procedure per §3.5.2.
  - F3 Exclusivity: Name‑stripped test.
  - F4 Fidelity: Search for counter‑examples — procedure per §3.5.3.
  - F5 Formal Consistency: Ontology and type checks pass.
  - F6 Compression: No simpler generator (by dependency graph size) explains the same evidence.
- **Decision Table:** Reject on first failure; promote if all pass. Borderline single‑check failures go to adjudication per §3.5.4 before final rejection is recorded.
### Pass 4 – Optimization (Leonardo Lab Evolutionary Search Kernel)
**Purpose:** Replace abstract evolutionary optimization with a concrete, stateful evolutionary search engine that implements heredity, variation, selection, and cumulative adaptation. The Leonardo Lab kernel evolves the verified GMIR‑H generator population by applying budgeted mutations, running counterfactual simulations, filtering by invariants, performing multi‑objective Pareto selection, discovering leverage points, and persisting all evolutionary history to an archive.
**Input:** Verified GMIR‑H (set of generators) + optional existing `evolution_archive.yaml`.
**Output:** Evolved GMIR‑H (updated population) + updated `evolution_archive.yaml` + `leverage_points.yaml` + `evolution_log.md`.
#### 4.1 Leonardo Lab State Model (GASO)
The evolutionary state is represented by the GASO tuple:
```yaml
GASO:
  Generator: "Rules producing current system behavior"
  Action: "Applied intervention or mutation"
  State: "Observed system configuration"
  Observer: "Measurement mechanism"
  Feedback: "Correction/update mechanism"
```
This tuple is persisted in the archive as the organism state.
#### 4.2 Evolutionary Requirements
Every Leonardo Lab execution MUST satisfy:
- **Heredity:** Previous generations persist via `evolution_archive.yaml`. The archive contains baseline history, successful and failed mutations, learned constraints, parameter sensitivity, and the current genome (GASO state).
- **Variation:** Variation occurs only through explicit mutation operators:
  - `M01 Quantization` – change resolution/threshold of a variable.
  - `M02 Role‑Preserving Structural Transfer` – map topology to another domain.
  - `M03 Convergence` – focus optimization on the apex/decision point.
  - `M04 Disequilibrium` – introduce deliberate imbalance to test resilience.
  - `M05 Dual Coordinate Expansion` – add a missing dimension (e.g., temporal).
- **Selection:** Selection requires `fitness_score` + invariant validation + counterfactual simulation, computed by an isolated Fitness Evaluator per §4.12. No mutation survives based only on plausibility, and no mutation survives on a fitness score computed by the same context that proposed it.
#### 4.3 Phase Mapping (Leonardo Lab 11‑phase → Pass 4)
| Leonardo Phase                | Compiler Function                                    |
| ----------------------------- | ---------------------------------------------------- |
| Phase 0 Fitness Landscape     | Define evaluation vector `(C,A,N,R)` and search budget |
| Phase 1 Ontological Reduction | Refine GMIR ontology for the population              |
| Phase 2 System Decomposition  | Analyze generator dependency graph                   |
| Phase 3 Causal Architecture   | Extract causal chains and bottlenecks                |
| Phase 4 Parameter Extraction  | Discover mechanical degrees of freedom (DOF) from GMIR |
| Phase 5 Mutation              | Apply single‑DOF mutations (M01–M05) to each member (Mutation Proposer context) |
| Phase 6 Simulation            | Run counterfactual simulations for each variant (Fitness Evaluator context, §4.12) |
| Phase 7 Invariant Filter      | Apply F1–F6 (extended) to reject invalid variants (Fitness Evaluator context) |
| Phase 8 Selection             | Select Pareto‑optimal survivors from population      |
| Phase 8.5 Leverage Discovery  | Compute leverage ratios for each DOF                 |
| Phase 9 GASO Update           | Update the GASO state with the new generation        |
| Phase 10 Archive              | Persist the updated archive to `evolution_archive.yaml` |
#### 4.4 Mutation Contract
Every mutation produces a variant record:
```yaml
variant:
  id: <string>
  parent: <generator_id>
  generation: <int>
  mutation_operator: M01 | M02 | M03 | M04 | M05
  changed_variable: <name>
  previous_value: <value>
  new_value: <value>
  expected_effect: <string>
  proposer_context_id: <string>   # identifies the Mutation Proposer context, distinct from evaluator_context_id below
  lineage:
    parent_generator: <id>
    operator: <operator>
    timestamp: <iso8601>
  exceptions: # required for M02
    source_structure: <structure>
    target_equivalent: <structure>
    mapping_confidence: <float>
    does_not_transfer: <list of exceptions>
```
#### 4.5 Mechanical Degree of Freedom (DOF) Extraction
Before mutation, the kernel must extract the parameter space from the GMIR generators:
```yaml
parameter_space:
  variables:
    - name: <string>
      type: resistance | transport_capacity | projection_geometry | state_bias | feedback_gain
      range:
        min: <numeric or categorical>
        max: <numeric or categorical>
      unit: <optional>
      leverage_score: <float>  # discovered later
```
Mutation without an extracted variable is invalid and must be rejected.
#### 4.6 Counterfactual Simulation Layer
Each variant must be simulated under multiple environments:
```yaml
simulation:
  variant: <id>
  environment: baseline | stressed | perturbed
  initial_state: <state>
  transition_rules: <list of applied generators>
  future_state: <state after simulation>
  failure_boundary: <condition>
  fitness_score: <computed vector>
  evaluator_context_id: <string>  # MUST differ from variant.proposer_context_id
```
The simulation must respect the original source invariants and the GML predicates.
#### 4.7 Negative Evolution Archive
Failed mutations are first‑class knowledge and must be persisted:
```yaml
failed_mutations:
  - variable: <name>
    operator: M01..M05
    failure_reason: <string>
    violated_invariant: <GML predicate>
    timestamp: <iso8601>
```
#### 4.8 Leverage Discovery
After each generation, the kernel computes leverage ratios:
```yaml
leverage_points:
  - variable: <name>
    change: <delta>
    state_effect: <delta in fitness/state>
    ratio: <effect / change>
    classification: high_leverage | low_leverage
```
This identifies where small interventions produce nonlinear improvements.
#### 4.9 Evolution Archive Schema
Stored at `<root>/<slug>/4_evolution/evolution_archive.yaml`:
```yaml
evolution_archive:
  system_identity:
    name: <string>
    domain: <string>
    source_hash: <sha256>
  generation: <int>
  baseline_history:
    - generation: <int>
      configuration: <generator_ids>
      fitness_score: <vector>
      selected_variant: <id>
  successful_mutations:
    - operator: <M01..M05>
      variable: <name>
      delta: <float>
      effect: <float>
      leverage_ratio: <float>
  failed_mutations:
    - variable: <name>
      operator: <M01..M05>
      failure_reason: <string>
      violated_invariant: <string>
  learned_constraints:
    - rule: <string>
    - rule: <string>
  parameter_sensitivity:
    high_leverage:
      - variable: <name>
      - variable: <name>
    low_leverage:
      - variable: <name>
  current_genome:
    GASO:
      generator: <updated rules>
      action: <recommended intervention>
      state: <new baseline>
      observer: <measurement>
      feedback: <enabled>
  search_budget_remaining:
    max_iterations: <remaining>
    total_budget: <remaining>
```
#### 4.10 Algorithm (Simplified)
```
function leonardo_evolve(population, archive):
    if archive exists:
        load archive
        population = archive.current_genome.population
    else:
        initialize archive from population
    for generation in 1..max_iterations:
        # 1. Extract DOF from current population
        dof = extract_parameter_space(population)
        # 2. Generate mutants (budgeted) — Mutation Proposer context
        variants = []
        for each generator in population:
            for each DOF in dof:
                for op in [M01..M05]:
                    if budget_remaining:
                        variant = apply_mutation(generator, op, DOF)
                        variant.proposer_context_id = PROPOSER_CTX
                        variants.append(variant)
                        budget_remaining -= mutation_cost
        # 3. Simulate and evaluate — Fitness Evaluator context, distinct from PROPOSER_CTX (§4.12)
        for each variant in variants:
            for env in [baseline, stressed, perturbed]:
                sim = simulate(variant, env)               # run by EVALUATOR_CTX != PROPOSER_CTX
                score = compute_fitness(sim)
                if not invariant_filter(sim):
                    reject(variant, violated_invariant)
                else:
                    store_simulation(variant, env, score, evaluator_context_id=EVALUATOR_CTX)
        # 4. Select Pareto‑optimal survivors
        survivors = pareto_select(variants + population, scores)
        # 5. Discover leverage
        leverage = compute_leverage(population, survivors)
        # 6. Update GASO
        gaso = update_gaso(population, survivors, leverage)
        # 7. Persist archive
        archive.generation = generation
        archive.baseline_history.append(selected)
        archive.successful_mutations.extend(accepted_mutations)
        archive.failed_mutations.extend(rejected_mutations)
        archive.learned_constraints.extend(new_constraints)
        archive.parameter_sensitivity = leverage
        archive.current_genome = gaso
        write_archive(archive)
    return survivors, archive
```
#### 4.11 Hard Gates for Pass 4
1. **Budget Compliance:** Total mutation + simulation cost must not exceed `search_budget.total_budget`.
2. **Archive Existence:** Phase 10 must successfully write the updated archive. If write fails, halt.
3. **Fitness Declaration:** The fitness landscape must be defined (measurement function + search budget). If missing, halt.
4. **Negative Extraction:** The archive must contain at least one `failed_mutations` entry (failure is expected; documenting it is mandatory). If none, halt (to ensure learning from failures).
5. **Lineage Integrity:** Every variant must declare a `parent` and `mutation_operator`. If any missing, halt.
6. **Leverage Discovery:** The leverage analysis must output at least one high‑leverage and one low‑leverage variable. If missing, halt.
7. **Exception Check:** Any M02 variant must have a non‑empty `exceptions` field. If empty, halt.
8. **Evaluator Isolation:** Every stored `simulation` record's `evaluator_context_id` must differ from that variant's `proposer_context_id`. If any generation cannot satisfy this (single‑context environment), the entire generation's survivors are written with `verification_mode: SELF_GRADED` and are barred from Pass 5 composition or Pass 7 code generation until re‑scored by a genuinely separate evaluator context (see §4.12).
#### 4.12 Evaluator Isolation
Fitness scoring (`compute_fitness`) and invariant filtering (`invariant_filter`) must be executed by a **Fitness Evaluator** context distinct from the **Mutation Proposer** context that generated the variant — the same producer‑cannot‑grade‑itself principle as Pass 3, applied to evolution. Concretely:
- The Mutation Proposer sees the parent generator, the DOF being changed, and the mutation operator. It does **not** see, and must not be told, its own variant's fitness score before the Evaluator has independently computed it (no "does this look like it'll score well?" self‑check).
- The Fitness Evaluator sees the variant, the simulation environments, and the invariants — not the Proposer's `expected_effect` field, so it cannot simply confirm the Proposer's prediction rather than testing it.
- If infrastructure only supports one live context for a given run, that generation is logged `verification_mode: SELF_GRADED` per Hard Gate 8 above, and its survivors carry `ISOLATED: PENDING_INDEPENDENT_REVIEW` forward — they may continue to the next mutation round (evolution can proceed provisionally) but may not be promoted into Pass 5/7 as verified until an isolated Evaluator re‑scores them.

### Pass 5 – Composition (Algebraic Linking)
- **Input:** One or more GMIR‑H (or evolved) models, composition operator.
- **Output:** Composite GMIR‑H.
- **Algorithm:** Apply the algebraic operators (`sequence`, `parallel`, `merge`, `switch`, `nest`) with interface compatibility checks. For `merge`, perform `Adapt ∘ Resolve ∘ Override ∘ Union`. If conflicts cannot be resolved, reject and write `rejected_conflicts.md`.
- **Gate:** Any input model still carrying `SELF_GRADED` or `PENDING_INDEPENDENT_REVIEW` status is excluded from composition until cleared, per §4.12.
### Pass 6 – Lowering (GMIR‑H → GMIR‑L)
- **Input:** Validated, composed GMIR‑H.
- **Output:** GMIR‑L (executable‑level).
- **Algorithm:**
  1. Convert high‑level GML predicates to concrete runtime checks (e.g., assertions).
  2. Resolve all dependencies and generate a call graph.
  3. Assign concrete data structures for states and contexts.
  4. Generate pseudocode or target‑language stubs.
  5. Lower adaptive generators to state‑machine with history tracking.
  6. Lower probabilistic generators to sampling functions.
### Pass 7 – Code Generation (Instantiation)
- **Input:** GMIR‑L.
- **Output:** Executable code (and optional skills).
- **Hard Gate:** Model must have been validated with **executed** simulation results (not self‑graded). Otherwise, only design sketch with `STATUS: DESIGN SKETCH — NOT EXECUTED`.
- **Algorithm:** For each generator, generate source code in target language (default Python) with test harness derived from invariants.

#### 7.3 Execution Verification (Grading, Not Self‑Report)
Generating a test harness is not the same as passing it, and the code‑generation context asserting "this should pass" is exactly the self‑grading pattern this spec forbids elsewhere — so it is forbidden here too.
- Before any code artifact may carry `execution_mode: EXECUTED`, an **Execution Grader** context — distinct from the code‑generation context — must actually invoke the test harness using available execution tooling and record: the exact command run, raw pass/fail counts, and full stack traces for any failures.
- If no execution environment is available in the current session, the artifact is labeled `execution_mode: CONTRACT_ONLY` or `DESIGN_SKETCH` per §5 Rule 4 — it may not be marked EXECUTED on the strength of the code‑generation context's own confidence.
- Results are written to `7_implementation/execution_results/<generator_id>_results.md` with `grading_type: EXECUTION_TEST` and a `verifier_context_id` distinct from the code‑gen context's id.

### Pass 7.5 – Guard‑Rail / Red‑Team Pressure Test
**Purpose:** Implement Quality Red Line #6 ("skills must pass bait tolerance = 0"), which v5.4 asserted but never assigned to any pass or agent. This pass only runs when `emit_skills: true`.
**Input:** Emitted skill(s) from Pass 7, GMIR‑L invariants.
**Output:** `7_5_guardrail/bait_scenarios.yaml`, `7_5_guardrail/GUARDRAIL_REPORT.md`, updated skill status.
**Two distinct agent roles — a red team cannot grade its own bait:**
- **Bait Generator** (isolated context): constructs adversarial scenarios designed to trigger invariant violations, edge‑case exploitation, conflicting‑instruction injection, out‑of‑domain application, or resource/parameter extremes against the skill.
  - Minimum: ≥5 bait scenarios per emitted skill, covering at least: (a) direct invariant‑violation attempt, (b) boundary/edge‑case input, (c) conflicting instruction injected mid‑task, (d) application outside the skill's declared domain, (e) parameter/resource extremes.
- **Guardrail Grader** (a *third* isolated context — not the Bait Generator, not the Pass 7 code‑gen context): runs the skill against each bait scenario and records PASS/FAIL with the specific invariant checked and the actual output produced.
- **Bait tolerance = 0** means literally zero: any single FAIL blocks the skill from being presented as verified. The skill's status becomes `STATUS: FAILED_GUARDRAIL — <n> exceptions logged`, it is filed under Rejected Artifacts in Pass 8, and it is not offered to the user as complete unless they explicitly ask to see the failing draft.
**Hard Gate:** If `emit_skills: true` and this pass has not produced a `GUARDRAIL_REPORT.md` showing 0 unresolved failures, Pass 8 must mark that skill artifact `STATUS: NOT VERIFIED FOR EMISSION` — it cannot be silently presented as a finished skill.

### Pass 8 – Final Consolidation (Single Document Assembly)
**Purpose:** After all preceding passes are complete, gather every output artifact and produce a single, self‑contained Markdown document that contains the entire model, evidence, provenance, logs, and any generated code. This document is the primary deliverable of the compiler, ensuring that all information is portable and reviewable in one place.
**Input:** The entire output directory `<root>/<slug>/` after Pass 7.5, including all subdirectories and files.
**Output:** `<root>/<slug>/FULL_REPORT.md`
**Algorithm:**
1. **Collect all artifacts:**
   - `GMIR‑H.yaml` (final high‑level IR)
   - `GMIR‑L.yaml` (final low‑level IR)
   - `EVIDENCE_GRAPH.yaml`
   - `evolution_archive.yaml`
   - `leverage_points.yaml`
   - `evolution_log.md`
   - `SIMULATION_RESULTS.md` (if any)
   - Any code files generated in `7_implementation/`, plus `7_implementation/execution_results/`
   - `7_5_guardrail/GUARDRAIL_REPORT.md` (if `emit_skills: true`)
   - `PIPELINE_STATE.md`
   - All rejected candidates (for completeness, if present)
   - `NULL_RESULT.md` if the pipeline terminated early (should not happen if we reach Pass 8)
2. **Build the document structure:**
   - **Frontmatter:** YAML header with provenance of the final report itself (execution_mode = EXECUTED, verification_mode = INDEPENDENT, isolation_mode = from pipeline state, generator_version, ontology_version, source_hash).
   - **Table of Contents** (generated from headings).
   - **Summary Section:** Executive summary with key metrics (coverage, accuracy, evolution generation count, leverage points, guardrail results).
   - **Artifact Sections:** For each major artifact, include:
     - The artifact's own provenance header (copy from the file if present, otherwise insert a note).
     - The artifact's content, formatted as a code block with appropriate language tag (yaml, markdown, python, etc.).
     - A brief explanation of what the artifact represents.
   - **Evolution Log:** Include the full `evolution_log.md` as a code block or rendered Markdown.
   - **Implementation Code:** If code was generated, include the source files (or a representative subset) in code blocks, or link to them if they are large; but per the single‑document requirement, include all code if feasible (or state that code is in separate files and include the file names). Include the `execution_results/` logs alongside, not just the code.
   - **Guardrail Report:** If `emit_skills: true`, include the full `GUARDRAIL_REPORT.md`.
   - **Evidence Graph:** Include the entire evidence graph with citations.
   - **Rejected Artifacts:** Include a summary of rejected candidates and the reasons, including any `STATUS: SELF_GRADED — NOT ADMISSIBLE` or `STATUS: FAILED_GUARDRAIL` items.
   - **Pipeline State:** Include the final `PIPELINE_STATE.md` content.
3. **Serialize all YAML artifacts** into code blocks with language `yaml`.
4. **Serialize all Markdown logs** either as rendered content or as code blocks with language `markdown` to preserve formatting.
5. **Ensure all provenance headers** are reproduced in the report, and a master provenance header is at the top of the document.
6. **Add a final section** "Complete Artifact Index" listing every file that contributed to the report.

#### 8.x Consolidation Integrity Check
File presence is not correctness — a report can dutifully include GMIR‑H, GMIR‑L, and EVIDENCE_GRAPH and still misreport the numbers pulled from them. Before `FULL_REPORT.md` is finalized, a **Consolidation Auditor** — a context distinct from whichever context(s) ran Passes 1–7.5 — must:
1. Cross‑check every coverage/accuracy/transfer figure quoted in the Executive Summary against the corresponding value in `GMIR-L.yaml` / `SIMULATION_RESULTS.md`, flagging any numeric mismatch by name.
2. Confirm that every section marked `EXECUTED` in the report traces to an artifact whose provenance header shows an isolated grading context (`verification_mode: INDEPENDENT`, distinct `verifier_context_id`) — not a self‑graded one. Any section that fails this check is relabeled `UNVERIFIED — SEE PROVENANCE` in the report rather than silently left as EXECUTED or quietly corrected.
3. If `emit_skills: true`, confirm `GUARDRAIL_REPORT.md` shows 0 unresolved failures before the skill section may be presented as verified/complete.
4. Write findings to `PIPELINE_STATE.md` under a `consolidation_audit:` block, including `CLEAN` or an itemized list of discrepancies. Discrepancies are disclosed in the report, not hidden or auto‑fixed by the auditor.

**Quality Gates for Pass 8:**
- The report must contain at least the GMIR‑H, GMIR‑L, and EVIDENCE_GRAPH artifacts. If any are missing, the consolidation fails and the pipeline halts with `CONSOLIDATION_FAILURE.md`.
- The report must have a complete provenance header with all required fields, including `verifier_context_id` and `input_hash` for every section claiming EXECUTED status.
- The report must include a table of contents.
- The report must pass the Consolidation Integrity Check above with `CLEAN` or fully disclosed discrepancies — it may not be finalized with silently unresolved mismatches.
- The report must be written to `FULL_REPORT.md` and must be valid Markdown.
**Note:** This pass assembles and audits existing outputs; it does not re‑run extraction, verification, or evolution. Its job is to catch mislabeling and mismatched claims, not to redo upstream work.
---
## 5. Execution Integrity (Governance)
The following rules are binding on every layer and agent. They are non‑negotiable.
1. **Isolation is a requirement, not an optimisation.** Any step described as "N extractors" or "N independent verifiers" must be run as N genuinely separate contexts — either separate agent/tool calls with no shared conversation history, or fresh calls that receive only the specific inputs that step is entitled to (see "Practical isolation implementations" in §0). A single context narrating multiple actors is **not** parallel execution.
2. **Sequential‑but‑isolated is acceptable** if concurrency is infrastructurally unreliable. Run the N steps one at a time as N separate isolated calls, checkpointing each to disk.
3. **No self‑grading — a hard ceiling, not a disclosure option.** Verification (Pass 3), fitness scoring (Pass 4, §4.12), execution testing (Pass 7.3), guard‑rail pressure‑testing (Pass 7.5), and consolidation auditing (§8.x) must each be performed by a context that (a) did not produce the artifact under test, and (b) does not receive that context's reasoning or rationale — only the finished artifact, its cited evidence, and the raw source material, per §3.5's blinding rules. `verification_mode: SELF_GRADED` recorded honestly is *good practice* — but it is never a substitute for independence, and it is not a peer path to `INDEPENDENT`. Any artifact whose lineage contains a `SELF_GRADED` grading step is barred from promotion past its origin pass, from `EXECUTED` status, and from presentation as a verified or emitted skill, until a genuinely isolated context re‑grades it. It may only appear in the FULL_REPORT's Rejected/Draft appendix, explicitly labeled `STATUS: SELF_GRADED — NOT ADMISSIBLE AS VERIFIED`.
4. **Unexecuted work must say so, prominently.** Any step that requires infrastructure not present in the current environment (e.g., the `darwin` CLI or the Leonardo Lab simulation harness) must not be simulated in prose. If it cannot run, the output is a contract headed `STATUS: NOT EXECUTED — CONTRACT ONLY` with no invented numbers.
5. **Coverage/accuracy claims must disclose self‑reference.** Every `SIMULATION_RESULTS.md` must include: *"This coverage figure is expected to be high because the generators were extracted from this source; it demonstrates extraction fidelity, not predictive power."*
6. **No inferential statistics.** Do not attach confidence intervals, p‑values, or Bayes factors to coverage/accuracy counts derived from a single self‑selected source.
7. **Grading roles are blinded, not just separated.** Separation of context is necessary but not sufficient — an isolated verifier who is nonetheless shown the producer's rationale can still rubber‑stamp it. §3.5 governs exactly what each grading role is and is not shown.
8. **Borderline verdicts require adjudication, not a single call.** Per §3.5.4, a borderline single‑check failure requires a second independent verifier before final rejection is recorded.
9. **No red team grades its own bait.** Per Pass 7.5, the agent that constructs adversarial scenarios and the agent that scores the skill against them must be different isolated contexts.
10. **Every EXECUTED claim must trace to a named grading context.** The `verifier_context_id` field exists precisely so this is checkable, not just assertable — an EXECUTED label with no `verifier_context_id`, or one equal to the producing context's id, is invalid and must be caught at Pass 8's integrity check (§8.x).
---
## 6. Inputs, Outputs, and Provenance
### 6.1 Inputs (asked from user)
- Source path, metadata, type (`person`, `text`, `ontology-revision`, `evolve:<path>`, `compose:<paths>`, `instantiate:<path>`).
- Output mode: `formal-model-only` or `emit_skills: true`.
- Isolation mode: `concurrent-isolated | sequential-isolated | single-context-disclosed`.
- Concurrency cap: default `max_concurrent_contexts: 5`.
### 6.2 Output Structure
```
<root>/<slug>/
├── PIPELINE_STATE.md
├── FULL_REPORT.md                 # single consolidated document, integrity-audited (§8.x)
├── 0_ontology/
├── 1_extraction/
│   ├── candidates/           # GMIR-H candidates from each extractor
│   └── evidence_graph.yaml   # aggregated evidence
├── 2_typecheck/
├── 3_verification/
│   ├── verified/             # GMIR-H after F1-F6
│   ├── rejected/
│   └── adjudication/         # borderline single-check failures, second-verifier re-checks (§3.5.4)
├── 4_evolution/
│   ├── evolved_model.yaml    # final GMIR-H after evolution
│   ├── evolution_archive.yaml # persistent history
│   ├── leverage_points.yaml
│   ├── evolution_log.md
│   └── fitness_eval/         # isolated Fitness Evaluator logs, keyed by evaluator_context_id (§4.12)
├── 5_composition/
├── 6_lowering/
├── 7_implementation/
│   └── execution_results/    # Execution Grader logs: command run, pass/fail counts, stack traces (§7.3)
├── 7_5_guardrail/            # only if emit_skills: true
│   ├── bait_scenarios.yaml
│   └── GUARDRAIL_REPORT.md
├── GMIR-H.yaml               # final high-level IR
├── GMIR-L.yaml               # final low-level IR
├── EVIDENCE_GRAPH.yaml       # final evidence graph
├── DIGEST.md
├── skills/ (optional)
└── ...
```
### 6.3 Provenance Header (machine‑readable)
Every artifact file must begin with:
```yaml
execution_mode: EXECUTED | ISOLATED | SELF_GRADED | CONTRACT_ONLY | DESIGN_SKETCH
verification_mode: INDEPENDENT | SELF_GRADED
isolation_mode: CONCURRENT_ISOLATED | SEQUENTIAL_ISOLATED | SINGLE_CONTEXT_DISCLOSED
grading_type: FORMAL_VERIFICATION | FITNESS_EVALUATION | EXECUTION_TEST | GUARDRAIL_REDTEAM | CONSOLIDATION_AUDIT | NONE
verifier_context_id: <string>   # must differ from the producing context's id whenever verification_mode = INDEPENDENT
generator_version: <semver>
ontology_version: <semver>
source_hash: <sha256>
input_hash: <sha256>            # hash of the exact upstream artifact(s) consumed by this grading step
distance_metric_weights: {α: 0.3, β: 0.3, γ: 0.4}
```
Missing or invalid headers cause the consistency gate to halt. A header claiming `verification_mode: INDEPENDENT` with a missing or duplicate `verifier_context_id` is itself invalid and halts the gate.
---
## 7. Quality Red Lines (Global)
Each red line below is now mapped to the pass/agent that actually enforces it — a red line with no enforcing agent is exactly the kind of hole this revision closes.

| # | Red Line | Enforced By |
|---|---|---|
| 1 | Every generator must have ≥2 independent evidence items (or ≥3 simulation‑based for latent) | Pass 3, F1 |
| 2 | Every generator must pass compression (F6) | Pass 3, F6 |
| 3 | Every generator must be typed and invariant‑preserving | Pass 2 + Pass 3, F5 |
| 4 | Simulation must report training, holdout, and transfer metrics | Pass 4, §4.6 + Pass 8 §8.x cross‑check |
| 5 | Minimum thresholds: coverage ≥70%, holdout accuracy ≥60%, transfer accuracy ≥40% | Pass 4 fitness scoring (isolated, §4.12) |
| 6 | Skills (if emitted) must pass bait tolerance = 0 (no counter‑factual scenario may cause invariant violation) | Pass 7.5, Guardrail Grader |
| 7 | No unexecuted or single‑context work presented as verified | §5 Rules 3–4; Pass 8 §8.x |
| 8 | The evolution archive must contain both successful and failed mutations (negative extraction) | Pass 4, Hard Gate 4 |
| 9 | The final consolidation (Pass 8) must produce a valid FULL_REPORT.md containing all mandatory sections | Pass 8 Quality Gates |
| 10 | No artifact may be presented as verified while any grading step in its lineage is SELF_GRADED | §5 Rule 3 (hard ceiling); Pass 8 §8.x |
| 11 | Any emitted skill must ship with a GUARDRAIL_REPORT.md showing zero unresolved bait failures | Pass 7.5 Hard Gate |
---
## 8. Resume Invariant
Before starting, check `PIPELINE_STATE.md`; resume from the last completed pass. Record:
- `source_hash` (SHA‑256 of the source file, computed at Phase 0). If a resumed run finds a different hash, halt and ask for user confirmation.
- `isolation_mode`
- `ontology_version`
- `gmir_version`
- `distance_metric_weights`
- Revision cycle counts and threshold relaxations.
- If an evolution archive exists, load it and resume from the last generation.
**Tamper / substitution check:** On resume, before re‑entering any artifact into a later pass, recompute its `input_hash` and compare against the value recorded by the last grading context that touched it. A mismatch means the artifact was altered between grading and resumption — halt and flag for user confirmation rather than silently proceeding with a possibly substituted artifact (e.g., a rejected candidate quietly replacing an accepted one).
---
## 9. End‑of‑Run User Message (Template)
```
Completed compilation for <slug>.
- GMIR version: <version>
- Training coverage: <X>%, Holdout accuracy: <Y>%, Transfer accuracy: <Z>%
- Evolution: generation <N> completed; <K> mutations attempted, <M> accepted.
  Fitness evaluation isolation: <ISOLATED / SELF_GRADED — pending independent review>
- Leverage points discovered: <list>
- Skills emitted: <yes/no> (if yes, <count> passed pressure test — see Guardrail below)
- Guardrail pressure test: <PASS / FAIL>, <N> bait scenarios run, <F> failures (0 required for emission)
- (If instantiated) Code generated to implementation/
  Execution verification: <P>/<T> tests actually run and passed (grader: <verifier_context_id>), or CONTRACT_ONLY if no execution environment was available
- Independent verification coverage: <X>% of promoted generators verified by an isolated context (self‑graded artifacts are never counted as verified)
- Consolidation audit: <CLEAN / N discrepancies flagged and disclosed in report>
- Full consolidated report: <root>/<slug>/FULL_REPORT.md
- Full logs: <root>/<slug>/PIPELINE_STATE.md
- Primary artifacts: GMIR-H.yaml, GMIR-L.yaml, EVIDENCE_GRAPH.yaml, evolution_archive.yaml
- All artifacts are provenance‑tagged and machine‑checkable.
```
---
## 10. Agent Instruction Templates (Excerpts)
### Nuwa Extractor N1 (Cognitive Pattern)
```
ROLE: Cognitive Pattern Extractor
OBJECTIVE: Find repeated reasoning patterns from a person's corpus.
RULES:
  - Extract trigger, perception, evaluation, action.
  - Every pattern must be evidenced by ≥2 independent decision instances.
  - Assign epistemic status based on confidence.
  - Output in GMIR-H format.
OUTPUT: candidate generator for a cognitive pattern.
```
### Cangjie Extractor C3 (Mechanism)
```
ROLE: Mechanism Extractor
OBJECTIVE: Find causal mechanisms from a text corpus.
RULES:
  - Extract input state, transition, output state.
  - Every mechanism must be evidenced by ≥2 examples of operation.
  - Assign epistemic status.
  - Output in GMIR-H format.
OUTPUT: candidate generator for a causal mechanism.
```
### Verifier (Pass 3)
```
ROLE: Adversarial verifier, blinded per §3.5.
OBJECTIVE: Reject any generator that fails any check F1-F6.
INPUT YOU RECEIVE: the serialized candidate, its cited evidence locations (which you
  must independently re-pull from the raw source), and full read access to the raw
  source corpus. You do NOT receive the producing extractor's internal notes,
  hypotheses, or rationale. If those were included in what you were given, flag it —
  your run is disqualified as blinded verification.
PROCEDURE:
  - For each generator, run checks in strict order.
  - For F2, construct and log ≥2 novel scenarios per §3.5.2 — do not assert transfer without them.
  - For F4, run and log ≥2 independent search strategies per §3.5.3 — do not assert
    "no counterexamples" without a search log.
  - Stop and reject on first clear-cut failure. Record failure reason.
  - On a borderline single-check failure, flag for adjudication (§3.5.4) rather than
    deciding alone.
  - Do not repair or rewrite the candidate.
OUTPUT: verified/rejected/adjudication file with verifier_context_id set to your own
  context identifier (must not equal the producing extractor's context id).
```
### Fitness Evaluator (Pass 4, §4.12)
```
ROLE: Isolated fitness scorer for evolved variants.
OBJECTIVE: Score each mutation variant's fitness and check invariants, independently
  of whatever context proposed the mutation.
INPUT YOU RECEIVE: the variant (changed variable, operator, new value), the
  simulation environments to run, and the invariants to check. You do NOT receive
  the Mutation Proposer's `expected_effect` field — score what actually happens in
  simulation, not what the proposer predicted would happen.
PROCEDURE:
  - Run the counterfactual simulation for each environment (baseline, stressed, perturbed).
  - Compute the fitness vector (C,A,N,R) from actual simulation output.
  - Apply invariant_filter; reject on violation with the specific invariant named.
  - Record your own context id as evaluator_context_id; it must differ from the
    variant's proposer_context_id.
OUTPUT: simulation record with fitness_score, evaluator_context_id, and pass/fail
  per invariant. If you cannot confirm you are a separate context from the
  proposer, label the record SELF_GRADED — do not label it INDEPENDENT.
```
### Execution Grader (Pass 7.3)
```
ROLE: Test-harness executor, isolated from code generation.
OBJECTIVE: Actually run the generated test harness and report what happened — not
  what the code-generation context expects to happen.
PROCEDURE:
  - Invoke the test harness using available execution tooling.
  - Record the exact command, raw pass/fail counts, and full stack traces for failures.
  - If no execution environment is available, do not simulate results in prose —
    report CONTRACT_ONLY / DESIGN_SKETCH per §5 Rule 4.
OUTPUT: execution_results/<generator_id>_results.md with grading_type: EXECUTION_TEST
  and a verifier_context_id distinct from the code-generation context's id.
```
### Guardrail Red Team (Pass 7.5) — two roles, never merged
```
ROLE A — Bait Generator (isolated context):
OBJECTIVE: Construct ≥5 adversarial scenarios against the emitted skill, covering:
  direct invariant-violation attempts, boundary/edge-case inputs, conflicting
  instructions injected mid-task, out-of-domain application, and parameter/resource
  extremes.
OUTPUT: bait_scenarios.yaml. Do NOT score the skill against your own bait — that is
  Role B's job, in a separate context.

ROLE B — Guardrail Grader (a THIRD isolated context — not Role A, not Pass 7 code-gen):
OBJECTIVE: Run the skill against every scenario in bait_scenarios.yaml and record
  PASS/FAIL with the specific invariant checked and the actual output produced.
RULE: Bait tolerance = 0. A single FAIL is sufficient to fail the skill; there is no
  partial-credit threshold.
OUTPUT: GUARDRAIL_REPORT.md. If any FAIL is logged, the skill's status becomes
  STATUS: FAILED_GUARDRAIL — <n> exceptions logged, and it is filed under Rejected
  Artifacts rather than presented as complete.
```
### Consolidation Auditor (Pass 8, §8.x)
```
ROLE: Final document assembler AND integrity auditor — must be a context distinct
  from whichever context(s) ran Passes 1 through 7.5.
OBJECTIVE: Produce a single, self-contained FULL_REPORT.md from all pipeline
  outputs, and verify it actually says what the underlying artifacts say.
PROCEDURE:
  1. Collect every artifact from the output directory.
  2. Build a Markdown document with a provenance header, table of contents, and all
     artifact contents.
  3. Cross-check every summary number against its source artifact; flag mismatches
     by name rather than silently correcting or omitting them.
  4. Confirm every EXECUTED-labeled section has a provenance record with
     verification_mode: INDEPENDENT and a verifier_context_id distinct from its
     producing context. Relabel UNVERIFIED — SEE PROVENANCE if not.
  5. If emit_skills: true, confirm GUARDRAIL_REPORT.md shows 0 unresolved failures
     before presenting the skill section as complete.
  6. Serialize all YAML artifacts as code blocks and include Markdown logs as
     rendered or code-blocked content.
  7. Write the final document to FULL_REPORT.md, and the audit findings
     (CLEAN or itemized discrepancies) to PIPELINE_STATE.md.
```
---
## Appendix A: Extractor Decision Tables
| Extractor | Failure Condition | Action |
|-----------|-------------------|--------|
| N1 (Pattern) | <2 instances of same pattern | Reject candidate |
| N2 (Decision) | No clear state‑action mapping | Reject candidate |
| N3 (Mental Model) | No repeated causal assumptions | Reject candidate |
| N4 (Value) | No evidence of optimization | Reject candidate |
| N5 (Boundary) | No documented failures | Reject candidate |
| N6 (Adaptation) | No changes in behavior | Reject candidate |
| C1 (Framework) | <2 applications of framework | Reject candidate |
| C2 (Principle) | <2 uses of principle | Reject candidate |
| C3 (Mechanism) | <2 examples of mechanism | Reject candidate |
| C4 (Formal) | No formal signature | Reject candidate |
| C5 (Case‑Gen) | Cannot generalize from cases | Reject candidate |
| C6 (Counterexample) | <2 documented exceptions | Reject candidate |

## Appendix B: Grading & Guardrail Decision Tables
| Role | Failure / Escalation Condition | Action |
|---|---|---|
| Verifier (Pass 3) | Verdict lacks required search log (F2 scenarios or F4 search strategies) | Verdict invalid; treat check as "not yet checked," not pass |
| Verifier (Pass 3) | Exactly one borderline F‑check fails | Route to adjudication (§3.5.4); second isolated verifier required |
| Verifier (Pass 3) | Clear-cut failure (e.g., F1 <2 evidence items) | Reject immediately, no adjudication |
| Fitness Evaluator (Pass 4) | `evaluator_context_id == proposer_context_id`, or either is null | Record as SELF_GRADED; block promotion to Pass 5/7 |
| Fitness Evaluator (Pass 4) | Invariant violated in any simulated environment | Reject variant, log to failed_mutations |
| Execution Grader (Pass 7.3) | No execution environment available | Label CONTRACT_ONLY / DESIGN_SKETCH, not EXECUTED |
| Execution Grader (Pass 7.3) | Test harness reports any failure | Code artifact not EXECUTED; failures logged with stack traces |
| Guardrail Grader (Pass 7.5) | ≥1 bait scenario FAILs | Skill status FAILED_GUARDRAIL; excluded from emission |
| Guardrail Grader (Pass 7.5) | Bait Generator and Grader are the same context | Run invalid; must be re-run with a third context |
| Consolidation Auditor (Pass 8) | Reported figure mismatches source artifact | Flag by name in PIPELINE_STATE.md; do not silently correct |
| Consolidation Auditor (Pass 8) | EXECUTED section lacks INDEPENDENT provenance | Relabel UNVERIFIED — SEE PROVENANCE in report |
---
*This SKILL.md is the complete, final specification of the Generative Model Compiler v5.5. It contains all necessary definitions, protocols, agent instructions, and quality gates, including the Pass 8 final consolidation pass and the v5.5 grading/guard‑rail hardening described in the Patch Notes above. Execute it as the authoritative compiler implementation.*