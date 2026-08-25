---
name: tesla-instinct-check
description: |
  Call when user faces expert disagreement and must decide whether to trust their trained intuition or defer to authority. Detects: "My gut says X but everyone says Y"; "I feel this is wrong but the expert disagrees"; "I can't explain why but I know this won't work." Do NOT call when user lacks domain experience or when stakes are life-critical (medical, structural, safety).
source_book: "Tesla Corpus: My Inventions (1919)"
source_chapter: "Art. III–V, ll. 4197-4206, 7165-7168"
tags: ["decision","intuition","expert-disagreement","calibration"]
related_skills:
  - slug: tesla-observation-anti-ignorance
    relation: depends-on
  - slug: tesla-mental-prototype
    relation: contrasts-with
  - slug: tesla-automaton-externalization
    relation: contrasts-with
  - slug: tesla-chrono-priority
    relation: contrasts-with
---

# Instinct-Check Protocol

## R — 原文 (Reading)

> "But instinct is something which transcends knowledge. We have, undoubtedly, certain finer fibers that enable us to perceive truths when logical deduction, or any other willful effort of the brain, is futile. For a time I wavered, imprest by the professor's authority, but soon became convinced I was right."
>
> — Nikola Tesla, *My Inventions*, Article III

## I — 方法论骨架 (Interpretation)

When expert authority contradicts your trained intuition: (1) recognize the conflict, (2) allow the "finer fibers" to sustain confidence in your direction, (3) proceed with deliberate action rather than paralysis. Instinct is not a replacement for logic but a complementary faculty that operates where logic fails. Requires explicit calibration through error-feedback loops to distinguish perceptible truths from errors.

## A1 — 书中的应用 (Past Application)

1. **Rotating Field vs. Professor Poeschl**:
   - Problem: Professor Poeschl at Gratz called Tesla's rotating magnetic field "perpetual motion."
   - Method: Tesla trusted his trained intuition over the professor's authority.
   - Result: The principle was experimentally verified and became the foundation of AC power.

2. **Colorado Springs Resonance Insight**:
   - Problem: Conventional engineering said transformers of certain compactness were impossible.
   - Method: Tesla's "finer fibers" perceived the compactness potential despite theoretical limits.
   - Result: Built compact high-frequency transformers enabling wireless transmission.

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要这个 skill?
1. Facing expert disagreement where intuition contradicts established authority
2. Making design decisions without quantitative data but with strong internal conviction
3. Evaluating unconventional approaches that experts dismiss but feel fundamentally right

### 语言信号 (用户的话里出现这些就应激活)
- "My gut says X but the expert says Y"
- "I can't explain why but I know this won't work"
- "I feel this is right even though everyone disagrees"

### 与相邻 skill 的区分
- 与 tesla-observation-anti-ignorance: 后者是训练观察力, 前者是信任训练有感知力的直觉。
- 与 tesla-mental-prototype: Mental Prototype 是构建心智图像; Instinct-Check 是在心智图像已经存在的情况下, 决定信任还是推翻它。

## E — 可执行步骤 (Execution)

1. **Identify the conflict**
   - What is the specific disagreement between your intuition and the expert's assessment?
2. **Assess your calibration**
   - Do you have sufficient domain experience for your instinct to be reliable? (≥3 years deliberate practice)
3. **Design a minimal test**
   - Can you design a small, low-cost experiment to validate the instinct?

## B — 边界 (Boundary) ★

### 不要在以下情况使用此 skill
- When user lacks domain expertise — untrained instinct is unreliable.
- When stakes are life-critical (medical, structural, safety).
- When user is emotionally attached to the outcome (confirmation bias amplifies instinct).

### 作者在书中警告的失败模式
- Tesla's uncalibrated instinct at age 14 led to a failed perpetual-motion machine — a reminder that instinct is unreliable without training.

### 作者的盲点 / 时代局限
- Tesla's instinct was calibrated in electrical/mechanical engineering — does NOT transfer to social, biological, or human systems.

### 容易混淆的邻近方法论
- Pop-psychology "trust your gut" — Tesla's "finer fibers" are trained perceptual capabilities, not mystical feelings.
- Confirmation bias — trusting your instinct when it agrees with what you want to believe is NOT a genuine instinct-check.

## 相关 skills

- **depends-on**: `tesla-observation-anti-ignorance` — 信任直觉前必须有 Observation 的训练作为校准基础
- **contrasts-with**: `tesla-mental-prototype` — Mental Prototype 构建新模型；Instinct-Check 在心智模型已存在时决定是否信任它而非权威
- **contrasts-with**: `tesla-automaton-externalization` — Instinct-Check 信任内在感知；Automaton-Externalization 把观察到的模式建成外部系统
- **contrasts-with**: `tesla-chrono-priority` — Chronology 让公开记录仲裁；Instinct-Check 信任训练有素的直觉而非权威。两者面对争议用相反的能力

---
**验证通过**: V1 ✓ / V2 ✓ / V3 ✓
**测试通过率**: — (pending Stage 4)
**蒸馏时间**: 2026-08-03