# Project Type System v2.0

> **Two-level classification before inspection: business form determines what to inspect, tech stack determines how to inspect.**

---

## Two-Level Design

```
┌─────────────────────────────────────────────────────────┐
│  Level 1: Business Form (determines inspection focus)    │
│                                                           │
│  Frontend / Backend / AI-Agent / Infrastructure / Content │
└─────────────────────────────────────────────────────────┘
                          ↓ Level 1 identified
┌─────────────────────────────────────────────────────────┐
│  Level 2: Tech Stack (determines specific check items)    │
│                                                           │
│  Python / JavaScript-TS / Go / Rust / Java / PHP / ...    │
└─────────────────────────────────────────────────────────┘
```

---

## Level 1: Business Forms

### 1.1 Frontend

Client projects with a user interface: Web / Mobile App / Desktop / Mini-app / Plugin.

| Perspective | Weight | Key Issues |
|------------|--------|-----------|
| User | **35%** | Smooth core flows, friendly errors, fewer steps |
| Product | 25% | Feature completeness, promise fulfillment |
| Project | 15% | Deployment config, version management |
| Tech | 25% | Performance, security, compatibility |

**Type-specific checks:**

| Sub-type | Additional Checks |
|---------|-----------------|
| **Web App** | First screen load, SEO, responsive, mobile adaptation |
| **Mobile App** | Package size, launch speed, permission requests, crash rate |
| **Desktop App** | Install size, upgrade mechanism, multi-platform support |
| **Mini-app** | Package size limit, platform API compatibility |
| **VSCode Plugin** | Marketplace description vs reality, activation delay, dependency size |
| **Chrome Extension** | Manifest version, permission requests, API compatibility |

**Recognition signals:**
- Web: `index.html` / `pages/` / `templates/` / `public/`
- Mobile: `ios/` / `android/` / `flutter/` / `react-native/`
- Desktop: `electron/` / `tauri/` / `windows/` / `macos/`
- Plugin: `manifest.json` / `.vsix`

---

### 1.2 Backend

Server-side or tool projects: REST/gRPC API / Microservices / CLI / Middleware / DevOps.

| Perspective | Weight | Key Issues |
|------------|--------|-----------|
| Tech | **35%** | Performance, stability, scalability, security |
| User | 25% | API intuitiveness, documentation clarity |
| Product | 20% | Feature completeness, promise fulfillment |
| Project | 20% | Deployment, observability |

**Type-specific checks:**

| Sub-type | Additional Checks |
|---------|-----------------|
| **REST/gRPC API** | Auth, versioning, error codes, rate limiting, circuit breakers |
| **Microservice** | Service discovery, tracing, graceful degradation, timeout config |
| **CLI Tool** | --help clarity, error messages, dry-run support, flag design |
| **Middleware** | Connection pool management, resource leaks, config complexity |
| **DevOps** | Idempotency, logging standards, RBAC, rollback plan |

**Recognition signals:**
- API: `routes/` / `controllers/` / `api/` / `openapi.yaml`
- Microservice: `service/` / `grpc/` / `registry/` / `consul/`
- CLI: `main.go` / `cli.py` / `__main__.py` / `console_scripts`
- Middleware: `middleware/` / `broker/` / `queue/`
- DevOps: `Dockerfile` / `docker-compose` / `.gitlab-ci.yml`

---

### 1.3 AI/Agent

AI-related: Skills / Agents / Model services / ML pipelines.

| Perspective | Weight | Key Issues |
|------------|--------|-----------|
| Product | **30%** | Promised capabilities vs actual effect, hallucination handling |
| User | 25% | Input/output intuitiveness, error understandability |
| Tech | 25% | Model selection, prompt quality, evaluation framework |
| Project | 20% | Versioning, reproducibility |

**Type-specific checks:**

| Sub-type | Additional Checks |
|---------|-----------------|
| **Skill / Agent** | Activation keywords, SKILL.md accuracy, tool call reliability |
| **AI Service** | Inference latency, token cost, model version management |
| **ML Pipeline** | Feature reproducibility, model explainability, eval metrics |
| **Data Pipeline** | Data lineage, cleaning rules, incremental/full reload strategy |

**Recognition signals:**
- Skill: `SKILL.md` / `_meta.json` / `skill.json` / `agent.json`
- AI Service: `model/` / `inference/` / `llm/` / `prompt/`
- ML Pipeline: `features/` / `models/` / `notebooks/` / `dvc.yaml`
- Data Pipeline: `etl/` / `pipeline/` / `airflow/` / `dbt/`

---

### 1.4 Infrastructure

System-level or ops projects: IoT / Embedded / Blockchain / Data pipelines.

| Perspective | Weight | Key Issues |
|------------|--------|-----------|
| Tech | **40%** | Stability, security, resource usage |
| Project | 25% | Maintainability, documentation |
| Product | 20% | Feature boundary clarity, requirement fit |
| User | 15% | Configuration complexity, operational门槛 |

**Type-specific checks:**

| Sub-type | Additional Checks |
|---------|-----------------|
| **IoT / Embedded** | Memory footprint, OTA updates, power consumption, crash recovery |
| **Blockchain / Contracts** | Contract security audit, gas optimization, token economics |
| **Data Pipeline** | Data latency, fault tolerance, rollback, lineage tracking |

**Recognition signals:**
- IoT: `firmware/` / `arduino/` / `platformio/` / `embedded/`
- Blockchain: `contracts/` / `solidity/` / `hardhat.config`
- Data Pipeline: `etl/` / `spark/` / `flink/` / `dbt/`

---

### 1.5 Content/Docs

Content-only or documentation projects, no running code.

| Perspective | Weight | Key Issues |
|------------|--------|-----------|
| Product | **35%** | Content accuracy, audience fit |
| User | 30% | Navigation clarity, searchability, reading experience |
| Project | 20% | Update rhythm, quality control |
| Tech | 15% | Build speed, SEO, link validity |

**Type-specific checks:**

| Sub-type | Additional Checks |
|---------|-----------------|
| **SSG Docs** | Search usability, navigation structure, code highlighting, i18n |
| **API Docs** | Runnable examples, change traceability, version alignment |
| **Static Blog** | Load speed, image optimization, RSS support |

**Recognition signals:**
- SSG: `docs/` / `.vitepress/` / `docusaurus/` / `mkdocs/`
- API Docs: `openapi.yaml` / `swagger/` / `postman/`
- Blog: `_posts/` / `content/` / `hexo/` / `hugo/`

---

### 1.6 Generic

Projects that don't fit any category above. Equal weight across all perspectives.

| Perspective | Weight |
|------------|--------|
| User | 25% |
| Product | 25% |
| Project | 25% |
| Tech | 25% |

---

## Level 2: Tech Stack

Tech stack affects *how* to inspect, not *what* perspective weights.

| Stack | Key Checks |
|-------|----------|
| **Python** | Type hint completeness, PEP8, async correctness |
| **JavaScript/TypeScript** | ESLint/Prettier, type coverage, tree-shaking |
| **Go** | Error handling, context propagation, goroutine leaks |
| **Rust** | Lifetime annotations, unsafe isolation, zero warnings |
| **Java** | Spring Boot conventions, transaction boundaries, memory leaks |
| **PHP** | PSR standards, Laravel-specific patterns |
| **Solidity** | Contract audit, re-entrancy guards, integer overflow |

---

## Perspective Weight Quick Reference

| Business Form | User | Product | Project | Tech |
|--------------|------|---------|---------|------|
| **Frontend** | 35% | 25% | 15% | 25% |
| **Backend** | 25% | 20% | 20% | 35% |
| **AI/Agent** | 25% | 30% | 20% | 25% |
| **Infrastructure** | 15% | 20% | 25% | 40% |
| **Content/Docs** | 30% | 35% | 20% | 15% |
| **Generic** | 25% | 25% | 25% | 25% |

---

## Priority Mapping

| Business Form | Most Important | Next | Third |
|--------------|--------------|------|-------|
| Frontend | User (UX flow) | Product (features) | Tech (perf/security) |
| Backend | Tech (reliability) | User (API usability) | Project (observability) |
| AI/Agent | Product (effectiveness) | User (interaction) | Tech (prompt quality) |
| Infrastructure | Tech (stability) | Project (maintainability) | Product (requirement fit) |
| Content/Docs | Product (content accuracy) | User (findability) | Project (update rhythm) |
| Generic | User > Product > Project > Tech (equal) | |
