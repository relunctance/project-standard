# project-standard

**The Four-Perspective Project Inspection Standard Library** — the evaluation engine behind auto-evolve.

> Every project, four lenses: User → Product → Project → Tech. One consistent standard.

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10+-blue.svg)](https://img.shields.io/badge/Python-3.10+-blue.svg)

**中文**: [README.zh-CN.md](README.zh-CN.md)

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

project-standard 给项目评估提供了**共同语言**——四个视角 + 一致标准 = 可比较、可追踪的巡检结果。

---

## 🎯 核心亮点

### 四视角巡检框架

不是四个团队的工作，是同一个人审视项目的四个角度：

| 视角 | 问自己 | 发现什么 |
|------|--------|---------|
| 👤 **User** | 用起来顺手吗？ | CLI 设计、错误提示、上手门槛 |
| 📦 **Product** | 说到做到了吗？ | README vs 实际、痛点未解决 |
| 🏗 **Project** | 运作方式健康吗？ | learnings 闭环、巡检节奏 |
| ⚙️ **Tech** | 代码健康吗？ | 重复代码、测试覆盖、安全 |

### 两级项目分类（覆盖 12+ 种项目类型）

```
Level 1: 业务形态（决定巡检重点）
  ├── 前端应用  →  Web / 移动 App / 桌面 App / 小程序 / 插件
  ├── 后端服务  →  REST API / 微服务 / CLI / DevOps / 中间件
  ├── 智能体    →  Skill / Agent / ML Pipeline / AI 服务
  ├── 基础设施  →  IoT 固件 / 区块链合约 / 数据管道
  ├── 内容与文档 →  SSG 文档站 / API 文档 / 静态博客
  └── 通用项目

Level 2: 技术栈（决定具体检查项）
  Python / JavaScript-TS / Go / Rust / Java / PHP / Solidity / ...
```

每个业务形态有**不同的视角权重**——移动 App 最看重用户体验，IoT 固件最看重技术稳定性。

### 无缝集成 auto-evolve

```
auto-evolve scan
    ↓
project-standard 自动判断项目类型
    ↓
加载对应 reference docs 作为评判标准
    ↓
输出有依据的巡检报告
```

不需要手动配置——project-standard 是 auto-evolve 的内置标准库。

---

## 📂 完整的 Reference Docs

```
references/
├── user/
│   └── user-perspective.md          ← 用户体验检查清单
├── product-requirements.md            ← 产品承诺 vs 现实检查
├── project-inspection.md            ← 项目运作健康度检查
├── project-types.md                ← 两级项目分类系统 v2.0
├── code-standards.md              ← 代码质量标准 + 命名规范
├── architecture.md                 ← 架构设计标准 + 评审模板
├── security.md                     ← 安全规范
├── git-workflow.md                ← Git 协作规范 + PR 模板
├── quality.md                     ← 测试分层 + 覆盖率要求
├── risk-management.md             ← 风险管理 + Pre-mortem 方法
├── product-design.md               ← 产品设计原则 + Jobs 反熵增
├── metrics.md                     ← 产品指标体系
└── inspection-template.md          ← 巡检报告模板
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
# 直接阅读检查清单
cat references/user/user-perspective.md
cat references/code-standards.md

# 用作团队评审标准
cp -r references /your/project/
```

---

## 🔍 项目类型权重速查

| 业务形态 | User | Product | Project | Tech |
|----------|------|---------|---------|------|
| **前端应用** | 35% | 25% | 15% | 25% |
| **后端服务** | 25% | 20% | 20% | 35% |
| **智能体/AI** | 25% | 30% | 20% | 25% |
| **基础设施** | 15% | 20% | 25% | 40% |
| **内容与文档** | 30% | 35% | 20% | 15% |
| **通用** | 25% | 25% | 25% | 25% |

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

- 聚焦即说不（砍掉 350 个想法，只做 10 个）
- 重新定义品类（不是第一个入场，而是把烂体验做到极致）
- 看不见的地方也要完美（柜子背面用好木头）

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
project-standard  ← 定义标准（裁判）
       ↑
       │ 四视角框架 + reference docs
       │
auto-evolve      ← 执行巡检（运动员）
       ↓
  扫描结果 → 与标准对比 → 差距分析 → 闭环改进
```

---

## 相关项目

- [auto-evolve](https://github.com/relunctance/gql-openclaw) — 四视角自动化巡检引擎
- [SoulForce](https://github.com/relunctance/soul-force) — AI Agent 记忆进化系统
- [hawk-bridge](https://github.com/relunctance/hawk-bridge) — OpenClaw 上下文记忆集成

---

## License

MIT
