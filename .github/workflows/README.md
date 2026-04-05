# GitHub Actions — project-standard CI

This directory contains CI workflows for verifying project conformance to the project-standard.

## Verification Workflow (`standard-verify.yml`)

Automatically runs on every PR and push to `master`/`main`.

### What It Checks

| Check | Severity | Description |
|-------|----------|-------------|
| README exists | ❌ Error | Basic project documentation |
| Project files | ✅ Pass | package.json, pyproject.toml, go.mod, etc. |
| .gitignore | ⚠️ Warning | Prevents accidental commit of build artifacts |
| Git history | ⚠️ Warning | Meaningful commit messages |
| Test files | ⚠️ Warning | Tests for core functionality |
| Hardcoded secrets | ❌ Error | API keys, passwords in source code |
| Repo size | ✅ Pass | Basic health metric |

### Usage

The workflow runs automatically. No configuration needed.

To run manually:
```bash
# On GitHub: Actions → "project-standard Verification" → Run workflow
```

To add to your own project:
```bash
# Copy the workflow to your repo
cp .github/workflows/standard-verify.yml /your/project/.github/workflows/
```

### Extending the Checks

Add custom checks by editing `standard-verify.yml`. The verification script uses Python and checks:

- File existence
- Git history quality
- Security patterns
- Test coverage

### Secrets

No secrets required for the basic verification workflow.
