---
name: tesla-avoid-premature-concretization
description: |
  Call when user is about to build a physical prototype too early, before the governing principle is clear. Detects: 'let me just build a quick version,' 'I'll iterate as I go.' Do NOT call for simple one-off tasks where prototyping cost is trivial. Key trigger: user says they want to 'prototype first, think later.'
source_book: "Tesla Corpus: My Inventions (1919) + Inventions, Researches & Writings (1894)"
source_chapter: "My Inventions Art. IV, ll. 805-825"
tags: ["design", "discipline", "anti-pattern", "focus"]
related_skills:
  - slug: tesla-mental-prototype
    relation: contrasts-with
  - slug: tesla-never-build-crude
    relation: contrasts-with
  - slug: tesla-theory-before-experiment
    relation: composes-with
---

# Avoid Premature Concretization

## R — 原文 (Reading)

> "The moment one constructs a device to carry into practise a crude idea he finds himself unavoidably engrost with the details and defects of the apparatus. As he goes on improving and reconstructing, his force of concentration diminishes and he loses sight of the great underlying principle. Results may be obtained but always at the sacrifice of quality."
>
> — Nikola Tesla, *My Inventions*, Article IV

## I — 方法论骨架 (Interpretation)

Premature physical construction hijacks attention onto local imperfections — wiring, material flaws, dimensional errors — causing you to lose sight of the governing principle. The solution: delay all physical construction until the mental model is complete and fault-free. This is the negative complement to Mental Prototype Before Hands.

You must build the complete mental model first — not a sketch, not an outline. You must be able to "run" it in all its modes, observe failure conditions, and refine it until no fault remains. Only then do you begin building. The mental model is claimed to be experimentally interchangeable with the physical device.

## A1 — 书中的应用 (Past Application)

### 案例 1: Tesla's Rotating Field Pre-Work
- **问题**: Tesla needed a working AC motor but refused to build early prototypes.
- **方法论的使用**: He spent years visualizing the rotating field in his mind before constructing any physical device.
- **结论**: The mental model was so complete that the first physical prototype worked on the first attempt.
- **结果**: Niagara Falls AC power system validated the approach.

### 案例 2: Childhood Vacuum Engine Error
- **问题**: Young Tesla built a perpetual-motion water pump that failed.
- **方法论的使用**: He later realized he had acted on an incomplete mental image without verifying the principle.
- **结论**: The error taught him to complete the mental model before any construction.
- **结果**: This became the foundational discipline for all his subsequent inventions.

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要这个 skill?
1. You feel pressure to show a working prototype early in a project timeline.
2. Your team wants to 'build something quickly' before the design is settled.
3. You catch yourself sketching hardware before understanding the governing equations.

### 语言信号 (用户的话里出现这些就应激活)
- "Let me just build a quick version first"
- "I'll prototype and iterate"
- "Let me get something working"

### 与相邻 skill 的区分
- 与 tesla-mental-prototype: Avoid Premature is the negative discipline (what NOT to do); Mental Prototype is the positive discipline (what TO do). Both must be applied together.
- 与 tesla-theory-before-experiment: Theory-Before applies to scientific inquiry (understand domain laws first); Avoid Premature applies to constructive work (don't build until mental model complete).

## E — 可执行步骤 (Execution)

当 skill 被激活后, agent 应按以下步骤执行:

1. **Identify the governing principle**
   - 完成标准: Write down the core physical/logical principle. If you can't state it in ≤3 sentences, you don't have a mental prototype yet.
   - 判停条件: 若 you can't articulate the principle, stop and complete the mental model first.

2. **Verify the principle in thought**
   - 完成标准: Walk through 3 failure modes mentally. Can you predict what will happen at each?
   - 判停条件: 若 you can't predict failure modes, return to mental construction.

3. **Document before building**
   - 完成标准: Write a 1-page spec covering operating principle, failure modes, and success criteria.
   - 判停条件: Do not begin physical construction until the spec is complete.

## B — 边界 (Boundary) ★

### 不要在以下情况使用此 skill
- Simple one-off tasks where prototyping cost is trivial (e.g., a garden valve).
- When the system is too complex to mentally simulate (e.g., biological systems, human behavior).
- When prototype feedback is the primary learning mechanism (e.g., UX research).

### 作者在书中警告的失败模式
- Over-reliance without external validation (Ce05) is self-reported, not independently verified.
confidence in instinct without calibration (Ce02 — Tesla's childhood vacuum perpetual-motion on introspection without external validation (Ce05) — 'twenty years no exception' is self-reported, not independently verified.
- Overconfidence in instinct without calibration (Ce02) — Tesla's childhood vacuum perpetual-motion error shows instinct can mislead.

### 作者的盲点 / 时代局限
- Tesla's method requires extraordinary visual-spatial memory, which he reports as universal while it's actually rare.
- The 'twenty years no exception' claim is a single-observer anecdote — not generalizable without extensive calibration practice.

### 容易混淆的邻近方法论
- Iterative design / agile prototyping — Tesla explicitly warns against this. The disciplines are in direct tension.
- Rapid prototyping culture — Tesla's method is anti-rapid-prototype by design.

## 相关 skills

- **contrasts-with**: `tesla-mental-prototype` — Avoid Premature 是负面约束（别做什么）；Mental Prototype 是正面训令（该做什么）。两者须并用
- **contrasts-with**: `tesla-never-build-crude` — Avoid Premature 是结构性框架；Never Build Crude 是口号化警告
- **composes-with**: `tesla-theory-before-experiment` — 真正完成 prototype 需 (a) 理论完备 + (b) 心智模型已构建，二者共同构成"避免过早具象化"的执行面

---
**验证通过**: V1 ✓ / V2 ✓ / V3 ✓
**测试通过率**: — (pending Stage 4)
**蒸馏时间**: 2026-08-03