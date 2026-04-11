# project-standard Roadmap — 自我进化架构标准层补全

## 背景

project-standard 是自我进化闭环的"裁判"——定义19 视角巡检标准。需要补充与 soul-force、auto-evolve、tangseng-brain 的对接协议，让标准层能感知自身更新并反馈给 L5。

---

## 当前能力 vs 架构需求差距

| 功能 | 当前 | 架构需求 | 状态 |
|------|------|----------|------|
| 19 视角标准定义 | ✅ | ✅ | 完成 |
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

---

## 更深层能力补全（v1.2+）

### F. 标准冲突仲裁规则

**目标**：19 个视角对同一问题可能有矛盾要求，需要仲裁

**仲裁优先级**：
```
阻断(P0) > 严重(P1) > 警告(P2) > 提示(P3)
用户体验 P0 > 技术便捷 P0（同等优先级时，用户体验优先）
```

**新增**：`references/arbitration-rules.md` 补充：
- 同优先级冲突时，看哪个视角的 severity 更高
- 特殊情况：user P0 = product P0 时，user 优先

---

### G. 标准废弃机制

**目标**：过时标准占用编号，无法退出

**实现**：
- 废弃标准移入 `references/archived/` 目录
- CHANGELOG 记录：`DEPRECATED: CODE-055 (2026-04-12) 原因：被 CODE-078 替代`
- 保留编号供参考，但标记为 `deprecated: true`

---

### H. 检查项自动化测试脚本

**目标**：每个 check 有配套测试，verify 时自动运行

**实现**：
- `references/check-registry/CODE-xxx_test.py` — 自动化测试
- auto-evolve verify 时运行对应测试
- 输出：`{check_id, pass: bool, evidence: "..."}`

---

### I. 检查项修复成本估算

**目标**：tangseng-brain 按成本排序优化修复顺序

**在 check-registry 中定义**：
```yaml
check_id: CODE-078
title: 移除 console.log
estimated_hours: 0.5    # 修复预估时间
complexity: low          # low / medium / high
```

---

### J. 19 视角交叉引用

**目标**：同一问题被多个视角检查时，避免重复

**实现**：
- 当检查项涉及跨视角时，注明关联 check_id
- 例：`CODE-045 (API 版本规范)` → 关联 `PROD-012 (API 兼容性)`

**19 视角完整列表**：
| 类别 | 视角 |
|------|------|
| **必需（5）** | user, product, tech, security, testing |
| **类型必选（10）** | observability, reliability, integration, performance, cost_efficiency, compatibility, documentation, i18n, accessibility, business_compliance |
| **可选（3）** | market_influence, business_sustainability, industry_vertical |
| **额外（1）** | project（项目管理） |

---

## 生态与工具补全（v1.3+）

### K. 标准覆盖率报告

**目标**：工具告诉用户"项目只覆盖了 60% 的 CODE 检查项"

**命令**：`project-standard coverage --repo .`

**输出**：
- 哪些 check 没被调用
- 哪些标准完全没覆盖
- 格式：HTML 报告 + JSON 详细数据

---

### L. 自定义检查项扩展机制

**目标**：用户想增加自己的检查项，不需要 fork 仓库

**实现**：
- 项目本地 `.project-standard/custom-checks/` 目录
- 自动合并到标准检查项
- 不影响上游升级

**目录结构**：
```
.project-standard/
  custom-checks/
    CODE-900_my-custom.yaml
    USER-900_my-custom.yaml
```

---

### M. 检查项版本迁移

**目标**：标准升级后，旧 check ID 变更有据可查

**实现**：
- `references/version-migration.md` 记录 check ID 变更
- 提供迁移脚本：`migrate.py --from v1.0 --to v1.1`

```markdown
## v1.0 → v1.1 迁移

| 旧 ID | 新 ID | 变化 |
|--------|--------|------|
| CODE-030 | CODE-030 | 不变 |
| CODE-031 | DEPRECATED | 被 CODE-078 替代 |
| USER-010 | USER-010 | 不变 |
```

---

### N. 扫描历史对比工具

**目标**：知道这次扫描比上次好了还是坏了

**命令**：`project-standard diff --run-id a --run-id b`

**输出**：
- 哪些问题新增
- 哪些已修复
- 哪些退化（之前修好了又出现了）

---

### O. Perspective Scanner 插件契约

**目标**：用户可贡献新的视角 scanner

**实现**：
- `references/scanner-contract.md` 定义标准 scanner 接口
- 新 scanner 实现接口 → 自动被 auto-evolve 加载

**接口定义**：
```python
class PerspectiveScanner(ABC):
    @property
    def name(self) -> str: ...
    @property
    def perspective(self) -> str: ...
    @property
    def severity_mapping(self) -> dict: ...
    
    def scan(self, context: ScanContext) -> ScanResult: ...
```

---

## 边缘功能（v1.4+）

### P. 检查项有效性统计

**目标**：哪个 check 实际发现了最多问题（实践数据）

**命令**：`project-standard stats`

**输出**：
```json
{
  "most_active_checks": [
    {"check_id": "CODE-045", "found_count": 23, "avg_fix_time_hours": 1.5},
    {"check_id": "SEC-012", "found_count": 18, "avg_fix_time_hours": 4.2}
  ]
}
```

---

### Q. 标准搜索 CLI

**目标**：快速找到相关 check

**命令**：`standards find "API error"`

**输出**：
```
CODE-045: API 错误必须返回统一格式 (severity: high, P1)
PROD-012: API 兼容性声明 (severity: medium, P2)
```

---

### R. Check 提案流程

**目标**：如何提交新 check 到 project-standard

**实现**：完善 `CONTRIBUTING.md`

```markdown
## 提交新 Check 流程

1. 在 `references/check-registry/` 创建新 check YAML
2. 在对应 perspective 文档中引用
3. 更新 `VERSION` + `CHANGELOG.md`
4. 提交 PR，标注 `check-proposal` 标签
5. tangseng-brain review 后合并
```

---

## 多租户支持（v1.5+）

### MT-1. per-tenant 版本

**目标**：每个租户有独立的 standards 版本

```
references/
  global/           # 厂商维护，全局共享
    CODE-001.md
    USER-001.md
  tenants/
    {tenant_id}/    # 租户私有覆盖
      CODE-xxx.md   # 覆盖 global 中的同名条款
```

**读取优先级**：租户私有 > Global

---

### MT-2. per-tenant check-registry

**目标**：租户可以禁用某些检查项

```yaml
# tenant_{xxx}/check-overrides.yaml
disabled:
  - CODE-045  # 该租户不需要 API 版本检查
```

---

### MT-3. 行业模板初始化

**目标**：新租户从行业模板创建

```
templates/
  fintech/     # 金融行业标准
  healthcare/  # 医疗行业标准
  ecommerce/  # 电商行业标准
  generic/     # 通用模板
```

```bash
# 初始化时
auto-evolve init --tenant-id "xxx" --template "fintech"
```
