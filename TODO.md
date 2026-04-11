# project-standard Roadmap — 自我进化架构标准层补全

## 背景

project-standard 是自我进化闭环的"裁判"——定义四视角巡检标准。需要补充与 soul-force、auto-evolve、tangseng-brain 的对接协议，让标准层能感知自身更新并反馈给 L5。

---

## 当前能力 vs 架构需求差距

| 功能 | 当前 | 架构需求 | 状态 |
|------|------|----------|------|
| 四视角标准定义 | ✅ | ✅ | 完成 |
| 条款只增不改 | ✅ | ✅ | 完成 |
| 项目分类（业务形态 × 技术栈） | ✅ | ✅ | 完成 |
| issue_id 生成规则 | ❌ | ✅ CODE/USER/PROD/PROJ 前缀 | **待实现** |
| 标准版本号 | ❌ | ✅ 每新增条款 +1 | **待实现** |
| 标准变更 Changelog | ❌ | ✅ 新增条款记录 | **待实现** |
| L4→L5 报告协议 | ❌ | ✅ verify 报告含条款来源 | **待实现** |
| 检查项优先级量化 | ❌ | ✅ P0-P3 定义 | **待实现** |
| 标准更新 → soul-force 通知 | ❌ | ✅ 触发 L5 重新读取 | **待实现** |

---

## 待实现功能

### P0 — 层间协议对接

#### A. issue_id 前缀规则

**目标**：L4（auto-evolve）和 L5（soul-force）共用同一套 ID 体系

**规则**：
| 前缀 | 视角 | 范围 |
|------|------|------|
| `CODE-001 ~ CODE-099` | Tech（代码技术） | 代码规范、安全、性能 |
| `USER-001 ~ USER-099` | User（用户体验） | 交互、可用性、反馈 |
| `PROD-001 ~ PROD-099` | Product（产品设计） | 功能完整性、路线图 |
| `PROJ-001 ~ PROJ-099` | Project（项目管理） | 进度、风险、交付 |

**好处**：看到 ID 就知道属于哪个视角，L4 报告和 L5 进化建议可对齐

---

#### B. 标准版本号 + 变更 Changelog

**目标**：记录每次标准更新，soul-force 可感知增量

**实现**：
- `VERSION` 文件：当前版本号（如 `v23`）
- `CHANGELOG.md`：每次新增条款的记录

```markdown
## v23 (2026-04-12)
- CODE-078: 新增 `console.log` 必须在提交前移除
- USER-015: 新增 移动端点击热区最小 44px

## v22 (2026-04-01)
- CODE-077: 新增 API 错误必须返回统一格式
```

**soul-force 读取时对比**：
- 上次读到 v22，这次读到 v23
- 输出："标准新增 2 条，需重新分析影响"

---

#### C. 检查项 → 标准条款反向索引

**目标**：verify 结果可追溯到具体条款

**实现**：每个检查项的来源字段

```yaml
# check-registry 中定义
check_id: CODE-078
title: "移除 console.log"
source_article: "code-standards.md#logging-best-practices"
severity: warning
```

**verify 报告输出**：
```json
{
  "issue_id": "CODE-078",
  "status": "solved",
  "source_article": "code-standards.md#logging-best-practices"
}
```

---

#### D. 检查项优先级量化（P0-P3）

**目标**：tangseng-brain 按优先级下单

**定义**：
| 级别 | 含义 | 处理方式 |
|------|------|----------|
| P0 | 阻断 | 必须修完才能发布，优先处理 |
| P1 | 严重 | 下个版本必须修 |
| P2 | 警告 | 可延迟，但必须跟踪 |
| P3 | 提示 | 可忽略，但必须记录 |

**tangseng-brain 下单顺序**：P0 → P1 → P2 → P3

---

#### E. 标准更新 → soul-force 通知协议

**目标**：标准更新后自动触发 L5 重新读取

**触发方式**：
- 方式1：标准 push 到 GitHub 时，GitHub webhook 触发 soul-force
- 方式2：soul-force 每次 run 时对比 `VERSION` 文件，发现变化则重新分析
- 方式3：写入 `standards-changed.json`，soul-force 读取时感知

**输出**（`~/.soul-force/standards-changed.json`）：
```json
{
  "previous_version": "v22",
  "current_version": "v23",
  "new_articles": ["CODE-078", "USER-015"],
  "changed_articles": [],
  "timestamp": "2026-04-12T01:00:00Z"
}
```

---

## 实现顺序建议

```
Step 1: issue_id 前缀规则（A）     ← 最基础，L4/L5 共用 ID
Step 2: VERSION 文件 + CHANGELOG（B）← 标准版本化
Step 3: 检查项 source_article（C）  ← verify 报告可追溯
Step 4: P0-P3 优先级定义（D）      ← tangseng-brain 下单依据
Step 5: standards-changed.json（E） ← 标准更新通知协议
```

---

## 参考架构

```
L4 auto-evolve verify
    ↓ 输出含 issue_id（CODE/USER/PROD/PROJ 前缀）
    ↓ 输出含 source_article（条款来源）
L5 soul-force
    ↓ 读取 verify 报告
    ↓ 对比 VERSION 文件，感知标准变化
    ↓ 关联 issue_id → 标准条款
    ↓ 决定是否向 L6 写进化建议
L6 qujin-editor
    ↓ 读取进化建议
    ↓ 决定是否修订 project-standard
    ↓ 新增条款 → VERSION +1
    ↓ standards-changed.json 更新
    ↓ 触发 soul-force 重新读取
```
