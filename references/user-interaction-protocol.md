# User Interaction & Confirmation Protocol

> This document defines **when and how** the inspection system pauses to interact with the user. Not every finding requires human input — this protocol defines the rules for when to ask, what to ask, and how to confirm.

---

## Core Principle

> **The system suggests, the human decides.** The inspection engine can find issues and propose fixes, but irreversible or high-impact actions always require explicit human confirmation.

---

## Interaction Trigger Conditions

The scanner must pause and ask the user when **ANY** of the following conditions are met:

### Tier 1: Always Ask (Must Confirm Before Proceeding)

These are high-stakes actions that cannot be undone:

| Action Type | Example | Why Ask |
|------------|---------|---------|
| **Data deletion** | Deleting records, dropping tables, removing user data | Irreversible |
| **Permission changes** | Changing access controls, role assignments | Security impact |
| **Code modification** | Editing source files, changing business logic | Can introduce bugs |
| **Configuration changes** | Modifying environment variables, secrets, API endpoints | Can break deployments |
| **External calls** | Sending emails, posting to APIs, triggering webhooks | Can't be recalled |
| **Resource destruction** | Deleting infrastructure, dropping databases | Irreversible and expensive |
| **Breaking changes** | Deleting APIs, removing features, changing contracts | Affects consumers |
| **Dependency changes** | Adding/removing packages that affect build | Can break reproducibility |

### Tier 2: Ask If Confidence Is Low

When the scanner has low confidence, ask before acting:

| Condition | Example | What to Ask |
|----------|---------|-------------|
| **Ambiguous finding** | "This *might* be a security issue depending on context" | "Is this actually a problem in your context?" |
| **Missing information** | Can't determine if data is production or test | "Is this production data?" |
| **Conflict between perspectives** | Security says encrypt, Performance says don't (too slow) | "Which takes priority for this project?" |
| **Unknown project context** | Tool has a naming convention that looks like a violation | "Is this intentional?" |
| **High false positive risk** | LLM-generated finding without clear evidence | "Does this finding seem accurate?" |

### Tier 3: Inform But Don't Block

These are low-stakes — inform the user but don't wait for confirmation:

| Action | Example | Behavior |
|--------|---------|----------|
| **Read-only analysis** | Scanning code, checking coverage | Report in output |
| **Suggestions** | "Consider adding a README section" | Add to recommendations |
| **Trend notifications** | "Test coverage dropped 5% this month" | Include in report |
| **Minor warnings** | "This function is 80 lines — consider splitting" | Flag in output |

---

## Confirmation Request Format

When asking the user, use this structured format:

```
┌─────────────────────────────────────────────────────────────┐
│  🤔 需要确认 / Confirmation Required                        │
├─────────────────────────────────────────────────────────────┤
│  视角: [Perspective Name]                                  │
│  发现: [Finding description]                               │
│  证据: [Evidence — code snippet, metric, etc.]            │
│  影响: [Impact — what could go wrong]                      │
│  建议: [Proposed fix or action]                           │
├─────────────────────────────────────────────────────────────┤
│  操作选项:                                                 │
│  [1] 确认执行 (Execute)     — 直接执行这个改动            │
│  [2] 修改后执行 (Modify)    — 我想修改一下建议            │
│  [3] 跳过此问题 (Skip)      — 这个可以忽略                │
│  [4] 永久忽略 (Ignore All)  — 以后不再提示此类问题        │
│  [5] 只问这一次 (Ask Once)  — 这次问完, 后续自行处理    │
└─────────────────────────────────────────────────────────────┘
```

### Quick Reply Options

For mobile users who prefer short replies:

```
回复数字即可:
1 = 执行
2 = 修改后执行
3 = 跳过
4 = 永久忽略
5 = 这次问, 后续自动
```

---

## Confirmation Decision States

Every finding must transition through one of these states:

```
PENDING → CONFIRMED → EXECUTED
       → MODIFIED → EXECUTED
       → SKIPPED
       → IGNORED (permanent or session-only)
       → ESCALATED (can't resolve, needs human)
```

### State Definitions

| State | Meaning | Next State |
|-------|---------|-----------|
| `PENDING` | Finding detected, waiting for user input | Any below |
| `CONFIRMED` | User approved the finding and suggested action | `EXECUTED` |
| `MODIFIED` | User approved but wants to change the fix | `EXECUTED` |
| `SKIPPED` | User said skip this instance | (terminal) |
| `IGNORED` | User said ignore (permanent or for this session) | (terminal) |
| `ESCALATED` | Finding can't be resolved automatically | (requires human intervention) |

---

## Learning from User Decisions

The system should remember user decisions to avoid asking the same question repeatedly:

### Decision Storage Schema

```json
{
  "finding_pattern": "CMD_INJECTION_003",
  "description": "Shell command constructed from user input",
  "project": "owner/repo",
  "decisions": [
    {
      "timestamp": "2026-04-11T12:15:00+08:00",
      "decision": "CONFIRMED",
      "user": "tseng",
      "notes": "Intentionally using user input in maintenance script"
    }
  ]
}
```

### Decision Replay Rules

| Pattern | Behavior |
|---------|----------|
| Same finding, same project | Skip asking, apply previous decision |
| Same finding, different project | Ask again (context may differ) |
| User chose "Ignore All" | Apply to all future instances |
| User chose "Ask Once" | Apply to this instance only, ask again next time |
| Decision > 6 months old | Ask again (context may have changed) |

---

## Interactive Workflow Examples

### Example 1: Code Modification Request

```
🤖 Auto-Evolve Scanner

发现代码问题:
  文件: src/auth.py
  问题: 硬编码密码在源代码中 (line 42)
  证据: password = "admin123"
  严重性: Critical
  建议: 将密码移至环境变量

┌─────────────────────────────────────────┐
│  确认操作:                                │
│  [1] 直接修复 — 把密码改为环境变量读取    │
│  [2] 我来手动修复 — 稍后通知我            │
│  [3] 忽略这个问题                        │
└─────────────────────────────────────────┘
```

### Example 2: Ambiguous Finding (Low Confidence)

```
🤖 Auto-Evolve Scanner

⚠️  低置信度发现 (需要确认):
  视角: Performance
  发现: 这个查询可能需要索引
  证据: SELECT * FROM orders WHERE user_id = ? AND status = ? 
        (orders 表有 10M 行,  无索引)
  置信度: 60%
  建议: 添加复合索引 (user_id, status)

┌─────────────────────────────────────────┐
│  确认:                                   │
│  [1] 同意, 添加索引                      │
│  [2] 这是生产库, 稍后手动处理             │
│  [3] 这个查询不重要, 忽略                │
└─────────────────────────────────────────┘
```

### Example 3: Breaking Change Warning

```
🤖 Auto-Evolve Scanner

🚨 重大变更警告:
  视角: Compatibility
  发现: 计划删除 API v1 端点
  影响: 已有 3 个消费者依赖此端点
  消费者: mobile-app, web-frontend, partner-api
  建议: 保持 v1 端点, 标记为 deprecated

┌─────────────────────────────────────────┐
│  确认:                                   │
│  [1] 立即删除 — 消费者已知会迁移         │
│  [2] 标记 deprecated, 保留 90 天         │
│  [3] 保留 — 继续支持直到所有消费者迁移    │
│  [4] 取消 — 不要做此变更                │
└─────────────────────────────────────────┘
```

### Example 4: Batch Confirmation

When there are many similar findings:

```
🤖 Auto-Evolve Scanner

📋 批量确认 (12 个类似问题):

  Security 视角发现 8 处硬编码密码:
  - src/auth.py:42
  - src/admin.py:15
  - src/config.py:28
  ...

┌─────────────────────────────────────────┐
│  [1] 全部修复 — 全部替换为环境变量       │
│  [2] 逐个确认 — 每个单独问              │
│  [3] 跳过全部 — 稍后手动处理            │
│  [4] 查看详情 — 先看具体位置            │
└─────────────────────────────────────────┘
```

---

## Escalation Path

If the user cannot decide or the finding is too complex:

```
User can't decide
    ↓
Escalate to project lead (notify via configured channel)
    ↓
Finding marked ESCALATED, excluded from auto-fix
    ↓
Human resolves manually, decision recorded
    ↓
Future similar findings use human's decision as reference
```

### Escalation Triggers

- User responds "I don't know" or "escalate"
- Same finding escalated 3+ times without resolution
- Finding requires domain expertise the user doesn't have
- Conflict between multiple valid perspectives

---

## Implementation Requirements

### Scanner Interface

All scanners must implement:

```python
class PerspectiveScanner:
    def scan(self, repo_path: Path) -> ScanResult:
        """
        Returns ScanResult with:
        - findings: list of Finding
        - blocking_findings: list of Finding that require user confirmation
        - info_findings: list of Finding that are informational only
        """

    def should_ask(self, finding: Finding) -> bool:
        """Determine if this finding requires user confirmation."""
        return finding.severity in (Severity.CRITICAL, Severity.HIGH) or \
               finding.action in (Action.MODIFY, Action.DELETE, Action.EXTERNAL_CALL)
```

### Confirmation Engine Interface

```python
class ConfirmationEngine:
    def request_confirmation(self, finding: Finding) -> ConfirmationResponse:
        """Present finding to user, return their decision."""

    def replay_decision(self, finding_pattern: str) -> Optional[Decision]:
        """Check if we've seen this before and can auto-apply."""

    def record_decision(self, finding: Finding, decision: Decision):
        """Store decision in learnings for future reference."""
```

### User Notification Preferences

Support multiple notification channels:

```python
# ~/.auto-evolve/config.yaml
notification:
  channels:
    - type: feishu       # Primary: notify via Feishu
      priority: high
    - type: terminal     # Fallback: print to stdout
      priority: low
  defer_nonblocking: true  # Batch non-critical questions
  batch_interval_minutes: 30  # Collect questions for 30 min before asking
```

---

## Summary: Interaction Decision Tree

```
Finding detected
    ↓
Is it a Tier 1 action (deletion/modification/external call)?
    → YES: ALWAYS ASK
    → NO: Continue

Is confidence < threshold (e.g., 70%)?
    → YES: ASK
    → NO: Continue

Does finding match a known pattern with stored decision?
    → YES: Apply stored decision (CONFIRMED/SKIPPED/etc.)
    → NO: ASK

Is it informational only (read-only analysis)?
    → YES: LOG only, don't ask
    → NO: ASK
```
