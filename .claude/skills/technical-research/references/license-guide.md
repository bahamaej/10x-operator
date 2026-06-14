# Open Source License Quick Reference

Quick guide for evaluating licenses during technical research.

## License Categories

### Permissive Licenses (Low Risk)

These allow almost any use, including commercial and proprietary.

| License | Key Points | Use Freely? |
|---------|------------|-------------|
| **MIT** | Most permissive. Do anything, keep copyright notice. | ✅ Yes |
| **Apache 2.0** | Like MIT but with patent grant. Attribution required. | ✅ Yes |
| **BSD 2-Clause** | Similar to MIT. Keep copyright. | ✅ Yes |
| **BSD 3-Clause** | BSD 2 + no endorsement clause. | ✅ Yes |
| **ISC** | Functionally equivalent to MIT. | ✅ Yes |
| **Unlicense** | Public domain dedication. No restrictions. | ✅ Yes |

### Weak Copyleft (Medium Risk)

Modifications to the library itself must be shared, but your code using it doesn't.

| License | Key Points | Use Freely? |
|---------|------------|-------------|
| **LGPL 2.1/3.0** | Can link without copyleft. Modifications to library must be shared. | ⚠️ Careful |
| **MPL 2.0** | File-level copyleft. Modified files must be shared. | ⚠️ Careful |
| **EPL** | Similar to MPL. Check patent provisions. | ⚠️ Careful |

### Strong Copyleft (High Risk)

Derivative works must use the same license.

| License | Key Points | Use Freely? |
|---------|------------|-------------|
| **GPL 2.0/3.0** | Derivative works must be GPL. Distribution triggers copyleft. | ❌ Careful |
| **AGPL 3.0** | GPL + network use triggers copyleft. SaaS = distribution. | ❌ High Risk |

### Non-Open Source

| Type | Key Points |
|------|------------|
| **Proprietary** | Read the specific terms. May restrict use, modification, distribution. |
| **Source Available** | Can see code but restricted use. NOT open source. |
| **Commons Clause** | Adds commercial restrictions to another license. |
| **PolyForm** | Various flavors with different restrictions (NC, SL, etc.) |

---

## Common Scenarios

### "Can I use this internally?"

| License | Answer |
|---------|--------|
| MIT, Apache, BSD | ✅ Yes, always |
| LGPL, MPL | ✅ Yes, always |
| GPL | ✅ Yes (internal use is not distribution) |
| AGPL | ✅ Yes (internal network use is debated, but generally safe) |
| Proprietary | Read terms |

### "Can I deploy this as a SaaS?"

| License | Answer |
|---------|--------|
| MIT, Apache, BSD | ✅ Yes |
| LGPL, MPL | ✅ Yes (with care about modifications) |
| GPL | ✅ Yes (network use is not distribution in GPL v2/v3) |
| AGPL | ❌ **NO** - must open-source your code |
| Proprietary | Read terms |

### "Can I include this in client deliverables?"

| License | Answer |
|---------|--------|
| MIT, Apache, BSD | ✅ Yes, include attribution |
| LGPL | ⚠️ Must allow relinking |
| GPL | ❌ Client code would need to be GPL |
| AGPL | ❌ Client code would need to be AGPL |
| Proprietary | Read terms |

### "Can I modify and redistribute?"

| License | Answer |
|---------|--------|
| MIT, Apache, BSD | ✅ Yes, with attribution |
| LGPL | ⚠️ Modified library files must be LGPL |
| MPL | ⚠️ Modified files must be MPL |
| GPL | ❌ Entire work must be GPL |
| AGPL | ❌ Entire work must be AGPL |

---

## License Red Flags

### 🚩 AGPL in Dependencies
If ANY dependency is AGPL and you're building a network service, you may need to open-source everything. Check carefully.

### 🚩 Mixed Licenses
Projects with multiple licenses need careful analysis. Common patterns:
- "MIT except for /commercial directory"
- "Apache 2.0, but includes GPL components"
- "Main code is MIT, but docs are CC"

### 🚩 "Non-commercial" Clauses
PolyForm Noncommercial, CC-NC, etc. prohibit commercial use. Consulting work is commercial.

### 🚩 No License
Code without a license defaults to "all rights reserved." Cannot safely use.

### 🚩 Custom/Unusual Licenses
If you don't recognize the license, read it carefully or seek legal advice.

---

## License Identification

### Where to Find License
1. `LICENSE` or `LICENSE.md` file in repo root
2. `package.json` → `license` field (npm)
3. `setup.py` or `pyproject.toml` → `license` field (Python)
4. File headers (SPDX identifiers)
5. GitHub sidebar "License" link

### SPDX Identifiers
Standard short names for licenses:
- `MIT`
- `Apache-2.0`
- `GPL-3.0-only` / `GPL-3.0-or-later`
- `AGPL-3.0-only`
- `BSD-3-Clause`
- `LGPL-3.0-only`
- `MPL-2.0`

---

## Quick Decision Tree

```
Is there a license?
├── No → ❌ Cannot use safely
└── Yes → What type?
    ├── MIT/Apache/BSD → ✅ Safe for any use
    ├── LGPL/MPL → ⚠️ OK but watch modifications
    ├── GPL → ⚠️ OK for internal, careful with distribution
    ├── AGPL → ❌ Avoid for SaaS/network services
    └── Other/Unknown → 📋 Read carefully, consult if needed
```

---

## Resources

- **SPDX License List:** https://spdx.org/licenses/
- **Choose a License:** https://choosealicense.com/
- **TLDR Legal:** https://tldrlegal.com/
- **FOSSA License Guide:** https://fossa.com/blog/open-source-licenses-101-apache-license-2-0/
