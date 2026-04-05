# Code Standards

> Code is read more than written. Make it readable.

---

## Code Style

- **Indentation**: 4 spaces (no tabs)
- **Line length**: ≤ 120 characters
- **Naming**: Semantic and consistent (camelCase/snake_case follows language convention)
- **Function length**: ≤ 50 lines (split longer functions)
- **File length**: ≤ 500 lines (split into multiple files)

## Naming Conventions (Cross-Language)

| Object | Convention | Example |
|--------|-----------|---------|
| Class name | PascalCase | `OrderController`, `UserService` |
| Method/function | camelCase | `getList`, `createOrder` |
| Variable | camelCase | `$userId`, `orderList` |
| File | Matches class name | `OrderController.py` |
| Database table | snake_case, plural | `orders`, `order_items` |
| Database column | snake_case | `user_id`, `created_at` |
| API path | kebab-case | `/api/v1/user-profile` |
| Config key | snake_case | `max_retry_count` |
| Constant | UPPER_SNAKE_CASE | `MAX_RETRY_COUNT` |

### Language-Specific

**Python:**
- Classes: PascalCase
- Functions/variables: snake_case
- Private: `_prefix`
- File: snake_case.py

**JavaScript/TypeScript:**
- Classes: PascalCase
- Functions/variables: camelCase
- Constants: UPPER_SNAKE_CASE
- Files: camelCase.ts or PascalCase.ts (for components)

**Go:**
- Structs: PascalCase
- Functions/variables: camelCase
- Packages: lowercase, short
- Files: snake_case.go

**PHP:**
- Classes: PascalCase
- Methods/variables: camelCase
- Files: PascalCase.php

## Unit Testing Standards

- **Coverage**: ≥ 80% overall, ≥ 95% for core modules
- **Naming**: `test_<feature>_<scenario>`
- **Structure**: Arrange → Act → Assert
- **Isolation**: Each test is independent (no shared state)

## Code Review Checklist

- [ ] No duplicate code (DRY principle)
- [ ] No magic numbers or strings (extract to constants)
- [ ] Functions do one thing (single responsibility)
- [ ] Error handling is explicit (no swallowed exceptions)
- [ ] No security issues (injection, hardcoded secrets)
- [ ] Tests cover the happy path and key edge cases
- [ ] No commented-out code (git history preserves it)
- [ ] Naming is self-documenting (code reads like prose)
