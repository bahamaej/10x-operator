#!/usr/bin/env python3
"""
measure_readability.py
----------------------
Programmatic Tier-R Readability measurement for the content-authenticity
skill (Step 4). Sibling to `measure_voice_metrics.py` -- the latter measures
voice tics (Tier-0/1/2/3 word banks, em-dash density, sentence variance,
antithesis patterns, etc.); this script measures READING LEVEL and Tier-R
word bank density.

What it computes:
  - Flesch-Kincaid Grade Level (per-content-type verdict metric)
  - Flesch Reading Ease (companion)
  - Gunning Fog Index (sanity-check companion)
  - Sentence count / word count / syllable count / polysyllabic word count
  - Words-per-sentence mean, syllables-per-word mean
  - Tier-R Bank 1 hits (universal editorial jargon, ON by default)
  - Tier-R Bank 2 hits (engineering-metaphor decoration, OFF by default)
  - Metaphoric context suspects (per word: surrounding +/-20-word context for
    Step 5 reasoning -- the script does NOT classify load-bearing vs
    decoration; it surfaces candidates)
  - Verdict per readability-targets.md section 4: PASS / FLAG-with-context /
    REVISION-RECOMMENDED / ACCESSIBILITY-RISK / UNSCORABLE
  - ADVISORY tag for WEAK source-strength rows

The matrix is read at runtime from
`.claude/skills/content-authenticity/references/readability-targets.md`.
The Tier-R word banks are read from
`docs/reference/shared/authenticity-checklist.md` section "Tier-R: Readability Layer".

Stdlib only -- no third-party imports. Run directly with python3:

    python3 .claude/skills/content-authenticity/scripts/measure_readability.py \\
        --content {file-path-or-stdin} \\
        --brand {brand-slug} \\
        --content-type {one of the matrix types} \\
        --platform {x|linkedin|email|blog|pdf|web} \\
        [--enable-bank-2] \\
        --output json

If --content is omitted, content body is read from stdin.

The script imports `split_frontmatter`, `split_sentences`, and
`find_repo_root` from the sibling `measure_voice_metrics.py` for
consistency in body extraction and sentence tokenization.
"""

from __future__ import annotations

import argparse
import json
import re
import statistics
import sys
from pathlib import Path

# Make sibling module importable
_SCRIPT_DIR = Path(__file__).resolve().parent
if str(_SCRIPT_DIR) not in sys.path:
    sys.path.insert(0, str(_SCRIPT_DIR))

from measure_voice_metrics import (  # noqa: E402
    find_repo_root,
    split_frontmatter,
    split_sentences,
)

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------

REPO_ROOT = find_repo_root(Path(__file__))
SKILL_DIR = REPO_ROOT / ".claude" / "skills" / "content-authenticity"
AUTHENTICITY_CHECKLIST = REPO_ROOT / "docs" / "reference" / "shared" / "authenticity-checklist.md"
READABILITY_TARGETS = SKILL_DIR / "references" / "readability-targets.md"

# -----------------------------------------------------------------------------
# Tokenization + syllable counting
# -----------------------------------------------------------------------------

# Strip markdown that should not contribute to readability metrics
_CODE_BLOCK_RE = re.compile(r"```[\s\S]*?```", re.MULTILINE)
_INLINE_CODE_RE = re.compile(r"`[^`]*`")
_HEADER_RE = re.compile(r"^#+\s.*$", re.MULTILINE)
_TABLE_ROW_RE = re.compile(r"^\|.*$", re.MULTILINE)
_BULLET_RE = re.compile(r"^[-*+]\s+", re.MULTILINE)
_URL_RE = re.compile(r"https?://\S+")
_MD_LINK_RE = re.compile(r"\[([^\]]+)\]\([^)]+\)")  # keep link text, drop URL
_FOOTNOTE_RE = re.compile(r"\[\^[^\]]+\]")


def normalize_body_for_readability(body: str) -> str:
    """Strip markdown noise that should not count toward reading-level metrics.

    Drops code blocks, tables, headers, bullet markers, URLs, footnotes,
    and converts markdown links to their visible text. Keeps prose. Used
    for FK / FRE / Gunning Fog computation only -- DOES NOT preserve line
    numbers. See `build_scannable_body()` for the line-preserving variant
    used by Bank scans and summary detection.
    """
    text = _CODE_BLOCK_RE.sub("", body)
    text = _INLINE_CODE_RE.sub("", text)
    text = _TABLE_ROW_RE.sub("", text)
    text = _HEADER_RE.sub("", text)
    text = _MD_LINK_RE.sub(r"\1", text)
    text = _URL_RE.sub("", text)
    text = _FOOTNOTE_RE.sub("", text)
    text = _BULLET_RE.sub("", text)
    text = re.sub(r"[ \t]+", " ", text)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def _to_spaces_preserving_newlines(match: re.Match) -> str:
    """Replace a regex match with same-length whitespace, keeping newlines."""
    s = match.group(0)
    return "".join(ch if ch == "\n" else " " for ch in s)


def build_scannable_body(body: str) -> str:
    """Strip markdown noise but preserve line numbers (replace stripped spans with spaces).

    Used for Tier-R word-bank scanning and simplified-summary detection. Without
    this normalization, the script flags Tier-R words appearing inside URLs
    (`https://example.com/leverage`) and inside code spans (`` `facilitate` ``),
    and `# Summary` inside a fenced code block falsely suppresses ACCESSIBILITY-RISK.

    Line numbers in the result map back to source-file line numbers because all
    stripping preserves `\\n` characters and replaces other chars with spaces.
    """
    text = _CODE_BLOCK_RE.sub(_to_spaces_preserving_newlines, body)
    text = _INLINE_CODE_RE.sub(_to_spaces_preserving_newlines, text)
    text = _URL_RE.sub(_to_spaces_preserving_newlines, text)
    text = _TABLE_ROW_RE.sub(_to_spaces_preserving_newlines, text)
    text = _FOOTNOTE_RE.sub(_to_spaces_preserving_newlines, text)
    # Note: headers are NOT stripped -- they're scannable prose, may legitimately
    # contain Tier-R words AND may legitimately be a simplified-summary header.
    return text


_WORD_RE = re.compile(r"\b[A-Za-z][A-Za-z'\-]*\b")


def tokenize_words(text: str) -> list[str]:
    """Extract word tokens (letters, apostrophes, hyphens). Excludes pure digits and symbols."""
    return _WORD_RE.findall(text)


_VOWELS = set("aeiouy")


def count_syllables(word: str) -> int:
    """English syllable count via vowel-group heuristic.

    Pure-Python heuristic; roughly +/-10% accuracy vs the CMU pronouncing
    dictionary, which is adequate for Flesch-Kincaid grade computation
    (matrix bands are >=1 grade wide).

    Rules applied:
      1. Strip non-letters
      2. Words <=3 chars -> 1 syllable
      3. Determine consonant+le syllabic ending FIRST (table/simple/candle = 2;
         role/mile/tale = 1). w[-3] is the char before the 'le'; if it's a
         consonant, the 'le' carries a syllable. If w[-3] is a vowel, the 'e'
         is silent (CVCe pattern: role, mile, tale).
      4. Strip terminal silent 'e' UNCONDITIONALLY (it's silent either way; the
         consonant+le case re-adds the syllable in step 6).
      5. Count contiguous vowel groups (a, e, i, o, u, y)
      6. If consonant+le ending -> add 1
      7. Minimum 1 syllable
    """
    w = re.sub(r"[^a-z]", "", word.lower())
    if not w:
        return 0
    if len(w) <= 3:
        return 1

    le_syllabic = w.endswith("le") and len(w) >= 4 and w[-3] not in _VOWELS

    if w.endswith("e"):
        w = w[:-1]

    count = 0
    prev_was_vowel = False
    for ch in w:
        is_vowel = ch in _VOWELS
        if is_vowel and not prev_was_vowel:
            count += 1
        prev_was_vowel = is_vowel

    if le_syllabic:
        count += 1

    return max(count, 1)


def count_polysyllabic(words: list[str], min_syllables: int = 3) -> int:
    """Count words with `min_syllables` or more (SMOG / Gunning Fog complex-word definition)."""
    return sum(1 for w in words if count_syllables(w) >= min_syllables)


def count_complex_words_gunning_fog(words: list[str]) -> int:
    """Gunning Fog 'complex word' definition: 3+ syllables, excluding common
    -ed / -es / -ing suffix forms and compound/hyphenated words.

    Heuristic implementation:
      - Strip -ed / -es / -ing suffix before syllable count.
      - Skip hyphenated words (treated as compounds per Gunning's original spec).
      - Proper-noun exclusion is APPROXIMATE (deliberately not enforced): detecting
        proper nouns from capitalization alone over-excludes sentence-initial
        common words. Since Gunning Fog is companion-only (FK Grade is the matrix
        verdict metric), we accept the small over-count.
    """
    count = 0
    for w in words:
        if "-" in w:
            continue
        lower = w.lower()
        base = lower
        for suffix in ("ing", "ed", "es"):
            if lower.endswith(suffix) and len(lower) > len(suffix) + 2:
                base = lower[: -len(suffix)]
                break
        if count_syllables(base) >= 3:
            count += 1
    return count


# -----------------------------------------------------------------------------
# Readability formulas
# -----------------------------------------------------------------------------


def flesch_kincaid_grade(total_words: int, total_sentences: int, total_syllables: int) -> float:
    """Flesch-Kincaid Grade Level.

    FK Grade = 0.39 * (words/sentences) + 11.8 * (syllables/words) - 15.59
    """
    if total_sentences == 0 or total_words == 0:
        return 0.0
    return (
        0.39 * (total_words / total_sentences)
        + 11.8 * (total_syllables / total_words)
        - 15.59
    )


def flesch_reading_ease(total_words: int, total_sentences: int, total_syllables: int) -> float:
    """Flesch Reading Ease.

    FRE = 206.835 - 1.015 * (words/sentences) - 84.6 * (syllables/words)
    Range: 0 (graduate) to 100+ (5th grade).
    """
    if total_sentences == 0 or total_words == 0:
        return 0.0
    return (
        206.835
        - 1.015 * (total_words / total_sentences)
        - 84.6 * (total_syllables / total_words)
    )


def gunning_fog(total_words: int, total_sentences: int, complex_words: int) -> float:
    """Gunning Fog Index.

    GF = 0.4 * ((words/sentences) + 100 * (complex_words/words))
    Approximates grade level required to understand on first reading.
    """
    if total_sentences == 0 or total_words == 0:
        return 0.0
    return 0.4 * (
        (total_words / total_sentences) + 100.0 * (complex_words / total_words)
    )


# -----------------------------------------------------------------------------
# Readability target matrix loader
# -----------------------------------------------------------------------------

# Content-type slug normalization. Maps the matrix row labels to a canonical
# slug, and maps common CLI aliases (the same content_type values used by
# measure_voice_metrics.py and content-type-taxonomy.md) to those slugs.
CONTENT_TYPE_NORMALIZATION: dict[str, str] = {
    # Email family -- STRONG
    "email": "email",
    "email-newsletter": "email",
    "email-sequence": "email",
    "email-transactional": "email",
    "client-email": "email",
    "newsletter": "email",
    # Educational blog -- STRONG
    "blog-educational": "blog-educational",
    "educational-blog": "blog-educational",
    "pathway-lesson": "blog-educational",
    # LinkedIn feed -- WEAK
    "linkedin-feed": "linkedin-feed",
    "linkedin-post": "linkedin-feed",
    "linkedin-carousel": "linkedin-feed",
    "li-feed": "linkedin-feed",
    # LinkedIn long-form / Newsletter -- WEAK
    "linkedin-long-form": "linkedin-long-form",
    "linkedin-newsletter": "linkedin-long-form",
    "li-long-form": "linkedin-long-form",
    # X single post -- WEAK
    "x-single": "x-single",
    "x-post": "x-single",
    "twitter-single": "x-single",
    # X thread -- WEAK
    "x-thread": "x-thread",
    "twitter-thread": "x-thread",
    # X long-form article -- WEAK
    "x-long-form": "x-long-form-article",
    "x-long-form-article": "x-long-form-article",
    "twitter-article": "x-long-form-article",
    # Consulting / B2B blog -- WEAK
    "blog-consulting": "blog-consulting",
    "consulting-blog": "blog-consulting",
    # Build study -- MODERATE
    "build-study": "build-study",
    "build-excerpt": "build-study",
    "lab-note": "build-study",
    # Case study -- MODERATE
    "case-study": "case-study",
    "lead-magnet": "case-study",
    # Dossier -- MODERATE
    "dossier": "dossier",
    "multi-page-dossier": "dossier",
    "build-dossier": "dossier",
    "capabilities-document": "dossier",
    "capabilities-dossier": "dossier",
    # Client communication -- WEAK
    "client-communication": "client-communication",
    "proposal": "client-communication",
    "scope-doc": "client-communication",
    "status-update": "client-communication",
    "client-proposal": "client-communication",
    "client-status-update": "client-communication",
    "client-scope-doc": "client-communication",
    "client-sow": "client-communication",
    "client-deliverable": "client-communication",
    "founder-bio": "client-communication",
}


def normalize_content_type(raw_slug: str, brand: str) -> tuple[str, list[str]]:
    """Normalize a content-type CLI argument to a canonical Tier-R matrix slug.

    Returns (canonical_slug, runtime_warnings). Applies a generic fallback for
    ambiguous slugs (`blog`, `blog-post`, `post`) -> `blog-consulting` (the
    most conservative general-audience B2B-blog row). Override by passing an
    explicit canonical slug.

    The CONTENT_TYPE_NORMALIZATION dict handles deterministic mappings; this
    function adds the generic fallback layer on top.
    """
    warnings: list[str] = []
    lower = raw_slug.lower().strip()
    if lower in CONTENT_TYPE_NORMALIZATION:
        return CONTENT_TYPE_NORMALIZATION[lower], warnings

    # Generic fallback for ambiguous blog slugs.
    if lower in {"blog", "blog-post", "post"}:
        canonical = "blog-consulting"
        warnings.append(
            f"content-type '{raw_slug}' is generic; using fallback -> '{canonical}'. "
            f"Pass an explicit slug (blog-educational / blog-consulting) to disambiguate."
        )
        return canonical, warnings

    # Unknown slug -- pass through; the caller will surface UNSCORABLE
    return lower, warnings


# General-audience surfaces (NOT in the expert-audience exception list).
# Triggers ACCESSIBILITY-RISK when fk_grade > 9 with no simplified summary.
GENERAL_AUDIENCE_TYPES = {
    "email",
    "blog-educational",
    "linkedin-feed",
    "linkedin-long-form",
    "x-single",
    "x-thread",
    "x-long-form-article",
    "blog-consulting",
    "client-communication",
}

# Expert-audience exception: higher grade levels allowed.
EXPERT_AUDIENCE_TYPES = {
    "build-study",
    "case-study",
    "dossier",
}

# Simplified-summary marker detection. Restricted to markers that explicitly
# claim plain-language (TL;DR, Plain English, Plain language summary). Generic
# summary headers do NOT suppress ACCESSIBILITY-RISK; writers must explicitly
# mark the simplified version.
_SUMMARY_MARKER_RE = re.compile(
    r"^#+\s*(?:tl[;\s]*dr|"
    r"plain[-\s]english(?:\s+summary)?|"
    r"plain[-\s]language(?:\s+summary)?|"
    r"plain[-\s]language\s+version|"
    r"simple\s+(?:english|version|summary))\b",
    re.IGNORECASE | re.MULTILINE,
)


def has_simplified_summary(body: str) -> bool:
    """True if body contains a header marker indicating a plain-English summary."""
    return bool(_SUMMARY_MARKER_RE.search(body))


def _row_label_to_slug(label: str) -> str | None:
    """Map a matrix row's first-column text to the canonical slug."""
    lower = label.lower()
    if "email" in lower:
        return "email"
    if ("educational" in lower or "education" in lower) and "blog" in lower:
        return "blog-educational"
    if "linkedin" in lower and ("feed" in lower or "post" in lower):
        return "linkedin-feed"
    if "linkedin" in lower and ("long-form" in lower or "newsletter" in lower):
        return "linkedin-long-form"
    if ("x " in lower or "twitter" in lower) and "thread" in lower:
        return "x-thread"
    if ("x " in lower or "twitter" in lower) and "single" in lower:
        return "x-single"
    if ("x " in lower or "twitter" in lower) and ("long-form" in lower or "article" in lower):
        return "x-long-form-article"
    if "consulting" in lower and "blog" in lower:
        return "blog-consulting"
    if "build study" in lower:
        return "build-study"
    if "case study" in lower:
        return "case-study"
    if "dossier" in lower or "capabilities document" in lower:
        return "dossier"
    if "client communication" in lower:
        return "client-communication"
    return None


_GRADE_RANGE_RE = re.compile(r"(\d+(?:\.\d+)?)\s*[-–—]\s*(\d+(?:\.\d+)?)")
_EASE_RANGE_RE = re.compile(r"(\d+)\s*[-–—]\s*(\d+)")
_JARGON_LIMIT_RE = re.compile(
    r"<\s*(\d+)\s+instance|0\s+instance|extremely\s+low|minimal|strictly\s+enforced",
    re.IGNORECASE,
)


def _parse_jargon_limit(cell: str) -> tuple[int, str]:
    """Extract numeric jargon limit per 1k words from the matrix cell.

    Returns (limit, comparison) where comparison is "<=" (inclusive) or "<" (strict).
    - "0 instances" / "Extremely low" -> (0, "<=") meaning density must be exactly 0
    - "< N instances" -> (N, "<") meaning density strictly less than N
    - "Minimal" -> (1, "<=") qualitative; treat 1 as ceiling
    - "Strictly enforced..." -> (2, "<") qualitative; treat as strict <2
    - default -> (3, "<") lenient strict-less-than
    """
    lower = cell.lower()
    if "0 instance" in lower or "extremely low" in lower:
        return 0, "<="
    m = re.search(r"<\s*(\d+)\s+instance", lower)
    if m:
        return int(m.group(1)), "<"
    if "minimal" in lower:
        return 1, "<="
    if "strictly" in lower:
        return 2, "<"
    return 3, "<"  # default lenient strict


def _jargon_within_limit(density: float, limit: int, comparison: str) -> bool:
    """Apply the matrix-row comparison to a measured density."""
    if comparison == "<":
        return density < limit
    return density <= limit  # default to inclusive


def load_readability_targets(targets_path: Path) -> dict[str, dict]:
    """Parse the matrix from readability-targets.md section 2.

    Returns a dict keyed by canonical slug. Each value:
      {
        "slug": "email",
        "content_type_label": "Email -- newsletter, sequence, transactional",
        "fk_grade_min": 3.0,
        "fk_grade_max": 6.0,
        "flesch_ease_min": 80,
        "flesch_ease_max": 90,
        "jargon_limit_per_1k_words": 0,
        "source_strength": "STRONG",
        "caveats": "...",
      }
    """
    if not targets_path.exists():
        return {}

    text = targets_path.read_text(encoding="utf-8", errors="replace")
    m = re.search(r"^##\s+2\.\s+The Matrix.*?(?=^##\s+3\.|\Z)", text, re.MULTILINE | re.DOTALL)
    if not m:
        return {}

    section = m.group(0)
    rows: dict[str, dict] = {}

    for row_match in re.finditer(
        r"^\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|",
        section,
        re.MULTILINE,
    ):
        label = row_match.group(1).strip()
        grade_cell = row_match.group(2).strip()
        ease_cell = row_match.group(3).strip()
        jargon_cell = row_match.group(4).strip()
        tech_cell = row_match.group(5).strip()
        strength_cell = row_match.group(6).strip()
        caveats_cell = row_match.group(7).strip()

        if not label or label.startswith("---") or "FK Grade" in label or label == "Content type":
            continue

        slug = _row_label_to_slug(label)
        if not slug:
            continue

        grade_match = _GRADE_RANGE_RE.search(grade_cell)
        if not grade_match:
            continue
        fk_min = float(grade_match.group(1))
        fk_max = float(grade_match.group(2))

        ease_match = _EASE_RANGE_RE.search(ease_cell)
        if ease_match:
            ease_min = int(ease_match.group(1))
            ease_max = int(ease_match.group(2))
        else:
            ease_min = 0
            ease_max = 100

        strength_lower = strength_cell.lower()
        if "strong" in strength_lower:
            source_strength = "STRONG"
        elif "moderate" in strength_lower:
            source_strength = "MODERATE"
        else:
            source_strength = "WEAK"

        jargon_limit, jargon_comparison = _parse_jargon_limit(jargon_cell)
        rows[slug] = {
            "slug": slug,
            "content_type_label": label,
            "fk_grade_min": fk_min,
            "fk_grade_max": fk_max,
            "flesch_ease_min": ease_min,
            "flesch_ease_max": ease_max,
            "jargon_limit_per_1k_words": jargon_limit,
            "jargon_limit_comparison": jargon_comparison,
            "tech_allowance": tech_cell,
            "source_strength": source_strength,
            "caveats": caveats_cell,
        }

    return rows


# -----------------------------------------------------------------------------
# Tier-R word bank loader
# -----------------------------------------------------------------------------


def _normalize_bank_term(raw: str) -> list[str]:
    """Split a 'Word / phrase' cell into individual lowercase terms."""
    cleaned = re.sub(r"\s*\([^)]*\)\s*", " ", raw).strip()
    cleaned = cleaned.strip("`").strip("*").strip()
    if not cleaned:
        return []
    parts: list[str] = []
    for piece in cleaned.split("/"):
        piece = piece.strip().lower()
        if piece and len(piece) <= 60:
            parts.append(piece)
    return parts


# UK -> US spelling variants for Tier-R Bank 1 terms. The canonical bank uses
# British spelling (GOV.UK Service Manual source). Real-world content frequently
# uses American spelling -- expanding at load time catches both.
_UK_US_VARIANTS: dict[str, str] = {
    "incentivise": "incentivize",
    "disincentivise": "disincentivize",
    "utilise": "utilize",
    "combatting": "combating",
    "dialogue": "dialog",
    "organisation": "organization",
    "prioritise": "prioritize",
    "optimise": "optimize",
    "realise": "realize",
    "recognise": "recognize",
    "summarise": "summarize",
    "analyse": "analyze",
    "centre": "center",
    "colour": "color",
}


def _expand_uk_us_variants(terms: list[str]) -> list[str]:
    """Expand a bank's terms with their American-spelling variants."""
    expanded: list[str] = []
    seen: set[str] = set()
    for term in terms:
        if term not in seen:
            seen.add(term)
            expanded.append(term)
        for uk, us in _UK_US_VARIANTS.items():
            if uk in term:
                variant = term.replace(uk, us)
                if variant != term and variant not in seen:
                    seen.add(variant)
                    expanded.append(variant)
    return expanded


def load_tier_r_banks(checklist_path: Path) -> tuple[list[str], list[str]]:
    """Parse Tier-R Bank 1 (universal jargon) and Bank 2 (engineering-metaphor decoration).

    Returns (bank_1_terms, bank_2_terms) as lists of lowercase phrases.
    Bank 1 is auto-expanded with UK->US spelling variants per _UK_US_VARIANTS.
    Bank 2 is not expanded (engineering-metaphor terms have universal spelling).
    """
    if not checklist_path.exists():
        return [], []

    text = checklist_path.read_text(encoding="utf-8", errors="replace")

    bank_1_match = re.search(
        r"^###\s+Tier-R\s+Bank\s+1\b.*?(?=^###\s+Tier-R\s+Bank\s+2)",
        text,
        re.MULTILINE | re.DOTALL,
    )
    bank_2_match = re.search(
        r"^###\s+Tier-R\s+Bank\s+2\b.*?(?=^###\s+How\s+Tier-R|^##\s+|\Z)",
        text,
        re.MULTILINE | re.DOTALL,
    )

    bank_1: list[str] = []
    bank_2: list[str] = []

    for block_match, dest in ((bank_1_match, bank_1), (bank_2_match, bank_2)):
        if not block_match:
            continue
        block = block_match.group(0)
        for row_match in re.finditer(
            r"^\|([^|\n]+)\|", block, re.MULTILINE
        ):
            cell = row_match.group(1).strip()
            lower = cell.lower()
            if (
                not lower
                or lower.startswith("---")
                or "word" in lower and "phrase" in lower
                or lower in {"word", "phrase"}
            ):
                continue
            dest.extend(_normalize_bank_term(cell))

    def dedupe(seq: list[str]) -> list[str]:
        seen: set[str] = set()
        out: list[str] = []
        for s in seq:
            if s not in seen:
                seen.add(s)
                out.append(s)
        return out

    return _expand_uk_us_variants(dedupe(bank_1)), dedupe(bank_2)


# -----------------------------------------------------------------------------
# Word bank scan + Metaphoric Isolation Rule
# -----------------------------------------------------------------------------

# Engineering / finance / legal / medical context signals. Their presence
# in surrounding +/-20-word context is a HINT that the flagged word may be
# load-bearing rather than decorative. Conservative: hint, not verdict.
LOAD_BEARING_CONTEXT_SIGNALS = frozenset({
    # Software / engineering
    "software", "code", "function", "api", "database", "schema", "production",
    "deploy", "deployment", "ci", "cd", "git", "commit", "branch", "compile",
    "runtime", "module", "package", "library", "framework", "engineer",
    "engineering", "hardware", "server", "kernel", "driver", "voltage",
    "current", "circuit", "load", "structural", "beam", "bridge", "bolt",
    "weld", "concrete", "steel",
    # Finance
    "finance", "financial", "interest", "rate", "investment", "stock", "bond",
    "portfolio", "capital", "equity", "yield", "compound", "compounded",
    "annualized", "principal", "leverage",
    # Legal
    "legal", "court", "statute", "regulation", "compliance", "litigation",
    "contract", "clause", "predicate",
    # Medical / biological
    "biology", "biological", "cell", "tissue", "neuron", "anatomy",
    # Specific load-bearing contexts noted in authenticity-checklist Bank 2
    "discrimination", "criteria", "criterion",  # 'load-bearing' as defined term
    "css", "html", "anchor",  # cascade / anchor literal contexts
    "boat", "ship", "maritime", "naval",  # anchor literal
    "optical", "camera", "photographic", "lens",  # lens literal
    "debug", "debugging", "trace", "stacktrace", "traceback",  # trace literal
    "logic", "logical", "fallacy",  # conflate literal
    "law", "lawyer", "attorney", "judge",  # codify literal
})


def _word_boundary_pattern(term: str) -> re.Pattern:
    """Build a case-insensitive whole-word/phrase regex."""
    escaped = re.escape(term)
    return re.compile(rf"(?<![A-Za-z]){escaped}(?![A-Za-z])", re.IGNORECASE)


def scan_word_bank(
    body: str,
    body_start_line: int,
    bank: list[str],
) -> tuple[list[dict], dict[str, list[int]]]:
    """Scan body for each term in the bank.

    Returns:
      hits: [{"word": term, "count": N, "lines": [12, 45, ...]}, ...]
      hit_positions: {term: [absolute_offset_in_body, ...]}  (for context extraction)
    """
    hits: list[dict] = []
    hit_positions: dict[str, list[int]] = {}
    for term in bank:
        if not term:
            continue
        pattern = _word_boundary_pattern(term)
        line_numbers: list[int] = []
        positions: list[int] = []
        for m in pattern.finditer(body):
            line_num = body_start_line + body[: m.start()].count("\n")
            line_numbers.append(line_num)
            positions.append(m.start())
        if line_numbers:
            hits.append(
                {"word": term, "count": len(line_numbers), "lines": line_numbers}
            )
            hit_positions[term] = positions
    return hits, hit_positions


def extract_context(body: str, position: int, window_words: int = 20) -> str:
    """Extract +/-window_words surrounding context around a body offset."""
    start = position
    word_count = 0
    while start > 0 and word_count < window_words:
        start -= 1
        if body[start].isspace():
            word_count += 1
    end = position
    word_count = 0
    while end < len(body) and word_count < window_words * 2:
        end += 1
        if end < len(body) and body[end].isspace():
            word_count += 1
    context = body[start:end].strip()
    context = re.sub(r"\s+", " ", context)
    if len(context) > 240:
        context = context[:240] + "..."
    return context


def assess_metaphoric_context(
    context: str,
    focal_word: str = "",
    effective_signals: frozenset | set | None = None,
) -> tuple[bool, str]:
    """Per the Metaphoric Isolation Rule, check whether the surrounding
    context contains an engineering / finance / legal / medical signal.

    Returns (is_load_bearing_hint, reason).

    HINT-only: Step 5 of the skill does the final call.

    `focal_word` is excluded from the signal match. `effective_signals` is the
    load-bearing signal set with Tier-R bank terms subtracted (computed at
    runtime). A jargon word cannot serve as a load-bearing signal for another.
    """
    signals = effective_signals if effective_signals is not None else LOAD_BEARING_CONTEXT_SIGNALS
    lower = context.lower()
    focal_tokens = {t for t in re.findall(r"[a-z]+", focal_word.lower()) if t}
    matched_signals: list[str] = []
    for signal in signals:
        if signal in focal_tokens:
            continue
        if re.search(rf"(?<![A-Za-z]){re.escape(signal)}(?![A-Za-z])", lower):
            matched_signals.append(signal)
    if matched_signals:
        signals_str = ", ".join(sorted(set(matched_signals))[:5])
        return True, f"surrounding +/-20 words contain load-bearing context signals: {signals_str}"
    return False, "no engineering/finance/legal/medical signal in surrounding +/-20 words"


def compute_effective_signals(
    bank_1: list[str], bank_2: list[str]
) -> frozenset[str]:
    """Subtract Bank 1 + Bank 2 tokens from the LOAD_BEARING_CONTEXT_SIGNALS set.

    A word that is itself flagged as jargon cannot serve as a load-bearing
    signal for another jargon word.
    """
    bank_tokens: set[str] = set()
    for phrase in bank_1 + bank_2:
        for tok in re.findall(r"[a-z]+", phrase.lower()):
            bank_tokens.add(tok)
    return frozenset(LOAD_BEARING_CONTEXT_SIGNALS - bank_tokens)


def build_metaphoric_context_suspects(
    body: str,
    body_start_line: int,
    bank_hits: list[dict],
    hit_positions: dict[str, list[int]],
    effective_signals: frozenset[str] | set[str] | None = None,
) -> list[dict]:
    """For each Tier-R hit, surface its surrounding context + a load-bearing hint.

    Does NOT classify -- captures per-instance context for Step 5 to discriminate.
    """
    suspects: list[dict] = []
    for hit in bank_hits:
        term = hit["word"]
        positions = hit_positions.get(term, [])
        for pos in positions:
            line_num = body_start_line + body[:pos].count("\n")
            context = extract_context(body, pos, window_words=20)
            is_load_bearing_hint, reason = assess_metaphoric_context(
                context, focal_word=term, effective_signals=effective_signals
            )
            suspects.append(
                {
                    "word": term,
                    "line": line_num,
                    "context": context,
                    "is_load_bearing_hint": is_load_bearing_hint,
                    "reason": reason,
                }
            )
    return suspects


# -----------------------------------------------------------------------------
# Verdict computation
# -----------------------------------------------------------------------------

# Minimum sample size for stable readability scoring (per readability-targets section 4).
MIN_SAMPLE_WORDS = 150


def compute_verdict(
    word_count: int,
    fk_grade: float,
    fk_ease: float,
    target_row: dict | None,
    bank_1_density_per_1k: float,
    bank_2_density_per_1k: float,
    metaphoric_suspects: list[dict],
    body: str,
    content_type_slug: str,
) -> dict:
    """Compute the Tier-R verdict per readability-targets.md section 4."""
    reasons: list[str] = []
    components: dict = {
        "sample_size_ok": word_count >= MIN_SAMPLE_WORDS,
        "minimum_sample_size": MIN_SAMPLE_WORDS,
        "grade_in_band": None,
        "grade_band_min": None,
        "grade_band_max": None,
        "grade_measured": round(fk_grade, 2),
        "jargon_within_limit": None,
        "jargon_limit_per_1k": None,
        "jargon_density_per_1k": round(bank_1_density_per_1k, 3),
        "accessibility_risk": False,
        "accessibility_risk_reason": None,
        "target_row_resolved": target_row is not None,
    }

    advisory = False
    if target_row:
        components["grade_band_min"] = target_row["fk_grade_min"]
        components["grade_band_max"] = target_row["fk_grade_max"]
        components["jargon_limit_per_1k"] = target_row["jargon_limit_per_1k_words"]
        components["jargon_limit_comparison"] = target_row.get("jargon_limit_comparison", "<=")
        advisory = target_row["source_strength"] == "WEAK"

    # 1. UNSCORABLE -- sample too small
    if word_count < MIN_SAMPLE_WORDS:
        reasons.append(
            f"sample size {word_count} words < {MIN_SAMPLE_WORDS} minimum -- "
            f"mean-grade scoring suppressed; vocabulary findings only"
        )
        if target_row:
            jargon_op = target_row.get("jargon_limit_comparison", "<=")
            if not _jargon_within_limit(
                bank_1_density_per_1k, target_row["jargon_limit_per_1k_words"], jargon_op
            ):
                reasons.append(
                    f"Tier-R Bank 1 density {bank_1_density_per_1k:.2f}/1k exceeds "
                    f"limit {jargon_op} {target_row['jargon_limit_per_1k_words']}/1k "
                    f"(informational only at this sample size)"
                )
        return {
            "verdict": "UNSCORABLE",
            "verdict_advisory": advisory,
            "verdict_reasons": reasons,
            "verdict_components": components,
        }

    if not target_row:
        reasons.append(
            f"content type '{content_type_slug}' not found in readability-targets matrix; "
            f"returning raw metrics only"
        )
        return {
            "verdict": "UNSCORABLE",
            "verdict_advisory": False,
            "verdict_reasons": reasons,
            "verdict_components": components,
        }

    grade_in_band = target_row["fk_grade_min"] <= fk_grade <= target_row["fk_grade_max"]
    components["grade_in_band"] = grade_in_band

    jargon_op = target_row.get("jargon_limit_comparison", "<=")
    jargon_within_limit = _jargon_within_limit(
        bank_1_density_per_1k, target_row["jargon_limit_per_1k_words"], jargon_op
    )
    components["jargon_within_limit"] = jargon_within_limit

    # 2. ACCESSIBILITY-RISK: general-audience surface, grade > 9, no simplified summary
    if (
        target_row["slug"] in GENERAL_AUDIENCE_TYPES
        and fk_grade > 9.0
        and not has_simplified_summary(body)
    ):
        components["accessibility_risk"] = True
        components["accessibility_risk_reason"] = (
            f"general-audience surface ({target_row['slug']}) at FK grade {fk_grade:.2f} "
            f"with no plain-English summary marker -- WCAG SC 3.1.5 AAA breach"
        )
        reasons.append(components["accessibility_risk_reason"])
        return {
            "verdict": "ACCESSIBILITY-RISK",
            "verdict_advisory": advisory,
            "verdict_reasons": reasons,
            "verdict_components": components,
        }

    if not grade_in_band:
        direction = "above" if fk_grade > target_row["fk_grade_max"] else "below"
        reasons.append(
            f"FK grade {fk_grade:.2f} {direction} target band "
            f"{target_row['fk_grade_min']}-{target_row['fk_grade_max']} for {target_row['slug']}"
        )

    if not jargon_within_limit:
        reasons.append(
            f"Tier-R Bank 1 jargon density {bank_1_density_per_1k:.2f}/1k violates "
            f"limit {jargon_op} {target_row['jargon_limit_per_1k_words']}/1k for {target_row['slug']}"
        )

    has_suspects = bool(metaphoric_suspects)

    if target_row["source_strength"] == "MODERATE" and (not grade_in_band or not jargon_within_limit):
        reasons.append(
            "source strength MODERATE -- target is sample-derived per readability-targets section 3; "
            "verify against operator judgment"
        )

    if not grade_in_band or not jargon_within_limit:
        return {
            "verdict": "REVISION-RECOMMENDED",
            "verdict_advisory": advisory,
            "verdict_reasons": reasons,
            "verdict_components": components,
        }

    if has_suspects:
        reasons.append(
            f"{len(metaphoric_suspects)} Tier-R word(s) with surrounding context -- "
            f"operator should discriminate load-bearing vs decoration per Metaphoric Isolation Rule"
        )
        return {
            "verdict": "FLAG-with-context",
            "verdict_advisory": advisory,
            "verdict_reasons": reasons,
            "verdict_components": components,
        }

    reasons.append(
        f"FK grade {fk_grade:.2f} within band {target_row['fk_grade_min']}-{target_row['fk_grade_max']}; "
        f"Tier-R Bank 1 density {bank_1_density_per_1k:.2f}/1k within limit "
        f"{jargon_op} {target_row['jargon_limit_per_1k_words']}/1k"
    )
    return {
        "verdict": "PASS",
        "verdict_advisory": advisory,
        "verdict_reasons": reasons,
        "verdict_components": components,
    }


# -----------------------------------------------------------------------------
# main()
# -----------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Programmatic Tier-R readability measurement for content-authenticity skill (Step 4).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 .claude/skills/content-authenticity/scripts/measure_readability.py \\
      --content drafts/post.md --brand default --content-type linkedin-long-form \\
      --platform linkedin --output json

  cat post.md | python3 .claude/skills/content-authenticity/scripts/measure_readability.py \\
      --brand default --content-type blog-educational --platform blog \\
      --enable-bank-2 --output json
""",
    )
    parser.add_argument("--content", help="Path to content file (defaults to stdin).")
    parser.add_argument(
        "--brand",
        default="default",
        help="Brand slug (free-form; recorded in metadata; readability is brand-agnostic). Defaults to 'default'.",
    )
    parser.add_argument(
        "--content-type",
        required=True,
        help=(
            "Content type. Canonical slugs: email, blog-educational, linkedin-feed, "
            "linkedin-long-form, x-single, x-thread, x-long-form-article, blog-consulting, "
            "build-study, case-study, dossier, client-communication. Common aliases "
            "(client-email, multi-page-dossier, etc.) are normalized."
        ),
    )
    parser.add_argument(
        "--platform",
        required=True,
        help="Platform (x, linkedin, email, blog, pdf, web). Recorded in metadata.",
    )
    parser.add_argument(
        "--enable-bank-2",
        action="store_true",
        help=(
            "Enable Tier-R Bank 2 (engineering-metaphor decoration). "
            "OFF by default."
        ),
    )
    parser.add_argument(
        "--output",
        choices=["json"],
        default="json",
        help="Output format (json only for now).",
    )
    parser.add_argument(
        "--checklist",
        help=f"Override path to authenticity-checklist.md (default: {AUTHENTICITY_CHECKLIST}).",
    )
    parser.add_argument(
        "--readability-targets",
        dest="readability_targets",
        help=f"Override path to readability-targets.md (default: {READABILITY_TARGETS}).",
    )
    parser.add_argument(
        "--baseline",
        help="Baseline mode (recorded in metadata; readability verdicts not baseline-conditional).",
    )
    args = parser.parse_args()

    runtime_warnings: list[str] = []

    # ---- Load content ----
    if args.content:
        content_path = Path(args.content)
        if not content_path.exists():
            print(json.dumps({"error": f"content file not found: {args.content}"}), file=sys.stderr)
            return 1
        raw = content_path.read_text(encoding="utf-8", errors="replace")
    else:
        content_path = None
        raw = sys.stdin.read()

    frontmatter, body, body_start_line = split_frontmatter(raw)
    normalized = normalize_body_for_readability(body)
    scannable = build_scannable_body(body)  # line-preserving; used for bank scans + summary detection

    # ---- Tokenize ----
    sentences = split_sentences(normalized)
    words = tokenize_words(normalized)
    word_count = len(words)
    sentence_count = len(sentences)
    syllables = [count_syllables(w) for w in words]
    total_syllables = sum(syllables)

    sentence_lengths = [len(tokenize_words(s)) for s in sentences if s]
    sentence_length_mean: float | None
    sentence_length_stdev: float | None
    if len(sentence_lengths) >= 3:
        sentence_length_mean = round(statistics.mean(sentence_lengths), 2)
        sentence_length_stdev = round(statistics.stdev(sentence_lengths), 2)
    elif len(sentence_lengths) >= 1:
        sentence_length_mean = round(statistics.mean(sentence_lengths), 2)
        sentence_length_stdev = 0.0
    else:
        sentence_length_mean = None
        sentence_length_stdev = None

    polysyllabic = count_polysyllabic(words, min_syllables=3)
    complex_words = count_complex_words_gunning_fog(words)

    # ---- Readability formulas ----
    fk_grade = flesch_kincaid_grade(word_count, sentence_count, total_syllables)
    fk_ease = flesch_reading_ease(word_count, sentence_count, total_syllables)
    fog = gunning_fog(word_count, sentence_count, complex_words)

    # ---- Load readability-targets matrix ----
    targets_path = Path(args.readability_targets) if args.readability_targets else READABILITY_TARGETS
    targets = load_readability_targets(targets_path)
    if not targets:
        runtime_warnings.append(
            f"could not parse readability targets from {targets_path}; verdicts will be UNSCORABLE"
        )

    slug, normalization_warnings = normalize_content_type(args.content_type, args.brand)
    runtime_warnings.extend(normalization_warnings)
    target_row = targets.get(slug)
    if not target_row:
        runtime_warnings.append(
            f"content-type '{args.content_type}' (normalized to '{slug}') not found in "
            f"readability-targets matrix; verdict will be UNSCORABLE. "
            f"Known slugs: {sorted(targets.keys())}"
        )

    # ---- Load Tier-R word banks ----
    checklist_path = Path(args.checklist) if args.checklist else AUTHENTICITY_CHECKLIST
    bank_1, bank_2 = load_tier_r_banks(checklist_path)
    if not bank_1:
        runtime_warnings.append(
            f"could not parse Tier-R Bank 1 from {checklist_path}; jargon scan degraded"
        )
    if args.enable_bank_2 and not bank_2:
        runtime_warnings.append(
            f"--enable-bank-2 set but Bank 2 could not be parsed from {checklist_path}"
        )

    # ---- Scan banks ----
    bank_1_hits, bank_1_positions = scan_word_bank(scannable, body_start_line, bank_1)

    bank_2_hits: list[dict] = []
    bank_2_positions: dict[str, list[int]] = {}
    if args.enable_bank_2:
        bank_2_hits, bank_2_positions = scan_word_bank(scannable, body_start_line, bank_2)

    bank_1_total = sum(h["count"] for h in bank_1_hits)
    bank_2_total = sum(h["count"] for h in bank_2_hits)
    bank_1_density = (bank_1_total / word_count * 1000.0) if word_count else 0.0
    bank_2_density = (bank_2_total / word_count * 1000.0) if word_count else 0.0

    # ---- Metaphoric context suspects (Step 5 input) ----
    combined_hits = list(bank_1_hits)
    combined_positions = dict(bank_1_positions)
    if args.enable_bank_2:
        combined_hits.extend(bank_2_hits)
        combined_positions.update(bank_2_positions)

    effective_signals = compute_effective_signals(bank_1, bank_2)

    metaphoric_suspects = build_metaphoric_context_suspects(
        scannable, body_start_line, combined_hits, combined_positions, effective_signals
    )

    # ---- Compute verdict ----
    verdict_result = compute_verdict(
        word_count=word_count,
        fk_grade=fk_grade,
        fk_ease=fk_ease,
        target_row=target_row,
        bank_1_density_per_1k=bank_1_density,
        bank_2_density_per_1k=bank_2_density,
        metaphoric_suspects=metaphoric_suspects,
        body=scannable,
        content_type_slug=slug,
    )

    # ---- Compose result ----
    result = {
        "body_word_count": word_count,
        "sentence_count": sentence_count,
        "syllable_count": total_syllables,
        "polysyllabic_word_count": polysyllabic,
        "complex_word_count_gunning_fog": complex_words,
        "sentence_length_mean": sentence_length_mean,
        "sentence_length_stdev": sentence_length_stdev,
        "words_per_sentence_mean": round(word_count / sentence_count, 2) if sentence_count else 0.0,
        "syllables_per_word_mean": round(total_syllables / word_count, 3) if word_count else 0.0,
        "fk_grade_level": round(fk_grade, 2),
        "fk_reading_ease": round(fk_ease, 2),
        "gunning_fog": round(fog, 2),
        "target_row": target_row,
        "tier_r_bank_1_hits": bank_1_hits,
        "tier_r_bank_1_total_count": bank_1_total,
        "tier_r_bank_1_density_per_1k_words": round(bank_1_density, 3),
        "tier_r_bank_2_enabled": args.enable_bank_2,
        "tier_r_bank_2_hits": bank_2_hits,
        "tier_r_bank_2_total_count": bank_2_total,
        "tier_r_bank_2_density_per_1k_words": round(bank_2_density, 3),
        "metaphoric_context_suspects": metaphoric_suspects,
        "verdict": verdict_result["verdict"],
        "verdict_advisory": verdict_result["verdict_advisory"],
        "verdict_reasons": verdict_result["verdict_reasons"],
        "verdict_components": verdict_result["verdict_components"],
        "metadata": {
            "brand": args.brand,
            "content_type_raw": args.content_type,
            "content_type_slug": slug,
            "platform": args.platform,
            "baseline_mode": args.baseline or "post-baseline",
            "content_path": str(content_path) if content_path else None,
            "checklist_path": str(checklist_path),
            "readability_targets_path": str(targets_path),
            "bank_1_size": len(bank_1),
            "bank_2_size": len(bank_2),
            "general_audience_surface": slug in GENERAL_AUDIENCE_TYPES,
            "expert_audience_surface": slug in EXPERT_AUDIENCE_TYPES,
            "has_simplified_summary": has_simplified_summary(scannable),
        },
        "runtime_warnings": runtime_warnings,
    }

    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
