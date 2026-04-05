# Product Requirements Standards

> **Core Question: Does this product deliver what it promises?**

Product perspective focuses on **value alignment** — does the product do what it claims, for whom it claims to do it for?

---

## 1. README Promises vs Reality

- [ ] Every feature claimed in README is actually implemented
- [ ] Every feature marked ✅ in docs is truly complete (not "works mostly")
- [ ] Every feature marked ❌ is acknowledged and has a plan
- [ ] Breaking changes are documented with migration path
- [ ] Version history shows meaningful changes

**Check**: Read the README as a new user. Does the product do what it says?

## 2. Pain Points

- [ ] Documented pain points (❌ markers) are actively being worked on
- [ ] No pain point is older than 2 quarters without either resolution or updated status
- [ ] New pain points discovered during use are added to the tracking list
- [ ] Resolution of a pain point is celebrated and marked ✅

## 3. Feature Completeness

| Completeness Check | Questions |
|-------------------|-----------|
| Core features | Do the top 3 stated use cases actually work end-to-end? |
| Edge cases | Are obvious edge cases handled? (empty input, max load, partial failure) |
| Error states | Does the product fail gracefully with clear messages? |
| Completeness | Is this feature complete or "MVP" that was never finished? |

## 4. Documentation Consistency

- [ ] README usage examples are runnable (not pseudo-code)
- [ ] API documentation matches actual behavior
- [ ] Installation/setup steps work as documented
- [ ] Screenshots/animations are current (not outdated UIs)

## 5. Missing Features

Common missing features that should be considered:

| Category | Check |
|----------|-------|
| Discoverability | Can new users find key features without asking? |
| Onboarding | Is there a "getting started" path? |
| Edge cases | Are error states documented? |
| API completeness | Are all CRUD operations supported? |
| Integrations | Can it connect to the systems users actually use? |

---

## Output Template

```markdown
## 📦 Product Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Promise vs Reality
| Promised | Delivered | Gap |
|----------|-----------|-----|
| | | |

### Pain Points Status
| Pain Point | Age | Status | Owner |
|------------|-----|--------|-------|
| | | | |

### Priority Actions
1. ...
```
