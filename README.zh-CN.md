# project-standard

**知识库 — 项目巡检标准**

> ⚠️ **本仓库仅包含知识（标准、模式、参考文档）。** 不含任何代码。代码实现在 [auto-evolve](https://github.com/relunctance/auto-evolve)。

---

**十九视角项目巡检标准库** — auto-evolve 的评判引擎。

> 任何项目，十九个视角：用户 → 产品 → 项目 → 技术 → 市场影响 → 商业可持续性 → 安全 → 性能 → 测试 → 集成 → 可观测性 → 文档 → 国际化 → 无障碍 → 可靠性 → 成本效率 → 兼容性 → 行业垂直领域 → 商业合规。一套标准，可比较，可追踪。

**版本：** v1.1.0 | **检查项：** 116 项 | **协议：** MIT

**English**: [README.md](README.md)

---

## ✨ 为什么需要 project-standard？

```
"这个项目怎么样？"
  ↓
开发者 A：代码还行吧
开发者 B：功能都实现了
开发者 C：我用的感觉还不错
```

没有统一标准 → 每个人说的不是同一件事。

project-standard 给项目评估提供了**共同语言**——十九视角 + 一致标准 = 可比较、可追踪的巡检结果。

---

## 🎯 核心亮点

### 十九视角巡检框架

不是十九个团队的工作，是同一个人审视项目的十九个角度：

| 视角 | 问自己 | 发现什么 |
|------|--------|---------|
| 👤 **用户** | 用起来顺手吗？ | CLI 设计、错误提示、上手门槛 |
| 📦 **产品** | 说到做到了吗？ | README vs 实际、痛点未解决 |
| 🏗 **项目** | 运作方式健康吗？ | learnings 闭环、巡检节奏 |
| ⚙️ **技术** | 代码健康吗？ | 重复代码、复杂度、依赖 |
| 📊 **市场影响** | 社区活跃度和生态采用？ | Stars、竞品对比、行业趋势 |
| 💼 **商业可持续性** | 能长期活下去吗？ | 资金、治理、维护计划 |
| 🔒 **安全** | 有被攻击的风险吗？ | 注入、XSS、认证、密钥、威胁建模 |
| ⚡ **性能** | 负载下效率如何？ | 延迟预算、内存、数据库效率 |
| 🧪 **测试** | 能防止回归吗？ | 覆盖率、CI、集成测试、测试策略 |
| 🔗 **集成** | 集成方式干净吗？ | 依赖健康度、API 契约 |
| 📡 **可观测性** | 出问题时能诊断吗？ | 日志、指标、链路追踪、告警 |
| 📚 **文档** | 用户和贡献者能上手吗？ | 入门、参考文档、架构 |
| 🌍 **国际化** | 全球用户能用吗？ | 国际化、RTL、文化本地化 |
| ♿ **无障碍** | 残障人士能用吗？ | WCAG、键盘导航、屏幕阅读器 |
| 🔄 **可靠性** | 故障时能优雅降级吗？ | SLA、故障转移、备份、灾备 |
| 💰 **成本效率** | 成本效益如何？ | 计算、存储、AI/ML、CI/CD 费用 |
| 🔀 **兼容性** | 升级会破坏用户吗？ | API 版本管理、向后/向前兼容 |
| 🏢 **行业垂直领域** | 满足行业监管要求吗？ | HIPAA/PCI-DSS/FERPA/FedRAMP/IEC 62443 |
| ⚖️ **商业合规** | 合法合规吗？ | 许可证合规、数据隐私、知识产权 |

### 三层视角分类

| 层级 | 视角 | 行为 |
|------|------|------|
| **必选（Required）** | 用户、产品、项目、技术、安全、测试 | 始终启用，不可禁用 |
| **类型必选（Type-Required）** | 性能、集成、可观测性、文档、国际化、无障碍、可靠性、成本效率、兼容性、商业合规 | 根据项目类型启用 |
| **可选（Optional）** | 市场影响、商业可持续性、行业垂直领域 | 默认关闭，按需启用 |

### Quick Scan vs Full Scan

| 模式 | 扫描范围 | 适用场景 |
|------|---------|---------|
| **Quick（快速）** | 必选 + 类型必选视角 | 日常 CI、快速反馈 |
| **Full（完整）** | 全部 19 个视角 | 发布巡检、全面评审 |

### 两级项目分类

```
Level 1: 业务形态（决定启用哪些视角）
  ├── 前端应用  →  Web / 移动 App / 桌面 App / 小程序 / 插件
  ├── 后端服务  →  REST API / 微服务 / CLI / DevOps / 中间件
  ├── 智能体    →  Skill / Agent / ML Pipeline / AI 服务
  ├── 基础设施  →  IoT / 区块链合约 / 数据管道
  ├── 内容与文档 →  SSG 文档站 / API 文档 / 静态博客
  └── 通用项目

Level 2: 技术栈（决定具体检查项）
  Python / JavaScript-TS / Go / Rust / Java / PHP / Solidity / ...
```

---

## 📂 完整的 Reference Docs

```
references/
├── user/                                 ← 用户体验检查清单（9 项）
├── product-requirements.md               ← 产品承诺 vs 现实
├── project-inspection.md                 ← 项目运作健康度检查
├── project-types.md                      ← 分类体系 + 权重 + 扫描模式
├── tech/                                 ← 代码质量检查清单
├── market-influence/                     ← 社区活跃度 + 竞品态势
├── business-sustainability/             ← 资金 + 治理 + 长期维护
├── security/                             ← 安全审计 + 威胁建模（27 项）
├── performance/                          ← 性能预算 + 效率（18 项）
├── testing/                             ← 测试覆盖 + CI 矩阵（17 项）
├── integration/                         ← 依赖健康度 + API 契约
├── observability/                       ← 日志 + 指标 + 链路追踪 + 告警
├── documentation/                       ← 入门 + 参考文档 + 架构
├── i18n/                               ← 国际化 + RTL + 内容本地化
├── accessibility/                       ← WCAG + 键盘导航 + 屏幕阅读器
├── reliability/                         ← SLA + 故障转移 + 备份 + 灾备
├── cost-efficiency/                     ← 计算 + 存储 + AI/ML + CI/CD 费用
├── compatibility/                       ← API 版本管理 + 兼容性
├── industry-vertical/                   ← 医疗/金融/教育/政府/IoT（45 项）
├── business-compliance/                 ← 许可证合规 + 数据隐私 + IP + 监管
│
├── scoring-algorithm.md                  ← 统一评分算法
├── arbitration-rules.md                  ← 视角边界 + 冲突仲裁
├── perspective-dependencies.md           ← Scanner 执行顺序 + 数据流
├── version-migration.md                 ← 版本演进 + 破坏性变更策略
├── user-interaction-protocol.md         ← Tier 1-3 确认流程
├── perspective-config-schema.md          ← perspective-config.yaml 完整 schema
├── perspective-config.example.yaml       ← 注解配置示例
├── project-types-examples/              ← 按类型配置模板
│   ├── ai-agent.example.yaml
│   ├── backend.example.yaml
│   └── frontend.example.yaml
├── check-registry/                      ← 全部 116 个检查项 ID（权威来源）
├── fix-action-registry/                 ← 标准化修复动作词汇表
├── scanner-contract/                    ← Scanner 接口规范
├── report-generator/                    ← 报告格式规范
├── scan-history/                        ← 存储格式 + 趋势定义
├── auto-evolve-integration.md          ← auto-evolve 如何加载和执行
│
├── code-standards.md                   ← 代码质量标准 + 命名规范
├── architecture.md                    ← 架构设计标准 + 评审模板
├── security.md                        ← 安全规范
├── git-workflow.md                    ← Git 协作规范 + PR 模板
├── quality.md                         ← 测试分层 + 100% 覆盖要求
├── risk-management.md                 ← 风险管理 + Pre-mortem 方法
├── product-design.md                  ← 产品设计原则 + Jobs 反熵增
├── metrics.md                         ← 产品指标体系
└── inspection-template.md             ← 巡检报告模板
```

**框架文档**（在根目录）：
```
├── README.md                          ← 英文版
├── README.zh-CN.md                   ← 本文件
├── CHANGELOG.md                      ← 版本历史
├── VERSION                           ← 当前版本（1.1.0）
├── QUICK-REFERENCE.md                ← 一页速查卡
└── CONTRIBUTING.md                   ← 贡献者入门指南
```

---

## 🚀 快速使用

### 配合 auto-evolve（推荐）

```bash
clawhub install project-standard
clawhub install auto-evolve

# 完成 — auto-evolve 自动加载标准库
python3 scripts/auto-evolve.py scan --dry-run
```

### 单独作为巡检参照

```bash
# 阅读某个视角的检查清单
cat references/user/user-perspective.md

# 查看全部检查项统计
python3 scripts/check_stats.py

# 验证所有内容
python3 scripts/validate_check_ids.py
python3 scripts/validate_links.py
python3 scripts/validate_registry.py
```

---

## 📊 检查项统计（v1.1.0）

```
总计：116 项检查项，覆盖 19 个视角

按视角：  安全 27 | 性能 18 | 测试 17 | 用户 9 | 行业垂直 45
按级别：  严重 11 | 高 34 | 中 23 | 低 3
可自动修复：27 项（38%）| 需人工判断：44 项（62%）
```

---

## 🔍 项目类型权重速查

详见 `references/project-types.md` 完整权重矩阵。

| 业务形态 | 必选视角 | 类型必选权重重点 |
|----------|----------|----------------|
| **前端应用** | 5 个始终启用 | 无障碍 15%、文档 10%、性能 10% |
| **后端服务** | 5 个始终启用 | 可靠性 20%、兼容性 20%、安全 20% |
| **智能体/AI** | 5 个始终启用 | 成本 25%、性能 10%、测试 15% |
| **基础设施** | 5 个始终启用 | 安全 30%、可靠性 25%、成本 20% |
| **内容与文档** | 5 个中的 3 个 | 文档 40%、国际化 10%、无障碍 5% |
| **通用** | 5 个始终启用 | 各视角均衡分配 |

---

## 💡 特色检查项

### Pre-mortem 风险管理

> 「假设项目已经失败了，原因是什么？」比传统风险评估多发现 30% 的问题。

```
┌─────────────────────────────────────┐
│  👥 PEOPLE  │ ⚙️ PROCESS │ 💻 TECH │ 🌍 EXTERNAL  │
│  关键人离职  │  时间线激进  │  扩展失败   │  市场变化   │
└─────────────────────────────────────┘
```

### Jobs 产品反熵增原则

> 「不问用户要什么 — 用户不知道自己想要什么，直到你把东西做出来。」

- **聚焦即说不**（砍掉 350 个想法，只做 10 个）
- **重新定义品类**（不是第一个入场，而是把体验做到极致）
- **看不见的地方也要完美**（柜子背面用好木头）

### 测试分层 + 100% 覆盖要求

| 层级 | 占比 | 说明 |
|------|------|------|
| Unit | 70% | 核心逻辑、工具函数 |
| Integration | 20% | 跨模块交互 |
| E2E | 10% | 核心用户路径 |

核心逻辑（Logic/Service/Dao）要求 **100% 覆盖**。

---

## 🏗 与 auto-evolve 的关系

```
project-standard  ← 定义标准（裁判，只读知识库）
       ↑
       │ 19 个视角 + 116 项检查 + 仲裁规则
       │
auto-evolve      ← 执行巡检（运动员，可执行代码）
       ↓
  扫描结果 → 用户确认 → 闭环改进
```

**边界清晰：** project-standard 无代码、无 scanner、无 LLM 调用。auto-evolve 包含所有执行逻辑。两者绝不越界。

---

## 验证脚本

```bash
python3 scripts/validate_check_ids.py    # 查重复 ID、格式校验
python3 scripts/validate_links.py        # 验证 markdown 内链
python3 scripts/validate_registry.py     # 验证 registry 表格完整性
python3 scripts/check_stats.py           # 检查项统计 + 分布
python3 scripts/check_alignment.py       # Registry ↔ 视角文档对齐检查
```

---

## 相关项目

- [auto-evolve](https://github.com/relunctance/auto-evolve) — 十九视角自动化巡检引擎
- [SoulForce](https://github.com/relunctance/soul-force) — AI Agent 记忆进化系统
- [hawk-bridge](https://github.com/relunctance/hawk-bridge) — OpenClaw 上下文记忆集成

---

## License

MIT
