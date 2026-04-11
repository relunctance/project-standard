# Accessibility (a11y) Perspective Inspection Standards

> **Core Question: Can users with disabilities use this product effectively?**

Accessibility perspective focuses on **inclusive design** — can users with visual, auditory, motor, or cognitive impairments access and use the product? This is distinct from User perspective (which asks "is it pleasant for most users?") by specifically examining the experience for users who rely on assistive technologies or have specific accessibility needs.

---

## Inspection Dimensions

### 1. Keyboard Navigation

**Can all functionality be accessed without a mouse?**

- [ ] All interactive elements are focusable and operable via keyboard
- [ ] Focus order is logical (follows visual and functional order)
- [ ] Focus is visible: clear focus indicator, not hidden or only on hover
- [ ] No keyboard traps: users can always escape from any state
- [ ] Shortcut keys don't conflict with screen readers or browser defaults
- [ ] Skip links or bypass blocks exist for repeated navigation

**Typical Problems:**
- Click handler without corresponding keyboard handler
- `tabindex > 0` creating illogical focus order
- Modal dialog that can't be closed with Escape key
- Focus indicator removed via CSS (`outline: none`) without replacement
- Custom dropdown that requires mouse to open

### 2. Screen Reader Compatibility

**Do assistive technologies (NVDA, JAWS, VoiceOver, TalkBack) understand the content?**

- [ ] Semantic HTML used: `<button>`, `<nav>`, `<main>`, `<article>`, `<header>`, `<footer>`
- [ ] Non-semantic elements have ARIA roles where needed
- [ ] Images have meaningful `alt` text (or `alt=""` for decorative images)
- [ ] Form inputs have associated `<label>` elements
- [ ] Error messages are programmatically associated with their inputs
- [ ] Dynamic content changes are announced (ARIA live regions)
- [ ] Tables have headers and captions for data tables
- [ ] Headings follow proper hierarchy (h1 → h2 → h3, no skips)

**Typical Problems:**
- `<div onclick>` used instead of `<button>` — screen reader doesn't know it's clickable
- `<img>` without `alt` — screen reader reads filename
- Checkbox with visual label but no `<label for>` association
- Toast notification appears without ARIA live region — screen reader misses it
- "Click here" link text — no context for screen reader users

### 3. Color & Contrast

**Is the visual design readable for users with low vision or color blindness?**

- [ ] Text contrast ratio ≥ 4.5:1 for normal text, ≥ 3:1 for large text
- [ ] Information is not conveyed by color alone (patterns, icons, or text supplement)
- [ ] Color blind simulation tested: deuteranopia, protanopia, tritanopia
- [ ] Focus indicators have sufficient contrast (not just color change)
- [ ] Dark mode / high contrast mode supported (or respects OS setting)
- [ ] No information loss in monochromatic view

**Typical Problems:**
- Gray text on white background passes for some users but not WCAG AA
- "Status: green" conveyed only by green color — invisible to color blind users
- Error states shown in red alone — red/green blindness is common
- Focus indicator invisible on dark backgrounds

### 4. Motor & Physical Accessibility

**Can users with limited motor control use the interface?**

- [ ] Touch targets are at least 44x44 CSS pixels (or 24x24 with adequate spacing)
- [ ] Sufficient spacing between adjacent interactive elements
- [ ] No time-limited interactions without extension option
- [ ] No double-click or rapid-click requirements
- [ ] Drag-and-drop has keyboard or single-click alternative
- [ ] Voice control compatibility: elements have accessible names

**Typical Problems:**
- Tiny 16x16 pixel buttons
- Two buttons placed 4px apart — users with tremors hit wrong button
- Session that expires after 10 minutes with no warning
- Drag-and-drop file upload with no alternative
- Flashing/blinking content > 3 times per second (triggers seizures)

### 5. Cognitive Accessibility

**Can users with cognitive disabilities understand and use the interface?**

- [ ] Consistent navigation and layout across pages
- [ ] Clear, simple language (avoid jargon and unexplained acronyms)
- [ ] Error messages explain what happened and how to fix it
- [ ] Forms provide inline validation and clear labels
- [ ] Multi-step processes show progress indicator
- [ ] Time-consuming actions can be paused or extended
- [ ] Content is scannable: headings, bullet points, short paragraphs

**Typical Problems:**
- "Error 500" — no explanation of what went wrong
- Form that submits all data and only then shows validation errors
- Technical jargon without explanation ("clear cache", "flush DNS")
- No indication of progress in multi-step wizard
- Walls of text without structure

### 6. Assistive Technology Compatibility

**Does the product work with the tools users actually rely on?**

- [ ] Tested with at least one major screen reader (NVDA + Firefox, VoiceOver + Safari)
- [ ] No auto-playing audio or video without user control
- [ ] Captions and transcripts available for audio/video content
- [ ] Sign language interpretation available for critical communications (if applicable)
- [ ] Respects OS accessibility settings (reduced motion, increased text size)
- [ ] Zoom up to 200% works without horizontal scrolling
- [ ] Browser zoom (not just text zoom) works correctly

**Typical Problems:**
- Auto-playing background video with no pause/mute control
- Video without captions (or auto-generated captions that are inaccurate)
- `@media (prefers-reduced-motion)` not respected — animations cause distraction
- Zoom to 150% breaks layout — horizontal scrolling required

---

## Output Template

```markdown
## ♿ Accessibility Perspective Results

### Overall Rating: [ Excellent / Good / Acceptable / Poor ]

### Keyboard Navigation
| Check | Status | Finding |
|-------|--------|---------|
| All interactive elements focusable | ✅/❌ | ... |
| Logical focus order | ✅/❌ | ... |
| Visible focus indicator | ✅/❌ | ... |
| No keyboard traps | ✅/❌ | ... |
| Skip links | ✅/❌ | ... |

### Screen Reader Compatibility
| Check | Status | Finding |
|-------|--------|---------|
| Semantic HTML | ✅/❌ | ... |
| ARIA used correctly | ✅/❌ | ... |
| Alt text | ✅/❌ | N missing |
| Form label association | ✅/❌ | ... |
| Heading hierarchy | ✅/❌ | ... |
| ARIA live regions | ✅/❌ | ... |

### Visual Accessibility
| Check | Status | Finding |
|-------|--------|---------|
| Color contrast ≥4.5:1 | ✅/❌ | ... |
| Color not sole indicator | ✅/❌ | ... |
| Focus contrast | ✅/❌ | ... |
| Dark mode / high contrast | ✅/❌ | ... |

### Motor & Cognitive
| Check | Status | Finding |
|-------|--------|---------|
| Touch targets ≥44px | ✅/❌ | ... |
| Adequate spacing | ✅/❌ | ... |
| No time pressure | ✅/❌ | ... |
| Drag alternatives | ✅/❌ | ... |
| Reduced motion respected | ✅/❌ | ... |
| Clear error messages | ✅/❌ | ... |

### Assistive Technology
| Check | Status | Finding |
|-------|--------|---------|
| Screen reader tested | ✅/❌ | ... |
| Captions / transcripts | ✅/❌/N/A | ... |
| OS settings respected | ✅/❌ | ... |
| Zoom 200% works | ✅/❌ | ... |

### Priority Actions
1. [Most blocking a11y issue]
2. [Next]
...
```

---

## Evaluation Criteria

| Grade | Score | Description |
|-------|-------|-------------|
| Excellent | 90-100 | Fully keyboard navigable, screen reader tested, WCAG AA compliant |
| Good | 75-89 | Minor a11y issues, no blocking barriers |
| Acceptable | 60-74 | Some barriers, key flows accessible with assistive tech |
| Poor | <60 | Major barriers — significant user populations cannot use the product |

---

## WCAG Conformance Levels

| Level | Description | Requirement |
|-------|-------------|-------------|
| **A** (minimum) | Basic accessibility | Must meet — barriers that prevent some users |
| **AA** (standard) | Guideline target | Should meet — most regulations require this |
| **AAA** (enhanced) | Best practice | Nice to have — not always achievable for all content |

> Most projects should target **WCAG AA** as the minimum standard.

---

## Perspective Weights by Project Type

| Business Form | Weight | Rationale |
|--------------|--------|-----------|
| **Frontend** | 25% | User-facing web/mobile — highest a11y impact |
| **Backend** | 5% | APIs are machine-to-machine, not user-facing |
| **AI/Agent** | 15% | Conversational interfaces need screen reader and voice access |
| **Infrastructure** | 5% | Operator UIs have lower direct user impact |
| **Content/Docs** | 20% | Reading is the primary use — must be accessible |
| **Generic** | 10% | Default baseline |

---

## Relationship with Other Perspectives

```
Accessibility Perspective (Inclusive Design)
        │
        ├── Complements User perspective
        │   (Users include those with permanent, temporary, and situational disabilities)
        │
        ├── Validates Documentation
        │   (Docs must also be accessible: screen reader compatible, alt text)
        │
        └── Enables Market Reach
            (1 in 5 people has a disability — ignoring them loses 20% of potential users)
```
