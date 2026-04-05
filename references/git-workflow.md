# Git 协作规范

## 分支策略

```
main          ─────────────────────────●────── (生产)
                          release/v1.0
release/v1.0  ───────●──────●──────●──────
                    ↑       ↑       ↑
                 feature  feature  bugfix
feature/xxx  ───────●──────
```

## 分支规则

| 分支 | 命名格式 | 保护规则 | 合并到 |
|------|----------|----------|--------|
| main | - | ✅ 禁止直接推送 | - |
| release/* | release/v1.0.0 | ✅ PR Required | main |
| feature/* | feature/<ticket>-简短描述 | ✅ PR Required | release |
| bugfix/* | bugfix/<ticket>-问题描述 | ✅ PR Required | release |
| hotfix/* | hotfix/<ticket>-问题描述 | ✅ PR Required | main + release |

## 提交信息（Conventional Commits）

```
<type>(<scope>): <简短描述>

[可选的正文，说明改了什么、为什么改]

[可选的底注，如 Closes #ticket]
```

### type 类型

| type | 说明 | 使用场景 |
|------|------|----------|
| feat | 新功能 | 新增功能 |
| fix | 缺陷修复 | bug 修复 |
| docs | 文档更新 | README、注释、文档 |
| style | 代码格式 | 缩进、空格、换行（不影响功能） |
| refactor | 重构 | 既有功能重构，无关 bug 修复 |
| test | 测试相关 | 新增测试、修改测试 |
| chore | 构建/工具 | 构建脚本、CI 配置、依赖更新 |
| perf | 性能优化 | 提升性能 |
| ci | CI 配置 | GitHub Actions、CI 脚本 |

### 示例

```
feat(order): 添加订单创建接口

- 支持手机号+验证码登录
- 支持第三方微信登录
- 登录态 7 天有效

Closes #123
```

```
fix(payment): 修复支付回调签名验证失败

回调地址被截断导致签名不匹配，改为使用完整 URL。

Closes #456
```

## PR 规范

- **PR 标题**：`[<ticket>] <type>: <简短描述>`，如 `[ORD-123] feat: 实现订单创建`
- **PR 描述必须包含**：测试情况、影响范围、是否影响多端
- **Code Review**：至少 1 人 approve 才能合并
- **禁止大 PR**：单个 PR 超过 400 行需拆分
- **PR 关联**：通过 `Closes #ticket` 或 `Fixes #ticket` 关联 issue

## 版本规范

```
v<major>.<minor>.<patch>
  major：Breaking Change（不兼容的 API 变更）
  minor：新功能（向后兼容）
  patch：Bug 修复
```

## Git 安全红线

- ❌ 禁止向 main 分支直接推送
- ❌ 禁止在代码中硬编码 secrets（Token、密钥、密码）
- ❌ 禁止提交 `node_modules/`、`vendor/`、`__pycache__/` 等依赖目录
- ❌ 禁止提交本地环境配置文件（`.env.local`、`.env.development`）
- ❌ 禁止提交包含真实数据的测试/种子文件
