# User Perspective Inspection Standards

> **Core Question: Is this tool or product pleasant to use?**

User perspective focuses on *actual usage experience*, not *feature completeness*. A fully-featured tool can still be a pain to use.

---

## Inspection Dimensions

### 1. CLI / Interaction Design

**What makes a good CLI?**

- [ ] Flag names are intuitive (`--dry-run` not `--simulate-mode`)
- [ ] Reasonable defaults (don't require all flags to run)
- [ ] `--help` or `-h` is clear, explains usage not just lists flags
- [ ] Subcommand structure is logical (`git clone` not `git --clone`)
- [ ] No unnecessary interactive prompts (flags should handle it)

**Typical Problems:**
- `--dry-run` doesn't work under certain subcommands
- Weird flag ordering required
- No dry-run mode — users afraid to try it

### 2. Learning Curve

**How long for a newcomer to get started?**

- [ ] README has "Quick Start" — up and running in 3 steps
- [ ] Has example input/output screenshots or demos
- [ ] No "dependency黑洞" (need X to install Y, need Z to configure W)
- [ ] Error messages suggest fixes, not just "Error"

**Typical Problems:**
- README only lists features, no real usage examples
- Requires manually cloning multiple repos, configuring multiple env vars
- Missing "3-step start guide"

### 3. Error Messages

**Does it speak human or machine?**

- [ ] Error explains *what* went wrong, not just "Error occurred"
- [ ] Has fix suggestions ("You may need to: ...")
- [ ] Distinguishes error types: config error vs runtime error vs data error
- [ ] Log levels are clear (ERROR is ERROR, WARNING is WARNING)

**Typical Problems:**
- `"Error: something went wrong"` — no clue what happened
- Network errors shown as "config errors" — misleading
- Permission errors don't say what permissions are needed

### 4. Fault Tolerance

**What happens when something fails?**

- [ ] Operations are atomic — no half-baked state on failure
- [ ] Has backup/rollback mechanism
- [ ] Failures give clear error messages + recovery guides
- [ ] Idempotent design — running twice has no side effects

**Typical Problems:**
- Write fails but progress already updated — inconsistent state
- No rollback — only manual cleanup after failure
- Network interruption leaves unknown progress position

### 5. Workflow Efficiency

**How many steps to accomplish one thing?**

- [ ] Core operations complete in ≤3 steps
- [ ] Config files preferred over repeated flag passing
- [ ] Supports pipeline/chain operations for automation
- [ ] Has batch mode, no need for loop calls

**Typical Problems:**
- One operation needs 10 flags, most with reasonable defaults
- No config file — must carry long flag strings every time
- Can't pipeline — difficult to automate

---

## Output Template

```markdown
## 👤 User Perspective Results

### Overall Rating
[ Excellent / Good / Acceptable / Poor ]

### What's Good
- ...

### Needs Improvement
| Issue | Severity | Fix Suggestion |
|-------|----------|---------------|
| ... | High/Med/Low | ... |

### Improvement Priority
1. [Most urgent]
2. [Next]
...
```

---

## Checks Reference

> See [`references/check-registry/check-registry.md`](../check-registry/check-registry.md) for the complete list of 9 user checks with full descriptions.

**Check ID Map:**

| Dimension | Check IDs |
|-----------|-----------|
| Error Handling (ERR) | USR_ERR_001, USR_ERR_002, USR_ERR_003 |
| CLI Design (CLI) | USR_CLI_001, USR_CLI_002 |
| Onboarding (ONB) | USR_ONB_001, USR_ONB_002 |
| Documentation (DOC) | USR_DOC_001, USR_DOC_002 |

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Newcomer productive in 10 min, no significant issues |
| Good | 75-89 | Minor improvements, no blocking issues |
| Acceptable | 60-74 | Medium issues, needs improvement for good UX |
| Poor | <60 | Serious issues, normal users can't use smoothly |
