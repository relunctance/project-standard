# Testing Perspective Inspection Standards

> **Core Question: Does the project have adequate test coverage to prevent regressions?**

Testing perspective focuses on **quality assurance** — does the project have sufficient tests to catch bugs before they reach production? This is distinct from Tech perspective's "is the code clean?" — Testing asks "can we prove the code works correctly and safely refactor?"

---

## Inspection Dimensions

### 1. Test Coverage

**Is enough of the codebase exercised by tests?**

- [ ] Core logic (business rules, algorithms, data transformations) has ≥80% coverage
- [ ] New code submitted without tests is reviewed critically
- [ ] Critical paths (auth, payments, data deletion) have explicit test coverage
- [ ] Edge cases: empty input, max values, null handling are tested
- [ ] Error paths (exception handling, fallback behavior) are tested
- [ ] Integration points with external services have mock/stub coverage

**Typical Problems:**
- Coverage metrics tracked but not enforced
- Tests only for "happy path", no edge cases
- Tests written after bugs are found (not before or alongside code)
- Code coverage looks good but assertions are weak

### 2. Unit Test Quality

**Are individual units of code tested in isolation?**

- [ ] Unit tests run fast (< 100ms each ideally)
- [ ] Tests are isolated: no shared state between tests
- [ ] Dependencies are mocked/stubbed, not real implementations
- [ ] Tests are deterministic: same input always produces same output
- [ ] No sleep() or wait loops — use proper async/testing utilities
- [ ] Tests are readable: names describe the scenario and expected behavior

**Typical Problems:**
- Tests hit real databases or external APIs (slow + flaky)
- Tests depend on execution order
- Real service dependencies not mocked (EmailService, PaymentGateway)
- Tests contain logic (`if condition: assert X else: assert Y`) — test logic itself
- Anonymous tests: "test1()", "test2()" with no descriptive names

### 3. Integration Test Coverage

**Are cross-module interactions tested?**

- [ ] API endpoints tested end-to-end (request → response)
- [ ] Database operations tested: CRUD + transactions + rollbacks
- [ ] Authentication flows tested: login, logout, session expiry
- [ ] Error propagation tested: errors in module A correctly handled by module B
- [ ] Data serialization/deserialization tested round-trip
- [ ] Integration tests are separate from unit tests (different run config)

**Typical Problems:**
- Only unit tests exist, no integration layer
- Integration tests still use mocks for internal modules (doesn't test real integration)
- Database integration tests mutate shared state (tests pollute each other)
- No tests for rollback/abort paths

### 4. Test Maintenance

**Are tests maintained alongside code?**

- [ ] Test files are updated when source files change
- [ ] Deleted code has corresponding tests deleted
- [ ] No commented-out tests left in code
- [ ] Test output is clear: failures show exactly what broke and why
- [ ] Flaky tests are tracked and fixed (not ignored)
- [ ] Test execution time is monitored — slow tests indicate design issues

**Typical Problems:**
- Tests for deleted code remain (zombie tests)
- Failed tests commented out instead of fixed
- Flaky tests dismissed as "it's just a timing issue"
- Test suite takes 30+ minutes (indicates need for test parallelization)
- No one knows what a failing test means

### 5. Automated Testing in CI

**Are tests run automatically on every change?**

- [ ] All tests run in CI/CD pipeline (not just locally)
- [ ] PRs cannot be merged if tests are red
- [ ] Code coverage reported in CI and visible in PR
- [ ] Tests run in parallel in CI (not sequentially)
- [ ] Nightly/full test suite runs for long-running tests
- [ ] Test results are not suppressed or ignored

**Typical Problems:**
- Tests only run locally, CI skips them
- "Can merge if tests fail" is accepted
- Coverage numbers exist but no one reviews them
- Flaky CI tests that always fail are disabled, not fixed
- 40-minute test suite discourages frequent merges

### 6. Test Strategy Alignment

**Does the testing approach match the project type?**

- [ ] Frontend: E2E tests for critical user flows
- [ ] Backend: API contract tests + unit + integration
- [ ] Libraries/SDKs: Contract tests + positive/negative edge cases
- [ ] Data pipelines: Data correctness tests + schema validation
- [ ] Critical paths (payments, auth, data deletion) have explicit test plans
- [ ] Performance testing for latency-sensitive operations

**Typical Problems:**
- Same test strategy for all project types
- 100% coverage but no E2E tests (passes unit but broken integration)
- No smoke/sanity tests for critical paths
- Security-critical paths lack explicit negative test cases

### 7. Tooling Matrix

**Are the right testing tools used for the project type?**

Using the wrong tools makes testing painful and unreliable. Each project type has recommended tooling.

#### Testing Tools by Project Type

**Frontend (Web / Mobile / Desktop)**

| Tool | Purpose | Required |
|------|---------|----------|
| Jest / Vitest | Unit testing for components and logic | ✅ |
| React Testing Library / Vue Test Utils | Component testing | ✅ |
| Playwright / Cypress | E2E testing for critical user flows | ✅ |
| Lighthouse / WebPageTest | Performance and Core Web Vitals | ✅ |
| SonarQube / ESLint | Static analysis | ✅ |
| Storybook (optional) | Visual regression + component isolation | Optional |

**Backend (REST API / Microservice / CLI)**

| Tool | Purpose | Required |
|------|---------|----------|
| pytest / JUnit / Go testing | Unit testing | ✅ |
| TestContainers | Database integration testing | ✅ |
| Pact / Spring Cloud Contract | API contract testing | ✅ |
| k6 / Gatling / Locust | Load and stress testing | ✅ |
| SonarQube | Static analysis + coverage | ✅ |
| OWASP ZAP (CI) | Security scanning | Recommended |

**AI/Agent (Skill / Agent / ML Pipeline)**

| Tool | Purpose | Required |
|------|---------|----------|
| pytest / unittest | Unit testing for logic | ✅ |
| Behavior Testing (LLM eval) | Output quality evaluation | ✅ |
| Prompt injection detection | Adversarial input testing | ✅ |
| regression suite | Guard against model regressions | ✅ |
| Data versioning (DVC) | Training data lineage | Recommended |
| Great Expectations | Data validation | Recommended |

**Infrastructure (IoT / Blockchain / Data Pipeline)**

| Tool | Purpose | Required |
|------|---------|----------|
| pytest / ginkgo | Unit + integration | ✅ |
| contract testing | Protocol/state verification | ✅ |
| chaos engineering (Chaos Monkey) | Failure mode testing | ✅ |
| Terraform test frameworks | Infrastructure validation | ✅ |
| Property-based testing (fast-check) | State machine testing | Recommended |

**Content / Docs (SSG / Static Blog)**

| Tool | Purpose | Required |
|------|---------|----------|
| Jest / Vitest | JS unit tests (if interactive) | ✅ |
| Visual regression (Percy/Chromatic) | UI rendering | ✅ |
| Link checker (broken-link-checker) | No dead links | ✅ |
| spell-checker (cspell) | Spelling | ✅ |
| prose lint (textlint) | Content quality | Optional |

#### Tool Configuration Standards

- [ ] Test runner is configured with coverage reporting enabled
- [ ] Coverage thresholds are enforced (fails CI below threshold)
- [ ] Mock libraries are configured for external dependencies (DB, HTTP, time)
- [ ] Test parallelization is configured (not running sequentially in CI)
- [ ] Static analysis runs in CI without manual trigger
- [ ] Flaky test detection is enabled (tests that fail 50%+ of runs)

**Typical Problems:**
- Wrong tool for job: using Selenium for API testing (slow + fragile)
- Coverage threshold set to 0% (never fails)
- Tests run sequentially despite 100+ tests (40-minute CI)
- Flaky tests ignored instead of fixed or quarantined

---

## Output Template
## 🧪 Testing Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Coverage Summary
| Metric | Target | Actual | Status |
|--------|--------|--------|--------|
| Overall Coverage | ≥70% | X% | 🟢/🟡/🔴 |
| Core Logic Coverage | ≥80% | X% | 🟢/🟡/🔴 |
| Critical Paths | 100% | X% | 🟢/🟡/🔴 |

### Test Quality
| Check | Status | Finding |
|-------|--------|---------|
| Unit Test Isolation | ✅/❌ | ... |
| Mock/Stub Usage | ✅/❌ | ... |
| Edge Case Coverage | ✅/❌ | ... |
| Flaky Tests | ⚠️ N | ... |

### Integration Coverage
| Check | Status | Finding |
|-------|--------|---------|
| API End-to-End | ✅/❌ | ... |
| Database Operations | ✅/❌ | ... |
| Auth Flows | ✅/❌ | ... |
| Error Propagation | ✅/❌ | ... |

### CI/CD Integration
| Check | Status | Finding |
|-------|--------|---------|
| Tests Run in CI | ✅/❌ | ... |
| Blocks Merge on Failure | ✅/❌ | ... |
| Coverage Reported | ✅/❌ | ... |
| Execution Time | X min | 🟢/🟡/🔴 |

### Priority Improvements
1. [Most impactful test gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Comprehensive coverage, all tiers tested, CI enforced |
| Good | 75-89 | Good coverage, minor gaps in edge cases or CI |
| Acceptable | 60-74 | Basic coverage, missing integration or CI gaps |
| Poor | <60 | Insufficient coverage or tests not run/required |

---

## Perspective Weights by Project Type

| Business Form | Testing Weight | Rationale |
|--------------|--------------|-----------|
| **Frontend** | 25% | UI breakage is immediately visible to users |
| **Backend** | 25% | API contracts, data integrity are critical |
| **AI/Agent** | 20% | Model behavior needs validation, but hard to test exhaustively |
| **Infrastructure** | 30% | Failures affect entire system, comprehensive testing required |
| **Content/Docs** | 10% | Lower risk, content rendering can be visually verified |
| **Generic** | 25% | Default baseline |

---

## Checks Reference

> See [`references/check-registry/check-registry.md`](../check-registry/check-registry.md) for the complete list of 17 testing checks with full descriptions.

**Check ID Map:**

| Dimension | Check IDs |
|-----------|-----------|
| Coverage (COV) | TEST_COV_001, TEST_COV_002, TEST_COV_003 |
| Unit Tests (UNIT) | TEST_UNIT_001, TEST_UNIT_002, TEST_UNIT_003 |
| Integration (INTEG) | TEST_INTEG_001, TEST_INTEG_002, TEST_INTEG_003 |
| Maintenance (MAINT) | TEST_MAINT_001, TEST_MAINT_002 |
| CI/CD (CI) | TEST_CI_001, TEST_CI_002, TEST_CI_003 |
| Strategy (STRAT) | TEST_STRAT_001, TEST_STRAT_002, TEST_STRAT_003 |

---

## Relationship with Other Perspectives

```
Testing Perspective (Assurance)
        │
        ├── Validates Tech implementation
        │   (Code that can't be tested is often poorly designed)
        │
        ├── Enables safe evolution
        │   (Tests are what allow refactoring without fear)
        │
        └── Informs Product confidence
            (High test coverage → higher confidence in shipping)
```
