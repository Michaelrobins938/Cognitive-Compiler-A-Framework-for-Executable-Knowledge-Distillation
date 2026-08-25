# Tesla Corpus — Skill Index

> 本书由 cangjie-skill 蒸馏, 共产出 **15** 个 skills。
> 处理时间: 2026-08-03

## 关于这本书

- **作者**: Nikola Tesla (with T.C. Martin as editor for the 1894 compilation)
- **出版年**: 1894 + 1919 corpus (autobiography in *Electric Experimenter* + earlier *Inventions, Researches and Writings*)
- **一句话主旨**: 一种以**心智优先**为内核的发明方法论 — 先在头脑里完整运行装置, 然后用触发点释放自然界已有的能量, 通过严格自律把这套方法稳定输出
- **整书理解**: 见 [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md)
- **精华长文** (不读全书看这篇): [DIGEST.md](./DIGEST.md) — *pending Stage 5*
- **术语词典**: [GLOSSARY.md](./GLOSSARY.md)
- **关系网络全图**: [RELATION_GRAPH.md](./RELATION_GRAPH.md)

---

## Skill 列表 (按主题分组)

### A. 设计 / 构造性方法论 (5)

| skill | 一句话描述 |
|---|---|
| [`tesla-mental-prototype`](./tesla-mental-prototype/SKILL.md) | 物理构建前在心智里完整运行装置 — Tesla 的核心建设技术 |
| [`tesla-avoid-premature-concretization`](./tesla-avoid-premature-concretization/SKILL.md) | 早动手会破坏对 governing principle 的专注 — 负面约束 |
| [`tesla-never-build-crude`](./tesla-never-build-crude/SKILL.md) | "在心智完成前绝对不许粗制滥造" 的口号化版本 |
| [`tesla-theory-before-experiment`](./tesla-theory-before-experiment/SKILL.md) | 实验是验证而非发现 — 在物理动手前完成理论框架 |
| [`tesla-dematerializing-ideal`](./tesla-dematerializing-ideal/SKILL.md) | 用一个不可确保完成的理想凝聚团队 / 统一方向 |

### B. 能量 / 系统思维 (4)

| skill | 一句话描述 |
|---|---|
| [`tesla-trigger-not-cause`](./tesla-trigger-not-cause/SKILL.md) | 找"释放点"而非"增加输入" — 弱信号触发强输出的机制 |
| [`tesla-resonance-magnification`](./tesla-resonance-magnification/SKILL.md) | 通过频率匹配实现微小输入→非线性放大 |
| [`tesla-analogy-natural-to-engineered`](./tesla-analogy-natural-to-engineered/SKILL.md) | 把自然现象当作已验证的原型迁移到工程系统 |
| [`tesla-chrono-priority`](./tesla-chrono-priority/SKILL.md) | 发明优先权争议 — 用发表时间线仲裁而非权威 |

### C. 自我观照 / 决策 (6)

| skill | 一句话描述 |
|---|---|
| [`tesla-observation-anti-ignorance`](./tesla-observation-anti-ignorance/SKILL.md) | "观察缺乏是一种无知" — 把观察训练视为抗无知的纪律 |
| [`tesla-observe-inner-outer`](./tesla-observe-inner-outer/SKILL.md) | 追踪内外刺激→反应链条的具体训练方法 |
| [`tesla-instinct-check`](./tesla-instinct-check/SKILL.md) | 当权威反对训练有素的直觉时的决策协议 |
| [`tesla-self-control-training`](./tesla-self-control-training/SKILL.md) | 把意志训练成可习得能力的渐进方法 |
| [`tesla-recovery-channel-switch`](./tesla-recovery-channel-switch/SKILL.md) | 心智耗尽时切换到不同问题而非休息 |
| [`tesla-automaton-externalization`](./tesla-automaton-externalization/SKILL.md) | 把观察到的自我认知模式建成外部系统 |

---

## 引用图

```mermaid
graph LR
    %% depends-on (solid arrow)
    tesla-theory-before-experiment -->|depends-on| tesla-mental-prototype
    tesla-observation-anti-ignorance -->|depends-on| tesla-instinct-check
    tesla-observe-inner-outer -->|depends-on| tesla-automaton-externalization
    tesla-observe-inner-outer -->|depends-on| tesla-self-control-training

    %% contrasts-with (dashed)
    tesla-mental-prototype -.->|contrasts-with| tesla-avoid-premature-concretization
    tesla-mental-prototype -.->|contrasts-with| tesla-never-build-crude
    tesla-mental-prototype -.->|contrasts-with| tesla-recovery-channel-switch
    tesla-mental-prototype -.->|contrasts-with| tesla-instinct-check
    tesla-mental-prototype -.->|contrasts-with| tesla-theory-before-experiment
    tesla-avoid-premature-concretization -.->|contrasts-with| tesla-never-build-crude
    tesla-instinct-check -.->|contrasts-with| tesla-automaton-externalization
    tesla-instinct-check -.->|contrasts-with| tesla-chrono-priority
    tesla-observe-inner-outer -.->|contrasts-with| tesla-self-control-training
    tesla-recovery-channel-switch -.->|contrasts-with| tesla-self-control-training
    tesla-observation-anti-ignorance -.->|contrasts-with| tesla-dematerializing-ideal
    tesla-trigger-not-cause -.->|contrasts-with| tesla-resonance-magnification
    tesla-trigger-not-cause -.->|contrasts-with| tesla-chrono-priority
    tesla-analogy-natural-to-engineered -.->|contrasts-with| tesla-resonance-magnification

    %% composes-with (thick)
    tesla-mental-prototype ==>|composes-with| tesla-dematerializing-ideal
    tesla-theory-before-experiment ==>|composes-with| tesla-avoid-premature-concretization
    tesla-observation-anti-ignorance ==>|composes-with| tesla-observe-inner-outer
    tesla-observation-anti-ignorance ==>|composes-with| tesla-self-control-training
    tesla-observe-inner-outer ==>|composes-with| tesla-automaton-externalization
    tesla-trigger-not-cause ==>|composes-with| tesla-resonance-magnification
    tesla-trigger-not-cause ==>|composes-with| tesla-analogy-natural-to-engineered
```

图例:
- `-->` depends-on (要先用 B 才能用 A)
- `-.->` contrasts-with (A 和 B 是同一问题域的可选方案)
- `===>` composes-with (A 和 B 经常配合使用)

---

## 推荐学习顺序

按依赖图的叶子节点逆推：

| 顺序 | skill | 理由 |
|---|---|---|
| 1 | `tesla-theory-before-experiment` | 基础纪律 — 没有 internal deps |
| 2 | `tesla-observation-anti-ignorance` | 基础框架 — 所有观察训练的总纲 |
| 3 | `tesla-observe-inner-outer` | 具体 method of #2 |
| 4 | `tesla-self-control-training` | 依赖 #3 — 行为层面的自我治理 |
| 5 | `tesla-mental-prototype` | 依赖 #1 |
| 6 | `tesla-avoid-premature-concretization` | #5 的负面约束 |
| 7 | `tesla-never-build-crude` | #6 的口号化版本 |
| 8 | `tesla-instinct-check` | 依赖 #2 |
| 9 | `tesla-automaton-externalization` | 依赖 #3 |
| 10 | `tesla-recovery-channel-switch` | 与 #5、#4 形成 contrast |
| 11 | `tesla-analogy-natural-to-engineered` | 与 #13 配合 |
| 12 | `tesla-resonance-magnification` | 与 #13 配合 |
| 13 | `tesla-trigger-not-cause` | 与 #11、#12 配合 |
| 14 | `tesla-chrono-priority` | 在 #8、#13 形成 contrast 后理解最深 |
| 15 | `tesla-dematerializing-ideal` | 与 #5 配合, 顶层组织原则 — 放最后 |

---

## 安装使用

本目录是构建产物, 宿主不会从这里加载 skill。要让 agent 真正调用, 把 skill 目录复制到宿主的 skills 目录：

```bash
# 安装全部 15 个:
for s in /home/forsythe/.config/opencode/skills/cangjie-skill/books/tesla-corpus/tesla-*/; do
  cp -r "$s" ~/.config/opencode/skills/
done

# 或单个:
cp -r tesla-mental-prototype ~/.config/opencode/skills/
```

---

## 接入 darwin-skill

所有 skill 均带有 `test-prompts.json` (darwin-skill 兼容格式), 可直接接入自动进化:

```
darwin evolve books/tesla-corpus/
```

---

## 审计轨迹

- 候选单元池: [candidates/](./candidates/) — Stage 1 outputs *(placeholder; Stage 1 was reduced to inline extraction)*
- 被淘汰的候选 (含原因): [rejected/](./rejected/) + [verified.md §Rejected](./verified.md)
- BOOK_OVERVIEW: [BOOK_OVERVIEW.md](./BOOK_OVERVIEW.md)
- 三重验证结果: [verified.md](./verified.md)
- 关系图谱: [RELATION_GRAPH.md](./RELATION_GRAPH.md)

---

## 各 skill 测试状态

| skill | test-prompts.json | test-results.md |
|---|---|---|
| 所有 15 | ✅ 已生成 | ⏳ pending Stage 4 |
