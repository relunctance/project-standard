# Technology Selection Standards

> The best technology is the one your team can actually use.

---

## Technology Selection Checklist

### Must Answer Before Selecting

| Question | Why It Matters |
|----------|---------------|
| What problem does this solve? | Avoid solving the wrong problem |
| What happens if we get it wrong? | Reversibility matters |
| Does our team have the skills? | No skills = slow delivery |
| What's the community like? | Active = maintained, Dead = risky |
| What's the license? | Legal risk |
| What's the operational burden? | Someone has to run it |

### Build vs. Buy vs. Open Source

| Option | When to Choose |
|--------|---------------|
| **Build** | Competitive advantage, core to business, need full control |
| **Buy** | Not core to business, faster time-to-market, vendor-supported |
| **Open Source** | No competitive advantage needed, team can operate |

## Evaluation Dimensions

| Dimension | Questions |
|----------|----------|
| **Fit** | Does it solve the actual problem? |
| **Capability** | Does it scale? Is it performant enough? |
| **Team** | Can we hire/train for it? |
| **Risk** | What if the maintainers quit? What if it breaks? |
| **Cost** | License + operational + migration cost |
| **Timeline** | How long to first working feature? |

## Red Flags (Don't Use)

- ❌ Abandoned project (last commit > 1 year ago)
- ❌ No documentation
- ❌ No community / no response in issues
- ❌ Known security vulnerabilities unfixed
- ❌ Requires deep expertise to operate with no hiring market
- ❌ Viral license (AGPL, CC) that conflicts with your product

## PoC Checklist

Before full adoption, run a PoC:

- [ ] Solve a real problem (not a toy example)
- [ ] Involve the team who will maintain it
- [ ] Measure actual performance under realistic load
- [ ] Estimate total cost of ownership (not just license)
- [ ] Document the decision process
