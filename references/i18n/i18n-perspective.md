# Internationalization (i18n) Perspective Inspection Standards

> **Core Question: Can the project be used by people who don't speak the primary language?**

i18n perspective focuses on **global accessibility** — can users across different languages, regions, and cultures use the product without friction? This is distinct from User perspective (which asks "is it pleasant to use?") by specifically examining the language, locale, and cultural adaptation layer.

---

## Inspection Dimensions

### 1. String Externalization

**Are all user-facing strings externalized (not hardcoded)?**

- [ ] All UI strings are stored in locale files (JSON, PO, XLIFF, etc.)
- [ ] No hardcoded strings in source code (button text, labels, messages, error text)
- [ ] Placeholders in translated strings use proper i18n patterns (`{{count}}`, `{count}`)
- [ ] Pluralization rules are handled per-locale (not "item/items" string concat)
- [ ] Gender and formality variants are supported for languages that need them
- [ ] Dynamic strings (from DB, API, user input) are clearly separated from static strings

**Typical Problems:**
- `return "Hello, " + name` — name is hardcoded template
- `text = count + " items"` — wrong for languages with different plural rules
- Strings in React components instead of locale files
- `console.log("Error: " + message)` — error messages not externalized

### 2. Locale Support

**Does the project handle different locales correctly?**

- [ ] All supported locales are enumerated and tested
- [ ] Date/time formatting uses locale-aware formatting (not `toLocaleString()` without args)
- [ ] Number formatting uses locale-aware formatting (decimal separators, grouping)
- [ ] Currency formatting uses locale-aware currency symbols and placement
- [ ] Sorting and searching use locale-appropriate collations
- [ ] Default/fallback locale is defined and renders correctly

**Typical Problems:**
- `new Date().toLocaleString()` — output varies by server timezone, not user locale
- `"1,234.56"` formatted as-is — wrong for EU users who expect `1.234,56`
- `$100` hardcoded — wrong placement for EU (`100 $`) or Japanese (`$100`) formats
- Default fallback to English when translation is missing — shows English in non-English context

### 3. Text Expansion & Layout

**Can the UI accommodate text that grows when translated?**

- [ ] UI layout uses flexible containers that accommodate 30-50% text expansion
- [ ] Buttons, labels, and containers have minimum width/height constraints that allow growth
- [ ] Line length is constrained for readability (not full-width on large screens)
- [ ] Font fallbacks for all non-Latin scripts (CJK, Arabic, Devanagari)
- [ ] No text rendered as images without alt text (for any locale)
- [ ] Horizontal scrolling is never used to accommodate long words

**Typical Problems:**
- German text is 30% longer than English — buttons overflow
- Chinese characters in fixed-width boxes render as squares (missing font)
- Arabic UI is right-to-left but layout is still left-to-right
- Japanese text truncated in table cells

### 4. Content Localization

**Is the content itself culturally and linguistically appropriate?**

- [ ] Content avoids idioms, slang, and culture-specific references
- [ ] Images/icons don't rely on culture-specific assumptions (hand gestures, colors)
- [ ] Error messages are friendly and actionable (not cryptic technical messages)
- [ ] Onboarding and tutorials are available in all supported languages
- [ ] Legal/privacy content is professionally translated (not Google Translated)
- [ ] Local market variations are considered (e.g., Spanish for Spain vs Mexico)

**Typical Problems:**
- "Hit the nail on the head" — makes no sense when translated
- "👍" emoji means "good" in some cultures, "upvote" in others
- Privacy policy translated by Google — legally questionable
- Tutorial screenshots only in English despite supporting 5 languages

### 5. RTL & Bidirectional Support

**Does the project support right-to-left languages?**

- [ ] RTL (Arabic, Hebrew, Farsi, Urdu) layout is fully supported
- [ ] CSS logical properties used (`margin-inline-start` not `margin-left`)
- [ ] Icons and images that imply direction are mirrored or swapped
- [ ] Maps and diagrams correctly orient RTL contexts
- [ ] Numbers are always displayed LTR regardless of text direction
- [ ] User-generated content in mixed directions is handled correctly

**Typical Problems:**
- `margin-left: 10px` instead of `margin-inline-start` — breaks RTL
- Left arrow icon in RTL pointing wrong way
- Phone numbers displayed RTL instead of LTR
- Maps with "west is left" assumption

### 6. Runtime Locale Detection

**Does the project correctly detect and respect user locale?**

- [ ] User's language preference is detected from browser/OS settings
- [ ] User can override locale manually (language switcher)
- [ ] Locale preference is persisted across sessions
- [ ] Fallback chain is defined: user prefers `de-AT`, falls back to `de`, then `en`
- [ ] Locale doesn't reset on app update or cache clear
- [ ] Locale-aware APIs return correctly for the user's locale

**Typical Problems:**
- App always starts in English regardless of OS language setting
- Language switcher doesn't persist across sessions
- Missing translation falls back to raw key name (shows `ERROR_REQUIRED_FIELD` to user)
- `en-US` and `en-GB` treated as identical — date formats differ

---

## Output Template

```markdown
## 🌍 i18n Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### String Externalization
| Check | Status | Finding |
|-------|--------|---------|
| No hardcoded strings | ✅/❌ | N hardcoded strings found |
| Pluralization handled | ✅/❌ | ... |
| Placeholder patterns | ✅/❌ | ... |
| Dynamic vs static separation | ✅/❌ | ... |

### Locale Support
| Check | Status | Finding |
|-------|--------|---------|
| Supported locales documented | ✅/❌ | ... |
| Date/number formatting | ✅/❌ | ... |
| Currency formatting | ✅/❌ | ... |
| Fallback chain | ✅/❌ | ... |

### Text Expansion & Layout
| Check | Status | Finding |
|-------|--------|---------|
| Flexible containers | ✅/❌ | ... |
| Font fallbacks | ✅/❌ | ... |
| No horizontal scroll | ✅/❌ | ... |
| RTL support | ✅/❌ | ... |

### Content Quality
| Check | Status | Finding |
|-------|--------|---------|
| No culture-specific idioms | ✅/❌ | ... |
| Translated content quality | ✅/❌ | ... |
| Local market variations | ✅/❌ | ... |
| Legal content professionally translated | ✅/❌ | ... |

### Runtime Detection
| Check | Status | Finding |
|-------|--------|---------|
| OS/browser locale detection | ✅/❌ | ... |
| Manual language override | ✅/❌ | ... |
| Preference persistence | ✅/❌ | ... |
| Graceful missing translation | ✅/❌ | ... |

### Priority Actions
1. [Most impactful i18n gap]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | All strings externalized, full locale support, RTL support, professionally translated |
| Good | 75-89 | Minor gaps in locale formatting or translation quality |
| Acceptable | 60-74 | Basic i18n in place, significant gaps in pluralization or RTL |
| Poor | <60 | Strings hardcoded, no locale support, unusable for non-English users |

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 20% | User-facing, every string is visible to users |
| **Backend** | 10% | API responses should be locale-agnostic, but content matters |
| **AI/Agent** | 15% | Prompt localization and model output localization needed |
| **Infrastructure** | 5% | Primarily operator-facing, less user impact |
| **Content/Docs** | 30% | Content itself is the product — must be localized |
| **Generic** | 10% | Default baseline |

---

## Relationship with Other Perspectives

```
i18n Perspective (Global Accessibility)
        │
        ├── Complements User perspective
        │   (User is global — not all users share the primary language)
        │
        ├── Validates Documentation
        │   (Docs must be available in all supported languages)
        │
        └── Informs Market Influence
            (Markets outside primary language region are unreachable without i18n)
```
