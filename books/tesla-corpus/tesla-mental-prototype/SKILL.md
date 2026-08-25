---
name: tesla-mental-prototype
description: |
  Call when user is starting a complex creative/engineering/design project and risks rushing to build too early. Detects trigger phrases: "how do I build," "let me just try it," "I have an idea for," "I'll prototype quickly." Do NOT call for simple tasks with low novelty or when the physical system is too complex to mentally simulate (aerospace, medical devices without simulation tools). Key trigger: user says they want to "build something" without theory grounding.
source_book: "Tesla Corpus: My Inventions (1919) + Inventions, Researches & Writings (1894)"
source_chapter: "My Inventions Art. IV, ll. 827-857; Art. VI, ll. 948-961"
tags: [design, engineering, visualization, theory-before-experiment]
related_skills:
  - slug: tesla-theory-before-experiment
    relation: depends-on
  - slug: tesla-avoid-premature-concretization
    relation: contrasts-with
  - slug: tesla-never-build-crude
    relation: contrasts-with
  - slug: tesla-recovery-channel-switch
    relation: contrasts-with
  - slug: tesla-dematerializing-ideal
    relation: composes-with
---

# Mental Prototype Before Hands

## R — 原文 (Reading)

> "My method is different. I do not rush into actual work. When I get an idea I start at once building it up in my imagination. I change the construction, make improvements and operate the device in my mind. It is absolutely immaterial to me whether I run my turbine in thought or test it in my shop. I even note if it is out of balance… Invariably my device works as I conceived that it should, and the experiment comes out exactly as I planned it. In twenty years there has not been a single exception."
>
> — Nikola Tesla, *My Inventions*, Article IV

## I — 方法论骨架 (Interpretation)

Before any physical construction, fully construct the invention in your mind's eye. Iterate the mental model: change the design, add improvements, and mentally "operate" it through all modes. Note potential flaws (e.g., imbalance, binding, noise). Only when the mental prototype is complete and fault-free do you begin building. Tesla claims 20 years with zero exceptions because the fully-realized mental model is experimentally interchangeable with the physical device.

The key insight: the mental simulation must be **complete and operational** — not a sketch, not an outline. You must be able to "run" it in all its modes, observe failure conditions, and refine it until no fault remains.

## A1 — 书中的应用 (Past Application)

### 案例 1: The Rotating-Field Motor Vision
- **问题**: Tesla needed a new type of electric motor that didn't rely on commutators.
- **方法论的使用**: Rather than building prototypes, he visualized rotating magnetic fields in his mind, operating them through different configurations.
- **结论**: He saw the principle working in mental space before ever constructing it physically.
- **结果**: Validated experimentally at Niagara Falls (1895), proving the mental prototype's accuracy.

### 案例 2: Telautomatic Boat
- **问题**: Tesla wanted to build a remotely-controlled boat that could operate autonomously.
- **方法论的使用**: He constructed the entire boat's operation — steering, propulsion, signal recognition — mentally before demonstrating it in 1898.
- **结论**: The mental prototype was "finished" before physical construction.
- **结果**: Successful public demonstration at Madison Square Garden, shocking the audience.

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要这个 skill?
1. Starting a complex engineering, design, or architecture project where early failure is costly.
2. Feeling pressure to "show something" early in a project timeline.
3. Working in a domain where physical prototyping cycles are expensive or slow.
4. When the governing principles are stable and predictable (mathematical/physical systems).

### 语言信号 (用户的话里出现这些就应激活)
- "How do I build/build this?"
- "I have an idea for..."
- "Let me just try it quickly."
- "I need a prototype fast."
- "I'll get something working first."

### 与相邻 skill 的区分
- 与 tesla-avoid-premature-concretization: Mental Prototype is the **positive discipline** (what to do); Avoid Premature is the **negative discipline** (what not to do). Both must be applied together, but Mental Prototype is the constructive core.
- 与 tesla-theory-before-experiment: Theory-Before applies to **scientific inquiry** (understand domain laws first); Mental Prototype applies to **constructive work** (visualize the specific artifact first).

## E — 可执行步骤 (Execution)

1. **Capture the core principle** (≤5 minutes)
   - Write down: What problem does this solve? What are the governing constraints?
   - 完成标准: Problem statement + 3 key constraints documented
   - 判停条件: If you feel urge to draw/prototype → continue mental construction

2. **Construct the mental model iteratively** (variable time)
   - Close eyes. Visualize the artifact in full operation. Walk through all input-output paths.
   - Test edge cases: What happens at max load, zero input, failure states?
   - 完成标准: Can walk through 3 failure modes without ambiguity
   - 判停条件: If you catch yourself wanting to "sketch it out" → return to mental construction

3. **Document the completed prototype + proceed**
   - Write a 1-page specification: dimensions, materials, operation sequence, failure modes.
   - Only after documentation is complete: build physical prototype.
   - 完成标准: Specification + mental operation verified through all modes

## B — 边界 (Boundary) ★

### 不要在以下情况使用此 skill
- When the system involves chaotic or unpredictable dynamics (e.g., human behavior, ecosystem interventions).
- When you lack sufficient domain knowledge to accurately simulate (e.g., quantum devices, novel materials).
- When prototype feedback is the primary learning mechanism (e.g., UX research, user behavior studies).
- When time pressure forces delivery over perfection and learning from a rough prototype > perfect mental model.

### 作者在书中警告的失败模式
- Over-reliance on introspection without external validation (Ce05) — "twenty years no exception" is a self-reported claim with no independent verification.
- Overconfidence in instinct without calibration (Ce02) — Tesla's childhood vacuum perpetual-motion error shows instinct can err.
- Mistaking subjective certainty for objective truth (Ce01) — high certainty in the mental model may reflect stimulus-strength, not truth.

### 作者的盲点 / 时代局限
- Tesla's method requires extraordinary visual-spatial memory (eidetic imagery), which he reports as nearly universal while it's actually rare. He does not acknowledge the neurotype dependency.
- His "twenty years, no exception" claim is a single-observer anecdote — not generalizable to others without extensive calibration practice.
- The method assumes deterministic systems; it is not suited to probabilistic or learning-based domains.

### 容易混淆的邻近方法论
- "Fake it till you make it" visioning — Tesla's method is systematic simulation, not optimistic imagining.
- "Design documents" or "specs" as a bureaucratic artifact — Tesla's mental model is operational, not just descriptive.

## 相关 skills

- **depends-on**: `tesla-theory-before-experiment` — 先理解 governing principle 才能在心智里画出可运行的原型
- **contrasts-with**: `tesla-avoid-premature-concretization` — Mental Prototype 是"该做什么"正面训令；Avoid Premature 是"别做什么"负面约束。两者须并用
- **contrasts-with**: `tesla-never-build-crude` — Mental Prototype 是建设性替代；Never Build Crude 是绝对警告
- **contrasts-with**: `tesla-recovery-channel-switch` — Mental Prototype 用于清醒构建；Recovery Channel-Switch 用于心智耗尽时的恢复
- **composes-with**: `tesla-dematerializing-ideal` — Ideal 确立方向；Mental Prototype 构建具体 artifact；二者结合 = 协调一致的项目

---
**验证通过**: V1 ✓ / V2 ✓ / V3 ✓
**测试通过率**: — (pending Stage 4)
**蒸馏时间**: 2026-08-03
