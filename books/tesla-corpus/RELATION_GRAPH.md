---
slug: tesla-corpus
relation_graph_version: 1.0
total_skills: 15
total_relations: 22
note: Conservative linking. Cross-skill-confusion triggers (from A2 disambiguation) are NOT counted as related_skills — they appear in each skill's A2 section as natural language. related_skills only captures depends-on / contrasts-with / composes-with.
---

# Tesla Corpus — Canonical Relation Graph

## Method

For every skill pair, ask: (1) Does using skill B require understanding A first? (depends-on, A→B) (2) Are A and B alternative approaches to similar problems? (contrasts-with) (3) Do A and B frequently appear together in Tesla's own work? (composes-with). Skip pairs with no clear semantic relation.

## Relations (22 total)

### 1. tesla-mental-prototype ← depends-on — tesla-theory-before-experiment
Theory-first establishes why; mental prototype builds the specific artifact. Tesla's method: understand principle, then mental-build, then physical-build.

### 2. tesla-mental-prototype contrasts-with tesla-avoid-premature-concretization
Mental Prototype is the positive discipline (what to do); Avoid Premature is the negative discipline (what NOT to do). Both must be applied together.

### 3. tesla-mental-prototype contrasts-with tesla-never-build-crude
Never Build Crude is the categorical warning; Mental Prototype is the constructive alternative.

### 4. tesla-avoid-premature-concretization contrasts-with tesla-never-build-crude
Same idea different register: Avoid Premature is the framework; Never Build Crude is the slogan.

### 5. tesla-avoid-premature-concretization composes-with tesla-theory-before-experiment
Together: don't build until (a) theory complete AND (b) mental model constructed.

### 6. tesla-instinct-check depends-on tesla-observation-anti-ignorance
Before you can trust instinct, you must have trained observation of stimulus-response chains. Tesla's "fine fibers" require prior observation discipline.

### 7. tesla-instinct-check contrasts-with tesla-mental-prototype
Mental Prototype builds new models; Instinct-Check decides whether to trust an existing model over authority.

### 8. tesla-observation-anti-ignorance composes-with tesla-observe-inner-outer
Observe Inner-Outer is the specific method (trace chain); Observation Anti-Ignorance is the framing principle. Use together.

### 9. tesla-observe-inner-outer contrasts-with tesla-self-control-training
Observe Inner-Outer is perceptual (cognitive input); Self-Control Training is behavioral (will output). Both target self-governance from different sides.

### 10. tesla-automaton-externalization depends-on tesla-observe-inner-outer
Before externalizing your cognitive automaton, you must observe its inner-outer pattern.

### 11. tesla-automaton-externalization contrasts-with tesla-instinct-check
Instinct-Check trusts inner perception; Automaton-Externalization builds systems from observed patterns.

### 12. tesla-recovery-channel-switch contrasts-with tesla-self-control-training
Recovery Channel-Switch is involuntary channel switch for fatigue; Self-Control Training is voluntary will reinforcement. Different recovery regimes.

### 13. tesla-trigger-not-cause composes-with tesla-resonance-magnification
Trigger finds release point; Resonance supplies amplification. Together they describe Tesla's "small input → big effect" engine.

### 14. tesla-trigger-not-cause contrasts-with tesla-resonance-magnification
Trigger identifies *where* (the release point); Resonance identifies *how* (frequency matching). Different questions about weak-input/strong-output.

### 15. tesla-analogy-natural-to-engineered composes-with tesla-trigger-not-cause
Natural phenomena often demonstrate trigger-not-cause; using the analogy method frequently leads to trigger insights.

### 16. tesla-analogy-natural-to-engineered contrasts-with tesla-resonance-magnification
Analogy is macro/inspirational; Resonance is specific physics. Different epistemic registers.

### 17. tesla-chrono-priority contrasts-with tesla-instinct-check
Chronology lets the record adjudicate (no personal judgment); Instinct-Check trusts trained gut over authority. Both deal with dispute but via opposite faculties.

### 18. tesla-chrono-priority contrasts-with tesla-trigger-not-cause
Chronology is about evidence/timeline; Trigger-Not-Cause is about mechanism/energy release. Different problem domains.

### 19. tesla-dematerializing-ideal composes-with tesla-mental-prototype
Ideal governs conduct/direction; Mental Prototype builds specific artifacts. Ideal + prototype = coherent project.

### 20. tesla-dematerializing-ideal contrasts-with tesla-observation-anti-ignorance
Ideal is organizational (aligns team); Observation is perceptual (instruments the individual). Different scopes.

### 21. tesla-self-control-training depends-on tesla-observe-inner-outer
Self-control requires first being able to observe the self-loop; training requires instrumenting it.

### 22. tesla-recovery-channel-switch contrasts-with tesla-mental-prototype
Recovery is for mental fatigue; Mental Prototype is for fresh construction. Different psychological conditions.

## Per-skill roll-up

| skill | depends_on | contrasts_with | composes_with | net degree |
|---|---|---|---|---|
| tesla-mental-prototype | theory-before-experiment | avoid-premature-concretization, never-build-crude, recovery-channel-switch | dematerializing-ideal | 5 |
| tesla-theory-before-experiment | — | — | avoid-premature-concretization | 1+from-dep |
| tesla-avoid-premature-concretization | — | mental-prototype, never-build-crude, theory-before-experiment | — | 3+from-dep |
| tesla-never-build-crude | — | mental-prototype, avoid-premature-concretization | — | 2 |
| tesla-instinct-check | observation-anti-ignorance | mental-prototype, automaton-externalization, chrono-priority | — | 4 |
| tesla-observation-anti-ignorance | — | dematerializing-ideal | observe-inner-outer | 2+from-dep |
| tesla-observe-inner-outer | — | self-control-training, observation-anti-ignorance | automaton-externalization | 3+from-dep |
| tesla-automaton-externalization | observe-inner-outer | instinct-check | — | 2+from-dep |
| tesla-recovery-channel-switch | — | mental-prototype, self-control-training | — | 2 |
| tesla-self-control-training | observe-inner-outer | observe-inner-outer, recovery-channel-switch | — | 3 |
| tesla-trigger-not-cause | — | resonance-magnification, analogy-natural-to-engineered, chrono-priority | resonance-magnification, analogy-natural-to-engineered | 5 |
| tesla-resonance-magnification | — | trigger-not-cause, analogy-natural-to-engineered | trigger-not-cause | 3 |
| tesla-analogy-natural-to-engineered | — | resonance-magnification | trigger-not-cause | 2 |
| tesla-chrono-priority | — | instinct-check, trigger-not-cause | — | 2 |
| tesla-dematerializing-ideal | — | observation-anti-ignorance | mental-prototype | 2 |

Average degree: ~3; within the 8-15 → 22 target recommended range.

## Recommended Study Order

Based on dependency reversal:

1. **tesla-theory-before-experiment** (foundation; no internal deps)
2. **tesla-observation-anti-ignorance** (foundation; only depends on outer-chain skill used as composable method)
3. **tesla-observe-inner-outer** (specific method of #2)
4. **tesla-self-control-training** (depends on #3; behavioral complement)
5. **tesla-mental-prototype** (depends on #1)
6. **tesla-avoid-premature-concretization** (contrasts with #5)
7. **tesla-never-build-crude** (slogan of #6)
8. **tesla-instinct-check** (depends on #2; contrasts with #5)
9. **tesla-automaton-externalization** (depends on #3; contrasts with #8)
10. **tesla-recovery-channel-switch** (contrasts with #5 and #4)
11. **tesla-analogy-natural-to-engineered** (composes with #13)
12. **tesla-resonance-magnification** (composes with #13)
13. **tesla-trigger-not-cause** (composes with #12 and #11)
14. **tesla-chrono-priority** (contrasts with #8 and #13)
15. **tesla-dematerializing-ideal** (composes with #5)
