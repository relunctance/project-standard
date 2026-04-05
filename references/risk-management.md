# Risk Management Standards

> **Two thinking modes**: traditional risk assessment asks "what could go wrong?" — Pre-mortem asks "assume it already failed, why?"

Research shows Pre-mortem finds 30% more problems than traditional risk assessment.

---

## Pre-mortem Method (Recommended for Major Releases)

### Why Pre-mortem > Traditional Risk Assessment

| Approach | Question | Bias |
|----------|---------|------|
| Traditional | "What might go wrong?" | Optimism filter |
| **Pre-mortem** | "Assume it already failed — why?" | Liberates honest analysis |

### 6-Step Process

1. **Set the scene**: "It's [date], the project has completely failed"
2. **Brainstorm**: List 10+ reasons why (no filtering)
3. **Categorize**: People / Process / Technology / External
4. **Rate**: Probability × Impact (H/M/L)
5. **Prevent**: Top 3 failure causes → specific prevention actions
6. **Monitor**: Define early warning signals

### Pre-mortem Output Template

```markdown
PROJECT: [Name]
FAILURE SCENARIO: "It's [date], [project] has completely failed."

WHY IT FAILED:

👥 PEOPLE: [reason] - P×I: H/H | Prevention: [x] | Warning: [y]
⚙️ PROCESS: [reason] - P×I: M/H | Prevention: [x] | Warning: [y]
💻 TECHNOLOGY: [reason] - P×I: L/H | Prevention: [x] | Warning: [y]
🌍 EXTERNAL: [reason] - P×I: M/M | Prevention: [x] | Warning: [y]

TOP 3 PRIORITIES:
1. [Risk] → [Action]
2. [Risk] → [Action]
3. [Risk] → [Action]

WARNING SIGNS TO MONITOR:
□ [Early indicator 1]
□ [Early indicator 2]
```

### Common Failure Categories

| Category | Common Causes |
|----------|--------------|
| 👥 People | Key person leaves, skill gap, misaligned direction |
| ⚙️ Process | Aggressive timeline, scope creep, dependency failures |
| 💻 Technology | Can't scale, integration failures, security breach |
| 🌍 External | Market shift, competitor move, regulatory change |

---

## Traditional Risk Assessment

### Risk Matrix

| | Low Impact | Medium Impact | High Impact |
|---|---|---|---|
| **High Probability** | 🔴 Monitor | 🔴 Mitigate | 🔴 Avoid |
| **Medium Probability** | 🟡 Accept | 🟡 Mitigate | 🔴 Mitigate |
| **Low Probability** | 🟢 Accept | 🟡 Accept | 🟡 Mitigate |

### Risk Response Strategies

- **Avoid**: Eliminate the cause entirely
- **Mitigate**: Reduce probability or impact
- **Transfer**: Insurance, outsourcing, partnerships
- **Accept**: Document and monitor
