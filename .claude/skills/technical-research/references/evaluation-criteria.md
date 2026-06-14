# Technical Research Evaluation Criteria

Detailed rubrics for assessing technical solutions across all dimensions.

## 1. Functionality Assessment

### Feature Completeness
| Rating | Criteria |
|--------|----------|
| Excellent | Solves the problem completely, with additional useful features |
| Good | Solves the core problem, may lack some edge case handling |
| Adequate | Solves the problem with workarounds needed |
| Poor | Significant gaps in functionality |

### Documentation Quality
| Rating | Criteria |
|--------|----------|
| Excellent | Comprehensive docs, API reference, examples, tutorials, troubleshooting |
| Good | Clear README, basic API docs, some examples |
| Adequate | README with setup instructions, minimal examples |
| Poor | Minimal or outdated documentation |

### API/Interface Design
| Rating | Criteria |
|--------|----------|
| Excellent | Intuitive, well-designed, follows conventions, type-safe |
| Good | Clear interface, minor inconsistencies |
| Adequate | Functional but awkward to use |
| Poor | Confusing, poorly designed, frequent breaking changes |

---

## 2. Security Assessment

### Vulnerability History
| Rating | Criteria |
|--------|----------|
| Low Risk | No known CVEs, proactive security practices |
| Moderate Risk | Past CVEs promptly patched, good response time |
| High Risk | Unpatched vulnerabilities or slow response |
| Critical | Active exploits, abandoned security maintenance |

### Data Handling
| Question | Red Flag Indicators |
|----------|---------------------|
| Where is data stored? | Unencrypted local storage, third-party without consent |
| Is data transmitted? | Unencrypted transmission, unexpected external calls |
| What data is collected? | Excessive collection, telemetry without opt-out |
| Credential management | Plaintext storage, hardcoded secrets |

### Dependency Risk Assessment
| Factor | Evaluation |
|--------|------------|
| Dependency count | Fewer = lower risk surface |
| Dependency age | Outdated deps = higher risk |
| Transitive deps | Deep trees = harder to audit |
| Known vulnerabilities | Check npm audit, pip-audit, Snyk |

### Security Best Practices
Check for:
- [ ] Input validation
- [ ] Output encoding
- [ ] Authentication/authorization patterns
- [ ] Secure defaults
- [ ] No hardcoded secrets
- [ ] HTTPS enforcement
- [ ] Security headers (for web)

---

## 3. License Analysis

### License Compatibility Matrix

| License | Internal Use | SaaS Deploy | Distribute Modified | Distribute Unmodified |
|---------|-------------|-------------|---------------------|----------------------|
| MIT | ✅ | ✅ | ✅ | ✅ |
| Apache 2.0 | ✅ | ✅ | ✅ | ✅ |
| BSD 2/3-Clause | ✅ | ✅ | ✅ | ✅ |
| LGPL | ✅ | ✅ | ⚠️ Link only | ✅ |
| GPL | ✅ | ⚠️ Complex | ❌ Must open-source | ❌ Must open-source |
| AGPL | ✅ | ❌ Must open-source | ❌ Must open-source | ❌ Must open-source |
| Proprietary | Check terms | Check terms | ❌ Usually not | Check terms |

### License Red Flags
- **AGPL:** Network use triggers copyleft (must open-source your code)
- **Mixed licenses:** Different components under different licenses
- **Commercial restrictions:** "Non-commercial only" clauses
- **Patent clauses:** Some licenses have patent termination provisions
- **Attribution requirements:** Must preserve notices (most licenses)

### License Questions to Answer
1. Can we use this internally? (Almost always yes)
2. Can we deploy as a service? (Watch for AGPL)
3. Can we modify and redistribute? (Watch for GPL family)
4. Can we use in client projects? (Depends on delivery model)

---

## 4. Community & Maintenance Health

### Activity Indicators

| Metric | Healthy | Warning | Critical |
|--------|---------|---------|----------|
| Last commit | < 30 days | 30-180 days | > 180 days |
| Last release | < 90 days | 90-365 days | > 365 days |
| Open issues | Triaged, labeled | Growing backlog | Ignored, years old |
| PR merge time | < 2 weeks | 2-8 weeks | > 8 weeks or stale |
| Issue response | < 1 week | 1-4 weeks | > 4 weeks or none |

### Community Signals

| Signal | What to Look For |
|--------|------------------|
| Contributors | Multiple active vs single maintainer |
| Bus factor | How many people understand the codebase? |
| Organizational backing | Company-backed vs individual project |
| Funding | Sponsors, grants, or commercial support |
| Fork activity | Active forks may indicate maintenance issues |

### Sustainability Assessment
| Rating | Criteria |
|--------|----------|
| Sustainable | Multiple maintainers, org backing, or funding |
| Probably OK | Active single maintainer, community contributions |
| At Risk | Single maintainer, sporadic activity |
| Abandoned | No activity 12+ months, unanswered issues |

---

## 5. Integration Fit (your setup)

### Claude Code Compatibility
| Component | Check |
|-----------|-------|
| Hooks | Does it use lifecycle hooks? Conflict potential? |
| Skills | Does it provide skills? Overlap with existing? |
| MCP | Does it provide MCP tools? |
| Dependencies | Runtime requirements (Node, Python versions) |

### Overlap With What You Already Have
| Question | Evaluation |
|----------|------------|
| Existing skills? | Does it duplicate or compose with a skill you already run? |
| Existing rules? | Does it conflict with any enforcement rule? |
| Existing agents? | Does an agent already cover this job? |

### Runtime Requirements
| Factor | Ideal | Acceptable | Problematic |
|--------|-------|------------|-------------|
| Python version | 3.10+ | 3.8+ | < 3.8 |
| Node version | 18+ | 16+ | < 16 |
| Dependencies | Minimal, common | Moderate | Heavy, exotic |
| Native modules | None | Optional | Required |

### External Services or Databases `[CUSTOMIZE]`
Only relevant if you already run your own tools. List them here (for example a database, an automation platform, a CRM) and check fit; skip this whole section if none apply.

| Question | Evaluation |
|----------|------------|
| Requires a database? | If so, can it use one you already run, or does it need a new one? |
| Schema or migration needs? | What setup does it impose? |
| Connects to a service you use? | Official integration, community integration, or custom via an API? |

---

## 6. Scoring Summary

### Overall Assessment Scale

| Score | Label | Meaning |
|-------|-------|---------|
| 5 | Excellent | Exceeds requirements, production-ready |
| 4 | Good | Meets requirements, minor concerns |
| 3 | Acceptable | Usable with workarounds or caveats |
| 2 | Poor | Significant issues, consider alternatives |
| 1 | Avoid | Critical problems, do not use |

### Weighted Scoring (Default)
| Dimension | Weight | Rationale |
|-----------|--------|-----------|
| Security | 25% | Non-negotiable for production use |
| Functionality | 25% | Must solve the problem |
| Maintenance | 20% | Long-term viability |
| Integration | 20% | Fits our stack |
| License | 10% | Usually not a blocker |

### Quick Decision Matrix

| Security | License | Maintenance | Decision |
|----------|---------|-------------|----------|
| ❌ | Any | Any | AVOID |
| ✅ | ❌ | Any | AVOID (or legal review) |
| ✅ | ✅ | ❌ | CAUTION (fork or find alternative) |
| ✅ | ✅ | ⚠️ | ACCEPTABLE (monitor) |
| ✅ | ✅ | ✅ | RECOMMENDED |
