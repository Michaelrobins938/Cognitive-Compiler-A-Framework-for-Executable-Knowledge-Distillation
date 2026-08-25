---
name: tesla-trigger-not-cause
description: |
  Call when user is analyzing a system where a small input produces a disproportionate effect, or when they need to identify leverage points. Detects: "why is this so sensitive?", "where is the leverage point?", "what's causing this amplification?". Do NOT call for linear systems where input scales proportionally with output.
source_book: "Tesla Corpus: My Inventions (1919) + Inventions, Researches & Writings (1894)"
source_chapter: "Part II Ch XXVII (London, 1892); Ch XXVIII (Franklin, St. Louis, 1893)"
tags: ["reasoning","systems-thinking","leverage","analogy"]
related_skills:
  - slug: tesla-resonance-magnification
    relation: composes-with
  - slug: tesla-analogy-natural-to-engineered
    relation: composes-with
  - slug: tesla-resonance-magnification
    relation: contrasts-with
  - slug: tesla-chrono-priority
    relation: contrasts-with
---

# Trigger-Not-Cause Reasoning

## R — 原文 (Reading)

> "The electrical energy involved in the precipitation of the water was inconsiderable, the function of lightning being much like that of a sensitive trigger... If we could produce electric effects of the required quality, this whole planet and the conditions of existence on it could be transformed."
>
> — Nikola Tesla, *My Inventions*, Article V

## I — 方法论骨架 (Interpretation)

Distinguish the trigger (small input that releases a large pre-balanced store) from the energy source (the stored energy). In any system, locate where energy actually resides and whether your intervention operates at the trigger point or the storage point. Small, well-timed inputs can release massive effects if the system is delicately balanced. Tesla calls this "the function of lightning being much like that of a sensitive trigger."

## A1 — 书中的应用 (Past Application)

- **案例 1: Colorado Springs Lightning-Trigger Insight**  
  Problem: Tesla needed to amplify weak natural electrical phenomena to power lighting.  
  Usage: Observed that lightning's electrical energy was minor compared to water already stored in clouds, but acted as a trigger for precipitation mechanisms.  
  Conclusion: The lightning acted as a "trigger" releasing pre-stored atmospheric energy.  
  Result: This insight shaped the design of his magnifying transmitter, aiming to use similar triggers for global-scale wireless power.

- **案例 2: Resonance Amplification of Weak Signals**  
  Problem: Harvesting miniscule high-frequency currents.  
  Usage: Tuned circuits to resonate at natural frequencies, causing tiny inputs to constructively accumulate energy.  
  Result: Achieved high-power outputs from minimal inputs, enabling wireless transmission concepts.

## A2 — 触发场景 (Future Trigger) ★

### 用户会在什么情境下需要这个 skill?
1. Responding to signals that initiate large-scale actions (e.g., market entry cues)  
2. Operating systems where abundant resources are released only at specific frequencies  
3. Configuring sensors to detect boundary-crossing events

### 语言信号 (用户的话里出现这些就应激活)
- "This tiny change could cause massive effects!"
- "Where's the activation point?"
- "Find the weak gateway"

### 与相邻 skill 的区分
- 与 tesla-resonance-magnification: 共振放大需在特定频率下工作, 而触发原理关注的是"普通事物中的隐藏触发点", 常通过观察现象发现, 再构建系统以利用。
- 与 tesla-analogy-natural-to-engineered: 后者是从自然现象找寻设计灵感, 触发原理解决的是"如何从已有现象中设计系统"的实用方案；触发原理关注的是"如何识别并放大预存能量" - 是具体的"触发点-能量储存"机制分析，而非类比迁移。

## E — 可执行步骤 (Execution)

1. **Identify the energy reservoir** - Locate where significant energy or value is pre-stored.
2. **Find the trigger point** - Locate where that stored energy can be released with minimal input.
3. **Design the release mechanism** - Create a system that reliably activates at the trigger point.

## B — 边界 (Boundary) ★

### 不要在以下情况使用此 skill
- 当系统是线性的 (输入规模 = 输出规模)
- 当系统是确定性且没有高频或共振效应的物理场
- 当用户的目标是理解而非干预系统动态

### 作者在书中警告的失败模式
- 错把关联视为因果 (Ce04) — 误认为观察到的因变量是触发器而非效应
- 过度自然化系统 — 忽略系统的预存能量或共振特性

### 作者的盲点 / 时代局限
- 特斯拉的触发模型只考虑确定性系统 — 无法处理概率性或混沌动力学。
- 误将"触发"误认为"原因"，忽略系统的存储结构.

### 容易混淆的邻近方法论
- 类比法 (tesla-analogy-natural-to-engineered) — 类比启发设计, 而触发原理关注"小输入-大结果"的机械机制.
- 共振原理 (tesla-resonance-magnification) — 共振需要频率匹配, 最终仍是放大而非门控.

## 相关 skills

- **composes-with**: `tesla-resonance-magnification` — Trigger 找到释放点；Resonance 提供放大机制。二者共同构成 Tesla "小输入→大输出" 引擎
- **composes-with**: `tesla-analogy-natural-to-engineered` — 自然现象常演示 trigger-not-cause；用类比法时很容易顺势发现 trigger insight
- **contrasts-with**: `tesla-resonance-magnification` — Trigger 关注 *where*（释放点）；Resonance 关注 *how*（频率匹配）。关于弱输入/强输出的不同问题
- **contrasts-with**: `tesla-chrono-priority` — Chronology 关注证据/时间线；Trigger 关注机制/能量释放。不同问题域

---
**验证通过**: V1 ✓ / V2 ✓ / V3 ✓
**测试通过率**: — (pending Stage 4)
**蒸馏时间**: 2026-08-03