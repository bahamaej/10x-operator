#!/usr/bin/env python3
"""
measure_voice_metrics.py
------------------------
Programmatic voice-metrics measurement for the content-authenticity skill (Step 4).

Replaces self-attesting QC. Counts what is countable; the skill's reasoning layer
(Steps 5-6) applies discrimination on top. This script does NOT classify
load-bearing-vs-filler -- it MEASURES.

Word banks (Tier-0/1/2/3) are parsed at runtime from
`docs/reference/shared/authenticity-checklist.md`.

Brand-specific overrides (em-dash density target, contraction floor, swap
targets, banned terms) are parsed at runtime from the skill's
`references/brand-voice-routing.md` plus the script-only numeric sidecar
`references/brand-voice-thresholds.json`.

Per-content-type modifiers (subject-line stricter rules, em-dash hard cap,
aggregation window for contraction floor) compose on top per the skill's
`references/content-type-taxonomy.md`.

Stdlib only -- no third-party imports. Run directly with python3:

    python3 .claude/skills/content-authenticity/scripts/measure_voice_metrics.py \
        --content {file-path-or-stdin} \
        --brand {brand-slug} \
        --content-type {type} \
        --platform {platform} \
        --output json

`--brand` accepts any string. The default profile ships with one generic brand
("default"); add your own brands by editing brand-voice-thresholds.json and the
CONTRACTION_THRESHOLDS / EM_DASH_DENSITY_THRESHOLDS tables below.

If --content is omitted, content body is read from stdin.

Outputs JSON to stdout per the schema in
.claude/skills/content-authenticity/SKILL.md Step 4 (plus the extended
fields surfaced by flow-and-authenticity-checks.md section 2).
"""

from __future__ import annotations

import argparse
import json
import os
import re
import statistics
import subprocess
import sys
from collections import Counter
from pathlib import Path
from typing import Iterable

# -----------------------------------------------------------------------------
# Paths
# -----------------------------------------------------------------------------


def find_repo_root(start: Path) -> Path:
    """Resolve the repository root robustly.

    Order of resolution:
      1. $CLAUDE_PROJECT_DIR environment variable (set by Claude Code at runtime).
      2. Walk upward from `start` until a directory containing `.claude/` or a
         `CLAUDE.md` marker is found.
      3. Walk upward from this script's own location for the same markers.

    No hardcoded path-depth assumption -- the script lives at
    `.claude/skills/content-authenticity/scripts/X.py`, but discovery does not
    depend on that exact depth.
    """
    env_root = os.environ.get("CLAUDE_PROJECT_DIR")
    if env_root:
        p = Path(env_root).expanduser()
        if p.is_dir():
            return p.resolve()

    def _walk_up_for_marker(origin: Path) -> Path | None:
        origin = origin.resolve()
        for parent in [origin, *origin.parents]:
            if (parent / ".claude").is_dir() or (parent / "CLAUDE.md").is_file():
                return parent
        return None

    found = _walk_up_for_marker(start)
    if found:
        return found

    found = _walk_up_for_marker(Path(__file__))
    if found:
        return found

    # Last resort: the directory two levels above the skill dir, derived by
    # walking up from this file until we leave the `.claude/` subtree. This is
    # still marker-driven, not a fixed path-depth index.
    here = Path(__file__).resolve()
    for parent in here.parents:
        if parent.name == ".claude":
            return parent.parent
    return here.parent


REPO_ROOT = find_repo_root(Path(__file__))
SKILL_DIR = REPO_ROOT / ".claude" / "skills" / "content-authenticity"
AUTHENTICITY_CHECKLIST = REPO_ROOT / "docs" / "reference" / "shared" / "authenticity-checklist.md"
BRAND_VOICE_ROUTING = SKILL_DIR / "references" / "brand-voice-routing.md"

# -----------------------------------------------------------------------------
# Word-bank loader (parses authenticity-checklist.md)
# -----------------------------------------------------------------------------


def _split_tier_cell(cell: str) -> list[str]:
    """Split a tier-table cell on slashes / commas to extract individual terms."""
    cell = cell.strip().strip("`").strip("*")
    if not cell:
        return []
    # Strip parenthetical clarifications: "landscape (metaphor)" -> "landscape"
    cell = re.sub(r"\s*\([^)]*\)\s*", " ", cell).strip()
    # Split on / and , -- but only at the top level. Quote-blocks like
    # "enthusiastic greetings ("Hey there, savvy entrepreneurs!")" are
    # already collapsed by the paren-strip above.
    parts: list[str] = []
    for slash_part in cell.split("/"):
        for piece in slash_part.split(","):
            piece = piece.strip().strip('"').strip()
            if piece and len(piece) <= 80:
                parts.append(piece.lower())
    return parts


def load_word_banks(checklist_path: Path) -> tuple[list[str], list[str], list[str], list[str]]:
    """
    Parse Tier-0 / Tier-1 / Tier-2 / Tier-3 word banks from the
    canonical authenticity-checklist.md.

    Returns (tier_0, tier_1, tier_2, tier_3) as lists of lowercase terms.
    """
    if not checklist_path.exists():
        return [], [], [], []

    text = checklist_path.read_text(encoding="utf-8", errors="replace")

    # Tier headers
    sections: dict[str, list[str]] = {"0": [], "1": [], "2": [], "3": []}
    section_re = re.compile(r"^###\s+Tier-(\d)", re.MULTILINE)
    matches = list(section_re.finditer(text))

    for i, m in enumerate(matches):
        tier_num = m.group(1)
        start = m.end()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)
        block = text[start:end]
        # Capture markdown table rows (skip header + separator)
        for row_match in re.finditer(r"^\|([^|\n]+)\|([^|\n]+)\|([^|\n]+)\|?", block, re.MULTILINE):
            cells = [row_match.group(j) for j in (1, 2, 3) if row_match.group(j)]
            for cell in cells:
                lower = cell.strip().lower()
                if not lower or lower.startswith("-") or "word/phrase" in lower or "word" == lower:
                    continue
                if lower.startswith("avoid in social"):
                    continue
                # Tier-0 table format is "word | safer alternative | why"
                # Tier-1/2 tables are "word | word | word" all-payload
                # Tier-3 is "avoid | use instead" -- first column only
                if tier_num == "0":
                    sections[tier_num].extend(_split_tier_cell(cells[0]))
                    break
                elif tier_num == "3":
                    sections[tier_num].extend(_split_tier_cell(cells[0]))
                    break
                else:
                    sections[tier_num].extend(_split_tier_cell(cell))

    # Deduplicate while preserving order
    out: list[list[str]] = []
    for tier in ("0", "1", "2", "3"):
        seen: set[str] = set()
        deduped: list[str] = []
        for term in sections[tier]:
            term = term.strip()
            if not term or term in seen:
                continue
            # Skip obvious header / non-term artifacts
            if term in {"word", "phrase", "safer alternative", "why it's flagged"}:
                continue
            seen.add(term)
            deduped.append(term)
        out.append(deduped)

    return out[0], out[1], out[2], out[3]


# -----------------------------------------------------------------------------
# Brand-routing loader (parses brand-voice-routing.md section 3)
# -----------------------------------------------------------------------------


# Path to script-only threshold sidecar. Numeric em-dash and contraction
# thresholds live here, NOT in brand-voice-routing.md (which is auto-loaded
# by agents and would leak numbers into draft-time LLM context per the
# "any sort of metric becomes a target" failure mode). Keep numbers and
# briefing-time instructions separated on purpose.
BRAND_VOICE_THRESHOLDS = SKILL_DIR / "references" / "brand-voice-thresholds.json"


def load_brand_overrides(routing_path: Path, brand: str) -> dict:
    """
    Extract BRAND-LEVEL operational values from the script-only threshold
    sidecar (`brand-voice-thresholds.json`) + qualitative rules from
    `brand-voice-routing.md` section 3.

    Brand-level values are the per-brand defaults BEFORE per-content-type
    composition. The caller passes the result to `compose_effective_thresholds()`
    along with the content_type/platform to derive the actual `effective_*`
    values that drive QC verdicts.

    Numeric thresholds (em-dash density target, hard cap, contraction floor)
    are read from the JSON sidecar -- these are SCRIPT-ONLY and NOT surfaced
    in agent-facing files because exposing numbers to draft-time LLM context
    creates a "budget to fill" rather than a "ceiling to stay under" bias.

    Qualitative rules (em_dash_policy keyword, word_swaps, brand_specific_bans)
    are read from brand-voice-routing.md section 3 -- those are intentionally
    agent-readable as briefing-time guidance.

    Returns a dict with keys:
        em_dash_density_target_per_1k_words: float | None  (FROM JSON SIDECAR)
        em_dash_hard_cap_per_page: int | None              (FROM JSON SIDECAR)
        contraction_floor_pct_default: float | None        (FROM JSON SIDECAR)
        contraction_floor_pct_all_values: list[float] | None (DIAGNOSTIC -- FROM JSON)
        em_dash_policy: str | None                         (FROM brand-voice-routing.md, qualitative)
        word_swaps: list[(from, to)]                       (FROM brand-voice-routing.md)
        brand_specific_bans: list[str]                     (FROM brand-voice-routing.md)
        notes: list[str]                                   (any runtime caveats)

    Best-effort. If the brand has no block in the sidecar, the script falls
    back to the JSON sidecar's "default" block, then to qualitative-keyword
    inference from brand-voice-routing.md.
    """
    overrides: dict = {
        "em_dash_density_target_per_1k_words": None,
        "em_dash_hard_cap_per_page": None,
        "contraction_floor_pct_default": None,
        "contraction_floor_pct_all_values": None,
        "em_dash_policy": None,
        "word_swaps": [],
        "brand_specific_bans": [],
        "notes": [],
    }

    # ---- Load numeric thresholds from JSON sidecar ----
    brand_lower = brand.lower()
    if BRAND_VOICE_THRESHOLDS.exists():
        try:
            sidecar = json.loads(BRAND_VOICE_THRESHOLDS.read_text(encoding="utf-8", errors="replace"))
            by_brand = sidecar.get("thresholds_by_brand", {})
            brand_block = by_brand.get(brand_lower)
            if not brand_block:
                # Fall back to the generic "default" profile and note it.
                brand_block = by_brand.get("default", {})
                if brand_block:
                    overrides["notes"].append(
                        f"brand-voice-thresholds.json: no block for brand '{brand_lower}'; "
                        f"using 'default' profile"
                    )
            if brand_block:
                overrides["em_dash_density_target_per_1k_words"] = brand_block.get("em_dash_density_target_per_1k_words")
                overrides["em_dash_hard_cap_per_page"] = brand_block.get("em_dash_hard_cap_per_page")
                overrides["contraction_floor_pct_default"] = brand_block.get("contraction_floor_pct_default")
                overrides["contraction_floor_pct_all_values"] = brand_block.get("contraction_floor_pct_all_values")
                overrides["em_dash_policy"] = brand_block.get("em_dash_policy")
            else:
                overrides["notes"].append(
                    "brand-voice-thresholds.json: no usable threshold block (no brand match, no default)"
                )
        except (json.JSONDecodeError, OSError) as exc:
            overrides["notes"].append(
                f"brand-voice-thresholds.json could not be parsed ({exc}); falling back to regex"
            )

    if not routing_path.exists():
        overrides["notes"].append(f"brand-voice-routing.md not found at {routing_path}")
        return overrides

    text = routing_path.read_text(encoding="utf-8", errors="replace")

    # Locate the brand's qualitative override section. The generic routing doc
    # uses a single "Per-Brand Override Values" section keyed by brand slug in a
    # heading like "### default" or "### <your-brand>". If no per-brand heading
    # matches, fall back to the whole section-3 block.
    brand_lower = brand.lower()
    section = text
    heading_re = re.compile(
        r"^###\s*(?:3\.\d+\s+)?" + re.escape(brand_lower) + r"\b", re.IGNORECASE | re.MULTILINE
    )
    section_match = heading_re.search(text)
    if section_match:
        sec_start = section_match.end()
        end_match = re.search(r"^###\s|^##\s", text[sec_start:], re.MULTILINE)
        sec_end = sec_start + (end_match.start() if end_match else len(text) - sec_start)
        section = text[sec_start:sec_end]

    # Em-dash policy keyword (qualitative -- read from brand-voice-routing.md
    # for the QC report's REASONED section header). The numeric thresholds
    # come from the JSON sidecar (loaded above). The keyword-derived defaults
    # below are FALLBACK only -- they fire when the JSON sidecar didn't
    # populate the values.
    em_dash_row = re.search(r"Em-dash\s+policy.*?\|\s*\*\*([^*]+)\*\*", section, re.IGNORECASE | re.DOTALL)
    if em_dash_row and not overrides["em_dash_policy"]:
        overrides["em_dash_policy"] = em_dash_row.group(1).strip().upper()

    # FALLBACK numeric inference from the qualitative policy keyword. Only fires
    # if the JSON sidecar is missing / unparseable.
    if overrides["em_dash_density_target_per_1k_words"] is None:
        policy = overrides.get("em_dash_policy") or ""
        if "HARD BAN" in policy or "HARD-BAN" in policy:
            overrides["em_dash_density_target_per_1k_words"] = 0.0
            overrides["em_dash_hard_cap_per_page"] = 0
        elif "RARE" in policy:
            overrides["em_dash_density_target_per_1k_words"] = 3.0
            overrides["em_dash_hard_cap_per_page"] = 1
        elif "NEAR-ZERO" in policy or "MINIMAL" in policy:
            overrides["em_dash_density_target_per_1k_words"] = 3.0
            overrides["em_dash_hard_cap_per_page"] = 0

    if overrides["em_dash_hard_cap_per_page"] is None:
        cap_row = re.search(r"(?:<=|hard\s+cap[^|]*?)(\d+)\s*per\s*page", section, re.IGNORECASE | re.DOTALL)
        if cap_row:
            overrides["em_dash_hard_cap_per_page"] = int(cap_row.group(1))

    # Contraction floor -- JSON sidecar wins; regex fires ONLY as fallback when
    # JSON didn't populate the values. The contraction-floor row remains in
    # brand-voice-routing.md as qualitative briefing-time guidance.
    if overrides["contraction_floor_pct_default"] is None or overrides["contraction_floor_pct_all_values"] is None:
        contraction_row = re.search(r"Contraction\s+floor[^\n]*", section, re.IGNORECASE)
        if contraction_row:
            row_text = contraction_row.group(0)
            pcts = [float(m.group(1)) for m in re.finditer(r"(?:>=|>|<)\s*(\d+(?:\.\d+)?)\s*%", row_text)]
            if pcts:
                if overrides["contraction_floor_pct_default"] is None:
                    overrides["contraction_floor_pct_default"] = min(pcts)
                if overrides["contraction_floor_pct_all_values"] is None:
                    overrides["contraction_floor_pct_all_values"] = sorted(set(pcts))

    # Word swaps (Tier-2 enforcement) -- extract `from` -> `to` pairs from prose
    swaps_row = re.search(r"Word\s+swaps[^|]*\|([^|]+)\|", section, re.IGNORECASE | re.DOTALL)
    if swaps_row:
        swap_text = swaps_row.group(1)
        # Patterns like: "Replace `leverage` with `use / apply / draw on`"
        for m in re.finditer(
            r"`?(?:Replace\s+)?([A-Za-z][A-Za-z\- ]*?)`?\s+(?:with|over)\s+`?([A-Za-z][A-Za-z\-/ ,]*?)`?(?:[;.,]|$)",
            swap_text,
        ):
            src = m.group(1).strip().lower()
            dst = m.group(2).strip().lower()
            if src and dst and len(src) < 30 and len(dst) < 60:
                overrides["word_swaps"].append((src, dst))

    # Brand-specific bans
    bans_row = re.search(r"Brand-specific\s+bans[^|]*\|([^|]+)\|", section, re.IGNORECASE | re.DOTALL)
    if bans_row:
        bans_text = bans_row.group(1)
        for m in re.finditer(r"`([^`]+)`", bans_text):
            term = m.group(1).strip().lower()
            if term and len(term) < 60:
                overrides["brand_specific_bans"].append(term)

    return overrides


# -----------------------------------------------------------------------------
# Effective-threshold composition (per-brand x per-content-type)
# -----------------------------------------------------------------------------

# Per-brand x per-content-type contraction floor + aggregation window.
# Ships with a single generic "default" brand profile. Add your own brands by
# extending these tables (keep the script and brand-voice-thresholds.json in
# sync when you do).
#
# Key: (brand_lower, content_type_lower) -- falls back to (brand_lower, "*") if
# specific content_type not listed, then to ("default", "*"), then to the
# brand-level default parsed from the sidecar.
#
# Each value: {"floor_pct": float, "window": str}
CONTRACTION_THRESHOLDS: dict[tuple[str, str], dict] = {
    # Generic default profile. Conversational floor of 4% for most prose;
    # lower (2%) for formal long-form (proposal / dossier / deck / case study);
    # instructional content uses a 2% per-module floor.
    ("default", "blog-post"): {"floor_pct": 4.0, "window": "per-post"},
    ("default", "newsletter"): {"floor_pct": 4.0, "window": "per-issue"},
    ("default", "email"): {"floor_pct": 4.0, "window": "per-email"},
    ("default", "client-email"): {"floor_pct": 4.0, "window": "per-email"},
    ("default", "linkedin-feed"): {"floor_pct": 4.0, "window": "per-post"},
    ("default", "linkedin-long-form"): {"floor_pct": 4.0, "window": "piece-total"},
    ("default", "linkedin-carousel"): {"floor_pct": 4.0, "window": "per-slide"},
    ("default", "x-post"): {"floor_pct": 4.0, "window": "per-post"},
    ("default", "x-thread"): {"floor_pct": 4.0, "window": "thread-aggregate"},
    ("default", "x-long-form-article"): {"floor_pct": 4.0, "window": "article-total"},
    ("default", "multi-page-dossier"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "build-dossier"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "deck"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "client-proposal"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "lead-magnet"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "case-study"): {"floor_pct": 2.0, "window": "piece-total"},
    ("default", "client-communication"): {"floor_pct": 4.0, "window": "per-piece"},
    ("default", "pathway-lesson"): {"floor_pct": 2.0, "window": "per-module"},
    ("default", "founder-bio"): {"floor_pct": 4.0, "window": "piece-total"},
    ("default", "*"): {"floor_pct": 4.0, "window": "per-piece"},
}


# Per-brand x per-content-type em-dash density target (per 1,000 words).
# The TIGHTER (lower) value wins when brand-level and content-type-level
# both apply. Ships with a single generic "default" profile that treats
# em-dashes as DEFAULT-ZERO (earn each use) rather than a hard ban.
EM_DASH_DENSITY_THRESHOLDS: dict[tuple[str, str], dict] = {
    # Generic default profile. Short-form (social, email) targets zero;
    # long-form prose tolerates a light density with per-instance discrimination;
    # multi-page artifacts get a per-page hard cap.
    ("default", "x-post"): {"density_per_1k": 0.0, "hard_cap_per_page": 0},
    ("default", "x-thread"): {"density_per_1k": 0.0, "hard_cap_per_page": 0},
    ("default", "x-long-form-article"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
    ("default", "linkedin-feed"): {"density_per_1k": 0.0, "hard_cap_per_page": 0},
    ("default", "linkedin-long-form"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
    ("default", "linkedin-carousel"): {"density_per_1k": 0.0, "hard_cap_per_page": 0},
    ("default", "email"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
    ("default", "client-email"): {"density_per_1k": 0.0, "hard_cap_per_page": 0},
    ("default", "blog-post"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
    ("default", "multi-page-dossier"): {"density_per_1k": 3.0, "hard_cap_per_page": 1},
    ("default", "build-dossier"): {"density_per_1k": 3.0, "hard_cap_per_page": 1},
    ("default", "deck"): {"density_per_1k": 3.0, "hard_cap_per_page": 1},
    ("default", "client-proposal"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
    ("default", "lead-magnet"): {"density_per_1k": 3.0, "hard_cap_per_page": 1},
    ("default", "*"): {"density_per_1k": 1.0, "hard_cap_per_page": None},
}


def compose_effective_thresholds(
    brand: str,
    content_type: str,
    platform: str,
    brand_overrides: dict,
) -> dict:
    """
    Compose effective (operative) threshold values from brand-level overrides
    PLUS per-content-type modifiers.

    Returns:
        effective_em_dash_target_per_1k_words: float
            The OPERATIVE density target. Tighter of brand x content-type wins.
        effective_em_dash_hard_cap_per_page: int | None
            Per-page hard cap (multi-page artifacts) -- content-type-specific.
        effective_contraction_floor_pct: float
            The OPERATIVE floor for this brand x content-type pair.
        contraction_aggregation_window: str
            Where the floor is applied (per-post / thread-aggregate / article-total /
            piece-total / per-email / per-module / per-slide / per-issue).
        composition_notes: list[str]
            Brief notes on how each effective value was derived.

    Fallback behavior:
        - If (brand, content_type) is not in the lookup tables, falls back to
          (brand, "*"), then ("default", content_type), then ("default", "*").
        - If still unresolved, falls back to the brand_overrides values parsed
          from the sidecar.
        - Emits a composition_notes entry whenever fallback fires.
    """
    brand_l = brand.lower()
    ct_l = content_type.lower()
    notes: list[str] = []

    def _lookup(table: dict[tuple[str, str], dict]) -> tuple[dict | None, str]:
        """Return (row, how) trying (brand,ct) -> (brand,*) -> (default,ct) -> (default,*)."""
        if (brand_l, ct_l) in table:
            return table[(brand_l, ct_l)], "exact"
        if (brand_l, "*") in table:
            return table[(brand_l, "*")], f"({brand_l}, *) brand-default"
        if ("default", ct_l) in table:
            return table[("default", ct_l)], f"(default, {ct_l})"
        if ("default", "*") in table:
            return table[("default", "*")], "(default, *)"
        return None, "none"

    # ---- Contraction floor + aggregation window ----
    c_val, how = _lookup(CONTRACTION_THRESHOLDS)
    if c_val:
        floor_pct = c_val["floor_pct"]
        window = c_val["window"]
        if how != "exact":
            notes.append(
                f"contraction floor: no explicit ({brand_l}, {ct_l}) row; using {how} "
                f"= {floor_pct}% {window}"
            )
    else:
        floor_pct = brand_overrides.get("contraction_floor_pct_default") or 4.0
        window = "per-piece"
        notes.append(
            f"contraction floor: no composition row; using brand-overrides default "
            f"{floor_pct}% per-piece"
        )

    # ---- Em-dash density target + per-page hard cap ----
    e_val, how = _lookup(EM_DASH_DENSITY_THRESHOLDS)
    if e_val:
        ct_density = e_val["density_per_1k"]
        ct_cap = e_val["hard_cap_per_page"]
        if how != "exact":
            notes.append(
                f"em-dash density: no explicit ({brand_l}, {ct_l}) row; using {how} "
                f"= {ct_density}/1k"
            )
    else:
        ct_density = brand_overrides.get("em_dash_density_target_per_1k_words")
        ct_cap = brand_overrides.get("em_dash_hard_cap_per_page")
        notes.append(
            f"em-dash density: no composition row; using brand-overrides parsed "
            f"value {ct_density}/1k"
        )

    # Tighter wins when both brand-level and content-type-level apply
    brand_density = brand_overrides.get("em_dash_density_target_per_1k_words")
    if brand_density is not None and ct_density is not None:
        if brand_density < ct_density:
            notes.append(
                f"em-dash density: brand-level {brand_density}/1k tighter than "
                f"content-type {ct_density}/1k; tighter wins"
            )
            ct_density = brand_density
    elif ct_density is None and brand_density is not None:
        ct_density = brand_density

    brand_cap = brand_overrides.get("em_dash_hard_cap_per_page")
    if brand_cap is not None and ct_cap is not None:
        if brand_cap < ct_cap:
            notes.append(
                f"em-dash hard cap: brand-level {brand_cap}/page tighter than "
                f"content-type {ct_cap}/page; tighter wins"
            )
            ct_cap = brand_cap
    elif ct_cap is None and brand_cap is not None:
        ct_cap = brand_cap

    return {
        "effective_em_dash_target_per_1k_words": ct_density,
        "effective_em_dash_hard_cap_per_page": ct_cap,
        "effective_contraction_floor_pct": floor_pct,
        "contraction_aggregation_window": window,
        "composition_notes": notes,
    }


# -----------------------------------------------------------------------------
# Frontmatter + content extraction
# -----------------------------------------------------------------------------


def split_frontmatter(text: str) -> tuple[dict, str, int]:
    """
    If text starts with `---\n...\n---\n`, parse YAML-ish frontmatter (key: value lines
    only -- we don't need full YAML) and return (frontmatter_dict, body, body_start_line).

    body_start_line is the 1-indexed line where the body begins (after closing ---).
    """
    if not text.startswith("---\n"):
        return {}, text, 1

    end = text.find("\n---\n", 4)
    if end == -1:
        return {}, text, 1

    fm_block = text[4:end]
    body = text[end + 5 :]
    body_start_line = text[: end + 5].count("\n") + 1

    fm: dict = {}
    for line in fm_block.splitlines():
        m = re.match(r"^([A-Za-z_][A-Za-z0-9_-]*)\s*:\s*(.*)$", line)
        if m:
            key = m.group(1).strip()
            val = m.group(2).strip().strip("'\"")
            fm[key] = val
    return fm, body, body_start_line


def determine_baseline_mode(
    filepath: Path | None,
    frontmatter: dict,
    override: str | None,
) -> tuple[str, dict]:
    """
    Determine pre/post baseline mode per brand-voice-routing's grandfather rule.

    Collects ALL available signals first, then applies explicit precedence:
        1. CLI --baseline override (operator explicit decision)
        2. Frontmatter `qc_baseline:` explicit value (author explicit decision)
        3. ANY pre-baseline signal fires (frontmatter date < BASELINE_DATE OR
           git first-commit-time < BASELINE_DATE) -> pre-baseline
        4. Default -> post-baseline

    The baseline date is configurable via the QC_BASELINE_DATE environment
    variable (ISO YYYY-MM-DD); when unset, no date pre-dates it, so every piece
    defaults to post-baseline (hard verdicts). Set it to the date you adopt this
    measurement floor if you want to grandfather older content into advisory mode.

    Returns (baseline_mode, signals_dict) where signals_dict captures every
    signal that was inspected, which fired, and which won. The skill emits
    this under `baseline_detection_signals` for traceability.
    """
    baseline_date = os.environ.get("QC_BASELINE_DATE", "0000-00-00")
    pre_label = f"pre-{baseline_date}"
    post_label = f"post-{baseline_date}"
    signals: dict = {
        "baseline_date": baseline_date,
        "cli_override": override,
        "frontmatter_qc_baseline": None,
        "frontmatter_dates": {},  # field -> ISO date string
        "git_first_commit_date": None,
        "fired": [],  # list of signal names that indicate pre-baseline
        "winner": None,  # which signal decided
        "decision": None,  # final baseline_mode
    }

    # ---- Collect all signals (no decision yet) ----

    # Frontmatter qc_baseline
    fm_baseline = frontmatter.get("qc_baseline", "").strip().lower()
    if fm_baseline:
        signals["frontmatter_qc_baseline"] = fm_baseline

    # Frontmatter date-bearing fields
    for key in ("created", "date", "published", "target_publish_date"):
        v = frontmatter.get(key, "").strip()
        if v and re.match(r"^\d{4}-\d{2}-\d{2}", v):
            signals["frontmatter_dates"][key] = v[:10]

    # Git log first-commit-date
    if filepath and filepath.exists():
        try:
            res = subprocess.run(
                ["git", "log", "--diff-filter=A", "--follow", "--format=%cs", "--", str(filepath)],
                cwd=REPO_ROOT,
                capture_output=True,
                text=True,
                timeout=5,
            )
            dates = [d.strip() for d in res.stdout.splitlines() if d.strip()]
            if dates:
                # The LAST entry is the oldest (chronologically first) add commit.
                signals["git_first_commit_date"] = dates[-1]
        except (subprocess.TimeoutExpired, FileNotFoundError, OSError):
            pass

    # ---- Apply precedence ----

    # 1. CLI override wins outright
    if override:
        signals["winner"] = "cli_override"
        signals["decision"] = override
        if override.startswith("pre-"):
            signals["fired"].append("cli_override")
        return override, signals

    # 2. Frontmatter qc_baseline explicit value wins next
    if fm_baseline in (pre_label, post_label):
        signals["winner"] = "frontmatter_qc_baseline"
        signals["decision"] = fm_baseline
        if fm_baseline == pre_label:
            signals["fired"].append("frontmatter_qc_baseline")
        return fm_baseline, signals

    # 3. ANY pre-baseline signal -> pre-baseline
    pre_signals_fired: list[str] = []
    for key, date_str in signals["frontmatter_dates"].items():
        if date_str < baseline_date:
            pre_signals_fired.append(f"frontmatter_dates.{key}")
    if signals["git_first_commit_date"] and signals["git_first_commit_date"] < baseline_date:
        pre_signals_fired.append("git_first_commit_date")

    if pre_signals_fired:
        signals["fired"].extend(pre_signals_fired)
        signals["winner"] = pre_signals_fired[0]
        signals["decision"] = pre_label
        return pre_label, signals

    # 4. Default conservatively to post-baseline (hard verdicts)
    signals["winner"] = "default"
    signals["decision"] = post_label
    return post_label, signals


# -----------------------------------------------------------------------------
# Measurement helpers
# -----------------------------------------------------------------------------


# A loose stopword list for invented-vocabulary detection. Standard English
# high-frequency words; we exclude these from "invented vocab" candidates.
STOPWORDS: set[str] = {
    "the", "a", "an", "and", "or", "but", "if", "in", "on", "at", "to", "for",
    "of", "is", "are", "was", "were", "be", "been", "being", "have", "has",
    "had", "do", "does", "did", "will", "would", "could", "should", "may",
    "might", "must", "can", "this", "that", "these", "those", "i", "you",
    "he", "she", "it", "we", "they", "me", "him", "her", "us", "them",
    "my", "your", "his", "its", "our", "their", "what", "which", "who",
    "whom", "whose", "where", "when", "why", "how", "as", "so", "than",
    "with", "from", "by", "about", "into", "out", "up", "down", "over",
    "under", "again", "further", "then", "once", "here", "there", "all",
    "any", "both", "each", "few", "more", "most", "other", "some", "such",
    "no", "nor", "not", "only", "own", "same", "very", "just", "also",
    "well", "way", "make", "made", "go", "going", "get", "got", "see",
    "saw", "say", "said", "know", "knew", "think", "thought", "take",
    "took", "come", "came", "want", "wanted", "use", "used", "look",
    "looked", "now", "every", "still", "yet", "even", "much", "many",
    "lot", "let", "lets", "thing", "things", "one", "two", "three",
    "first", "second", "third", "last", "next", "back", "before", "after",
    "while", "during", "between", "without", "within", "around", "through",
    "because", "since", "though", "although", "however", "instead", "anyway",
    "really", "actually", "probably", "maybe", "perhaps", "almost", "rather",
    "quite", "pretty", "kind", "sort", "ever", "never", "always", "sometimes",
    "often", "usually", "today", "tomorrow", "yesterday", "year", "years",
    "week", "weeks", "day", "days", "month", "months", "time", "times",
    "people", "person", "work", "works", "working", "worked", "build",
    "built", "building", "builds", "system", "systems", "tool", "tools",
    "model", "models", "data", "case", "cases", "team", "teams", "user",
    "users", "name", "named", "names", "right", "real", "true", "wrong",
    "good", "bad", "new", "old", "high", "low", "big", "small", "long",
    "short", "less", "least", "different", "same", "yes", "ok", "okay",
    "post", "posts", "page", "pages", "piece", "pieces", "line", "lines",
    "above", "below", "later", "earlier", "going", "gonna", "wanna",
    "either", "neither", "via", "per", "across", "along", "among",
    "another", "off", "onto", "upon", "beside", "beyond", "near", "throughout",
    "feel", "felt", "feels", "give", "gave", "given", "gives", "find",
    "found", "finds", "show", "showed", "shown", "shows", "shipped", "ship",
    "ships", "running", "runs", "ran", "run", "set", "sets", "setting",
    "saw", "seeing", "seems", "seemed", "becomes", "became", "become",
    "becoming", "needs", "needed", "need", "ask", "asked", "asks", "tell",
    "told", "tells", "telling", "post", "writing", "wrote", "writes",
    "needs", "lab", "weeks", "months", "operator", "operators",
}


def measure_word_hits(body: str, body_start_line: int, banks: dict[str, list[str]]) -> dict:
    """
    Count occurrences of each Tier-0/1/2/3 term in body. Returns
    a dict with tier_0_hits, tier_1_hits, tier_2_hits, tier_3_hits.

    Matching is case-insensitive, word-boundary aware. Multi-word phrases
    matched as whole phrases.
    """
    lines = body.split("\n")
    body_lower_lines = [ln.lower() for ln in lines]

    def find_hits(terms: list[str]) -> list[dict]:
        hits: list[dict] = []
        for term in terms:
            term_l = term.lower().strip()
            if not term_l:
                continue
            # Use word-boundary regex for single-word terms
            if " " in term_l or "-" in term_l:
                # phrase match -- escape regex specials
                pattern = re.compile(r"(?<![A-Za-z])" + re.escape(term_l) + r"(?![A-Za-z])")
            else:
                pattern = re.compile(r"\b" + re.escape(term_l) + r"\b")
            count = 0
            line_hits: list[int] = []
            for i, ln in enumerate(body_lower_lines):
                m = pattern.findall(ln)
                if m:
                    count += len(m)
                    line_hits.append(body_start_line + i)
            if count > 0:
                hits.append({"word": term, "count": count, "lines": line_hits})
        return hits

    return {
        "tier_0_hits": find_hits(banks["tier_0"]),
        "tier_1_hits": find_hits(banks["tier_1"]),
        "tier_2_hits": find_hits(banks["tier_2"]),
        "tier_3_hits": find_hits(banks["tier_3"]),
    }


def measure_punctuation(body: str) -> dict:
    """
    Count em-dashes, en-dashes, double-hyphens, semicolons.

    Em-dashes counted as actual unicode em-dash (—, U+2014) AND HTML entity (&mdash;).
    Double-hyphens counted as `--` (with negative lookaround so we don't double-count em-dashes
    that some editors render as `--`).
    """
    em_dash_count = body.count("—") + len(re.findall(r"&mdash;", body, re.IGNORECASE))
    en_dash_count = body.count("–") + len(re.findall(r"&ndash;", body, re.IGNORECASE))
    # Double-hyphen: literal `--` only. Exclude markdown HR (`---` on a line by itself).
    body_for_dh = re.sub(r"^---\s*$", "", body, flags=re.MULTILINE)
    double_hyphen_count = len(re.findall(r"(?<!-)--(?!-)", body_for_dh))
    semicolon_count = body.count(";")

    return {
        "em_dash_count": em_dash_count,
        "en_dash_count": en_dash_count,
        "double_hyphen_count": double_hyphen_count,
        "semicolon_count": semicolon_count,
    }


def measure_contractions(body: str) -> tuple[int, float, int]:
    """
    Count contractions and compute contraction rate as % of content words.

    Accepts both ASCII apostrophe (`'`, U+0027) AND Unicode typographic
    apostrophe (U+2019). Markdown editors, autocorrect, and copy/paste
    from rich-text sources frequently substitute U+2019. Counting only ASCII
    would silently return zero on Unicode-apostrophe content.

    Returns (contraction_count, contraction_rate_pct, word_count).
    """
    contraction_re = re.compile(
        r"\b[A-Za-z]+['’](?:s|re|ve|ll|d|m|t)\b",
        re.IGNORECASE,
    )
    contractions = contraction_re.findall(body)
    contraction_count = len(contractions)
    word_re = re.compile(r"\b[A-Za-z]+(?:['’][A-Za-z]+)?\b")
    word_count = len(word_re.findall(body))
    contraction_rate = (contraction_count / word_count * 100.0) if word_count else 0.0
    return contraction_count, round(contraction_rate, 4), word_count


def split_sentences(body: str) -> list[str]:
    """Split body into sentences on . / ! / ? not inside quotes or parens."""
    cleaned = re.sub(r"^#+\s.*$", "", body, flags=re.MULTILINE)  # headers
    cleaned = re.sub(r"^[-*]\s+", "", cleaned, flags=re.MULTILINE)  # bullets
    cleaned = re.sub(r"`[^`]*`", "", cleaned)  # inline code
    cleaned = re.sub(r"```[\s\S]*?```", "", cleaned)  # code blocks
    cleaned = re.sub(r"^\|.*$", "", cleaned, flags=re.MULTILINE)  # markdown tables
    cleaned = re.sub(r"https?://\S+", "", cleaned)  # URLs
    cleaned = re.sub(r"\s+", " ", cleaned).strip()

    parts = re.split(r"(?<=[.!?])\s+(?=[A-Z\"\'])", cleaned)
    return [p.strip() for p in parts if p.strip() and len(p.strip()) >= 3]


def measure_sentence_variance(body: str, is_long_form: bool) -> dict:
    """Compute sentence-length mean / stdev and emit low_variance flag per tier-s section 2.3."""
    sentences = split_sentences(body)
    lengths = [len(re.findall(r"\b\w+\b", s)) for s in sentences if s]
    if len(lengths) < 3:
        return {
            "sentence_count": len(lengths),
            "sentence_length_mean": None,
            "sentence_length_stdev": None,
            "sentence_length_flag": "insufficient_sample",
        }
    mean = statistics.mean(lengths)
    stdev = statistics.stdev(lengths) if len(lengths) >= 2 else 0.0

    stdev_threshold = 8.0 if is_long_form else 5.0
    flag = "low_variance" if stdev < stdev_threshold else "ok"
    if 14 <= mean <= 22 and stdev < stdev_threshold:
        flag = "low_variance_metronomic"

    return {
        "sentence_count": len(lengths),
        "sentence_length_mean": round(mean, 2),
        "sentence_length_stdev": round(stdev, 2),
        "sentence_length_flag": flag,
    }


# Antithesis patterns per tier-s section 2.1.
#
# Some patterns are LINE-SCOPED (sentence-internal antithesis); others are
# CROSS-SENTENCE (negation in one sentence, affirmation in the next). The
# `scope` field tells the matcher which body slice to apply the pattern to.
ANTITHESIS_PATTERNS: list[tuple[str, re.Pattern, str]] = [
    ("it's not X, it's Y", re.compile(
        r"\bit\s*('s|\s+is)\s+not\s+[^.!?]{1,80}?[,;—–-]+\s*it\s*('s|\s+is)\s+",
        re.IGNORECASE,
    ), "line"),
    ("not just X, Y", re.compile(
        r"\bnot\s+just\s+\w+[^.!?]{0,80}?[,;—–-]+\s*(it\s+is|it's|but|—)\s+",
        re.IGNORECASE,
    ), "line"),
    ("isn't just X, Y", re.compile(
        r"\bisn't\s+just\s+\w+[^.!?]{0,80}?[,;—–-]+\s*",
        re.IGNORECASE,
    ), "line"),
    ("X, not Y", re.compile(
        r"\b\w+\s*,\s*not\s+\w+(?:\s|[.!?,;])",
        re.IGNORECASE,
    ), "line"),
    ("X is not Y, it is Z", re.compile(
        r"\b\w+\s+(is|are|was|were)\s+not\s+[^.!?]{1,80}?[.,;—–-]+\s*(it|they)\s+(is|are|was|were)\s+",
        re.IGNORECASE,
    ), "line"),
    ("forget X; this is about Y", re.compile(
        r"\bforget\s+\w+[;.,]?\s*(this\s+is\s+about|the\s+real|the\s+actual)\s+",
        re.IGNORECASE,
    ), "line"),
    # Cross-sentence "It is not ... . It is ..."
    ("it is not X. It is Y (cross-sentence)", re.compile(
        r"\b[Ii]t\s+(?:is|was)\s+not\s+[^.!?]{1,200}?[.!?][\"'”’]?\s+[Ii]t\s+(?:is|was)\s+",
    ), "body"),
    # Steelman + negation: "still ... but ... not ..."
    ("still X but Y not Z (steelman + negation)", re.compile(
        r"\b(?:are|were|is|was|feel|felt)\s+still\s+\w+[^.!?]{1,160}?[.!?]?\s+but\s+[^.!?]{1,80}?\bis\s+not\b",
        re.IGNORECASE,
    ), "body"),
    # Qualifier + negation: "X alone is not Y"
    ("X alone is not Y (qualifier + negation)", re.compile(
        r"\b\w+\s+alone\s+(?:is|are|was|were)\s+not\s+\w+",
        re.IGNORECASE,
    ), "line"),
    # Cross-sentence demonstrative negation: "That's not X. It's Y."
    ("that's not X. It's Y (cross-sentence demonstrative)", re.compile(
        r"\b(?:[Tt]hat|[Tt]his|[Ww]hat)\s*(?:'s|\s+is|\s+was)\s+not\s+[^.!?]{1,200}?[.!?][\"'”’]?\s+(?:[Ii]t|[Tt]hat|[Tt]his)\s*(?:'s|\s+is|\s+was)\s+",
    ), "body"),
    # NOTE: an "instead of X, Y (inversion)" pattern was considered and REJECTED
    # for precision -- it counted ordinary substitution clauses as antithesis.
    # The strict X-not-Y form plus the cross-sentence patterns above carry recall.
]


def _line_number_for_match(body: str, body_start_line: int, match_start: int) -> int:
    """Convert a body offset to an absolute 1-indexed line number."""
    return body_start_line + body[:match_start].count("\n")


def measure_antithesis(body: str, body_start_line: int) -> list[dict]:
    """
    Count antithesis-pattern hits with line numbers.

    Line-scoped patterns iterate line-by-line (cheap, line-accurate).
    Body-scoped patterns scan the full body to catch cross-sentence forms
    that span paragraph breaks; line numbers are derived from match offsets.
    """
    lines = body.split("\n")
    out: list[dict] = []
    for name, pattern, scope in ANTITHESIS_PATTERNS:
        line_hits: list[int] = []
        total = 0
        if scope == "line":
            for i, ln in enumerate(lines):
                m = pattern.findall(ln)
                if m:
                    total += len(m)
                    line_hits.append(body_start_line + i)
        else:  # scope == "body"
            for m in pattern.finditer(body):
                total += 1
                line_hits.append(_line_number_for_match(body, body_start_line, m.start()))
        if total > 0:
            out.append({"pattern": name, "count": total, "lines": line_hits})
    return out


# Tricolon detection per tier-s section 2.2: three-item lists "A, B, and C"
TRICOLON_RE = re.compile(
    r"\b(\w[\w\- ]{1,40}?),\s+(\w[\w\- ]{1,40}?),\s+and\s+(\w[\w\- ]{1,40}?)(?=[.!?,;]|\s+(?:[a-z]|$))",
    re.IGNORECASE,
)


def measure_tricolons(body: str) -> int:
    """Count three-item list-of-three constructions."""
    cleaned = re.sub(r"^\|.*$", "", body, flags=re.MULTILINE)
    cleaned = re.sub(r"https?://\S+", "", cleaned)
    return len(TRICOLON_RE.findall(cleaned))


# Hedging template blocklist per tier-s section 2.4 (density-conditional)
HEDGING_TEMPLATES: list[str] = [
    "while there are certainly benefits",
    "this is just one approach among many",
    "it's important to note that",
    "it is important to note that",
    "it's worth noting that",
    "it is worth noting that",
    "of course, your mileage may vary",
    "your mileage may vary",
    "in today's rapidly evolving landscape",
    "in today's fast-paced",
    "needless to say",
]


def measure_hedging_templates(body: str, body_start_line: int) -> list[dict]:
    lines = body.split("\n")
    out: list[dict] = []
    body_lower_lines = [ln.lower() for ln in lines]
    for tmpl in HEDGING_TEMPLATES:
        line_hits: list[int] = []
        total = 0
        for i, ln in enumerate(body_lower_lines):
            c = ln.count(tmpl)
            if c:
                total += c
                line_hits.append(body_start_line + i)
        if total > 0:
            out.append({"phrase": tmpl, "count": total, "lines": line_hits})
    return out


# Resolution-closer opener detection (tier-s section 2.5)
RESOLUTION_OPENERS: list[str] = [
    "ultimately,",
    "in conclusion,",
    "to summarize,",
    "to sum up,",
    "at the end of the day,",
    "the takeaway is",
    "in summary,",
    "all in all,",
]


def detect_resolution_closer(body: str) -> tuple[bool, int | None]:
    """
    Check whether the final paragraph opens with a resolution-closer template phrase.
    Returns (detected, line_number).
    """
    cleaned = re.sub(r"```[\s\S]*?```", "", body)
    paragraphs = [p.strip() for p in cleaned.split("\n\n") if p.strip()]
    if not paragraphs:
        return False, None

    last_para = paragraphs[-1].lower()
    word_count = len(re.findall(r"\w+", last_para))
    if word_count < 5:
        if len(paragraphs) >= 2:
            last_para = paragraphs[-2].lower()
        else:
            return False, None

    for opener in RESOLUTION_OPENERS:
        if last_para.startswith(opener):
            line_no = body.lower().rfind(opener)
            line_count = body[:line_no].count("\n") if line_no >= 0 else None
            return True, (line_count + 1 if line_count is not None else None)
    return False, None


# LinkedIn template-opener formulas (zero-tolerance for LinkedIn, generally flagged)
LINKEDIN_TEMPLATE_OPENERS: list[str] = [
    "i'm humbled to share",
    "i am humbled to share",
    "excited to announce i just",
    "excited to announce that",
    "i'm excited to announce",
    "i am excited to announce",
    "grateful to have",
    "i'm grateful to",
    "i am grateful to",
    "thrilled to share",
    "i'm thrilled to",
]


def measure_linkedin_template_openers(body: str, body_start_line: int) -> list[dict]:
    """Count LinkedIn template-opener formulas with line numbers."""
    lines = body.split("\n")
    out: list[dict] = []
    body_lower_lines = [ln.lower() for ln in lines]
    for tmpl in LINKEDIN_TEMPLATE_OPENERS:
        line_hits: list[int] = []
        total = 0
        for i, ln in enumerate(body_lower_lines):
            c = ln.count(tmpl)
            if c:
                total += c
                line_hits.append(body_start_line + i)
        if total > 0:
            out.append({"phrase": tmpl, "count": total, "lines": line_hits})
    return out


# First-person operator verbs per flow-and-authenticity section 2.
# First-person evidentiary verbs -- they cite what the author DID, not what the
# author THINKS -- part of the builder-identity signal. Generic first-person
# narrative verbs (sat, watched, studied) are EXCLUDED for precision: they fire
# on non-builder prose and aren't inherently builder-evidence.
OPERATOR_VERBS: set[str] = {
    # builder verbs
    "built", "tested", "refactored", "shipped", "tried", "broke",
    "rebuilt", "deployed", "wrote", "designed", "debugged", "fixed",
    "iterated", "scoped", "diagnosed", "scaffolded",
    # technical / builder-adjacent
    "read", "run", "ran", "adapted", "picked", "chose",
    "compiled", "captured", "installed",
}


def measure_first_person_operator(body: str) -> int:
    """Count `I [operator-verb]` constructions per flow-and-authenticity section 2.

    Matches `I built` (bare past), `I've built` (perfect-aspect contraction),
    and the `'ll` future contraction.
    """
    body_lower = body.lower()
    count = 0
    for verb in OPERATOR_VERBS:
        pattern = re.compile(r"\bi(?:'ve|'ll)?\s+" + verb + r"\b", re.IGNORECASE)
        count += len(pattern.findall(body_lower))
    return count


# Specificity anchors per flow-and-authenticity-checks.md section 2 specificity-discipline:
# numbers, named artifacts (capitalized multi-word), dated events, named persons,
# and named tools/orgs from a heuristic allowlist (empty by default).
SPECIFIC_NUMBER_RE = re.compile(r"\b(?<!\.)\d+(?:[.,]\d+)*(?:%|k|K|m|M|B|bn|x|×)?\b")
DATED_EVENT_RE = re.compile(r"\b20\d{2}-\d{2}-\d{2}\b|\b20\d{2}(?:\s+[A-Z][a-z]+)?\b")

# Capitalized multi-word spans -- conservative heuristic for named entities.
NAMED_ENTITY_MULTI_RE = re.compile(
    r"\b[A-Z][A-Za-z]+(?:[\s\-]+(?:of|and|&|the|for)?\s*[A-Z][A-Za-z]+)+\b"
)

# Code-style artifact names: `feedback_*`, `agent-*`, `skill-*`, `*-ops`, `*.py`.
CODE_ARTIFACT_RE = re.compile(
    r"\b(?:feedback_[A-Za-z0-9_-]+|agent-[A-Za-z0-9_-]+|skill-[A-Za-z0-9_-]+|"
    r"[A-Za-z][A-Za-z0-9_-]*\.(?:py|md|json|yml|yaml|sh|ts|tsx|js|sql)|"
    r"[A-Za-z][A-Za-z0-9_-]+-(?:ops|ai|os)\b)",
    re.IGNORECASE,
)

# Heuristic allowlist of known tool/org/person names. Ships EMPTY -- supply your
# own via --heuristic-allowlist <path> (one term per line). This keeps the
# named-entity specificity heuristic auditable and avoids baking any private
# named individuals or organizations into the public default.
DEFAULT_NAMED_ALLOWLIST: list[str] = []


def _load_named_allowlist(path: Path | None) -> list[str]:
    """Load a user-provided named allowlist, falling back to the (empty) default."""
    if not path or not path.exists():
        return DEFAULT_NAMED_ALLOWLIST
    lines = [ln.strip() for ln in path.read_text(encoding="utf-8").splitlines()]
    return [ln for ln in lines if ln and not ln.startswith("#")]


def measure_specificity_anchor_density(
    body: str,
    word_count: int,
    allowlist: list[str] | None = None,
) -> dict:
    """
    Count specificity anchors per flow-and-authenticity section 2.

    Anchor categories (counted separately + aggregated):
        - specific_number_count: integers, percentages, units (52K, 3B, 14)
        - dated_event_count: ISO dates and YYYY-Month references
        - named_artifact_count: code-style artifact names (feedback_*.md, agent-*, *.py)
        - named_person_or_org_count: capitalized multi-word spans AND allowlist hits
        - specificity_anchor_count: aggregate (sum of above)
        - specificity_anchor_density_per_150_words: aggregate density

    The named_allowlist parameter accepts a list of known tool/org/person names
    (loaded via --heuristic-allowlist or the empty DEFAULT_NAMED_ALLOWLIST). It is
    an explicit heuristic surface -- not a silent inference -- so the QC report
    can audit what the script considered "named."
    """
    if allowlist is None:
        allowlist = DEFAULT_NAMED_ALLOWLIST

    num_count = len(SPECIFIC_NUMBER_RE.findall(body))
    date_count = len(DATED_EVENT_RE.findall(body))

    code_matches = CODE_ARTIFACT_RE.findall(body)
    named_artifact_count = len(code_matches)

    body_for_caps = CODE_ARTIFACT_RE.sub(" ", body)
    multi_word_caps = NAMED_ENTITY_MULTI_RE.findall(body_for_caps)

    allowlist_hits = 0
    if allowlist:
        terms = sorted({t.strip() for t in allowlist if t.strip()}, key=len, reverse=True)
        if terms:
            allow_re = re.compile(
                r"(?<![A-Za-z])(?:" + "|".join(re.escape(t) for t in terms) + r")(?![A-Za-z])"
            )
            body_for_allow = NAMED_ENTITY_MULTI_RE.sub(" ", body_for_caps)
            allowlist_hits = len(allow_re.findall(body_for_allow))

    named_person_or_org_count = len(multi_word_caps) + allowlist_hits

    total = num_count + date_count + named_artifact_count + named_person_or_org_count
    density = (total / word_count * 150.0) if word_count else 0.0

    return {
        "specificity_anchor_count": total,
        "specificity_anchor_density_per_150_words": round(density, 3),
        "specific_number_count": num_count,
        "dated_event_count": date_count,
        "named_artifact_count": named_artifact_count,
        "named_person_or_org_count": named_person_or_org_count,
    }


# Calibrated soft-take signature -- bounded uncertainty constructions
CALIBRATED_SOFT_TAKE_PATTERNS: list[re.Pattern] = [
    re.compile(r"\b(?:i\s+am|i'm)\s+biased\s+(?:because|by|toward)\b", re.IGNORECASE),
    re.compile(r"\bi\s+might\s+be\s+wrong\s+(?:here|about|on)\b", re.IGNORECASE),
    re.compile(r"\bi'?m?\s+not\s+sure\s+if\b", re.IGNORECASE),
    re.compile(r"\bthe\s+part\s+(?:i'?m?|i\s+am)\s+(?:less\s+sure|unsure|uncertain)\s+about\b", re.IGNORECASE),
    re.compile(r"\bthat'?s?\s+a\s+hypothesis\b", re.IGNORECASE),
    re.compile(r"\bi\s+could\s+be\s+wrong\b", re.IGNORECASE),
    # Self-disclosure before contested claim
    re.compile(r"\b(?:i\s+want\s+to|let\s+me)\s+be\s+honest\s+(?:about|with)\b", re.IGNORECASE),
    # Bounded-experience disclaimer. Unqualified "in my experience" is EXCLUDED
    # as common boilerplate; the `limited` qualifier carries the calibrated signal.
    re.compile(r"\b(?:in\s+my\s+limited\s+experience|from\s+where\s+i\s+sit)\b", re.IGNORECASE),
]


def measure_calibrated_soft_takes(body: str) -> int:
    count = 0
    for pat in CALIBRATED_SOFT_TAKE_PATTERNS:
        count += len(pat.findall(body))
    return count


# Invented-vocabulary detection via frequency analysis
def measure_invented_vocab(body: str, top_n: int = 10) -> list[dict]:
    """
    Identify high-frequency non-stopword terms (>5 occurrences) that are not
    standard English high-frequency words. Returns top-N by count.

    NOT a hand-curated list -- derived per-piece by frequency.
    """
    tokens = [t.lower() for t in re.findall(r"\b[a-zA-Z]{4,}\b", body)]
    counts: Counter[str] = Counter()
    for tok in tokens:
        if tok in STOPWORDS:
            continue
        counts[tok] += 1
    candidates = [(term, c) for term, c in counts.most_common() if c > 5]
    return [{"term": term, "count": c} for term, c in candidates[:top_n]]


def measure_word_swap_hits(
    body: str,
    body_start_line: int,
    word_swaps: list[tuple[str, str]],
) -> list[dict]:
    """
    Count hits for each loaded word-swap rule (Tier-2 enforcement from
    brand-voice-routing section 3 Word swaps row).

    Each swap rule is `(banned_term, suggested_replacement)`. Output is one
    row per banned term THAT HAS HITS in the body, including the suggestion
    and the line numbers.
    """
    lines = body.split("\n")
    body_lower_lines = [ln.lower() for ln in lines]
    out: list[dict] = []
    seen_terms: set[str] = set()
    for src, dst in word_swaps:
        src_l = src.lower().strip()
        if not src_l or src_l in seen_terms:
            continue
        seen_terms.add(src_l)
        if " " in src_l or "-" in src_l:
            pattern = re.compile(r"(?<![A-Za-z])" + re.escape(src_l) + r"(?![A-Za-z])")
        else:
            pattern = re.compile(r"\b" + re.escape(src_l) + r"\b")
        total = 0
        line_hits: list[int] = []
        for i, ln in enumerate(body_lower_lines):
            m = pattern.findall(ln)
            if m:
                total += len(m)
                line_hits.append(body_start_line + i)
        if total > 0:
            out.append({
                "term": src,
                "suggestion": dst,
                "count": total,
                "lines": line_hits,
            })
    return out


def measure_brand_specific_ban_hits(
    body: str,
    body_start_line: int,
    bans: list[str],
) -> list[dict]:
    """
    Count hits for each brand-specific ban term loaded from brand-voice-routing
    section 3 Brand-specific bans row. Flat ban list -- no replacement suggestion.
    """
    lines = body.split("\n")
    body_lower_lines = [ln.lower() for ln in lines]
    out: list[dict] = []
    seen: set[str] = set()
    for term in bans:
        term_l = term.lower().strip()
        if not term_l or term_l in seen:
            continue
        seen.add(term_l)
        if " " in term_l or "-" in term_l:
            pattern = re.compile(r"(?<![A-Za-z])" + re.escape(term_l) + r"(?![A-Za-z])")
        else:
            pattern = re.compile(r"\b" + re.escape(term_l) + r"\b")
        total = 0
        line_hits: list[int] = []
        for i, ln in enumerate(body_lower_lines):
            m = pattern.findall(ln)
            if m:
                total += len(m)
                line_hits.append(body_start_line + i)
        if total > 0:
            out.append({
                "term": term,
                "count": total,
                "lines": line_hits,
            })
    return out


def measure_tier_2_overuse(
    tier_2_hits: list[dict], word_count: int, limit_per_500: int = 2
) -> list[dict]:
    """Flag any Tier-2 term exceeding 2-per-500-words threshold."""
    if word_count == 0:
        return []
    out: list[dict] = []
    scale = word_count / 500.0
    threshold = limit_per_500 * scale
    for hit in tier_2_hits:
        exceeds = hit["count"] > threshold
        out.append({
            "word": hit["word"],
            "count": hit["count"],
            "limit_per_500_words": limit_per_500,
            "computed_threshold_for_piece": round(threshold, 2),
            "exceeds": exceeds,
        })
    return [r for r in out if r["exceeds"]]


# -----------------------------------------------------------------------------
# Main
# -----------------------------------------------------------------------------


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Programmatic voice-metrics measurement for content-authenticity skill (Step 4).",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python3 .claude/skills/content-authenticity/scripts/measure_voice_metrics.py \\
      --content drafts/post.md --brand default --content-type x-thread \\
      --platform x --output json

  cat post.md | python3 .claude/skills/content-authenticity/scripts/measure_voice_metrics.py \\
      --brand default --content-type client-email --platform email --output json
""",
    )
    parser.add_argument("--content", help="Path to content file (defaults to stdin).")
    parser.add_argument("--brand", default="default",
                        help="Brand slug (free-form; drives override values). "
                             "Defaults to 'default'. Add your own brands by editing "
                             "brand-voice-thresholds.json + the in-script threshold tables.")
    parser.add_argument("--content-type", required=True,
                        help="Content type (e.g. x-thread, x-long-form-article, "
                             "linkedin-feed, blog-post, client-email, multi-page-dossier).")
    parser.add_argument("--platform", required=True,
                        help="Platform (x, linkedin, email, blog, pdf, web).")
    parser.add_argument("--output", choices=["json"], default="json",
                        help="Output format (json only for now).")
    parser.add_argument("--baseline",
                        help="Override baseline mode (e.g. pre-<date> / post-<date>; "
                             "otherwise auto-detected). See QC_BASELINE_DATE env var.")
    parser.add_argument("--checklist", help=f"Override path to authenticity-checklist.md "
                                            f"(default: {AUTHENTICITY_CHECKLIST}).")
    parser.add_argument("--routing", help=f"Override path to brand-voice-routing.md "
                                          f"(default: {BRAND_VOICE_ROUTING}).")
    parser.add_argument("--heuristic-allowlist", dest="heuristic_allowlist",
                        help="Path to a named-entity heuristic allowlist (one term per "
                             "line; lines starting with # are comments). Ships EMPTY by "
                             "default. Supply your own brand/tool/person names so the "
                             "specificity-anchor heuristic can audit what it considered "
                             "a 'named' anchor.")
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

    # ---- Load word banks ----
    checklist_path = Path(args.checklist) if args.checklist else AUTHENTICITY_CHECKLIST
    tier_0, tier_1, tier_2, tier_3 = load_word_banks(checklist_path)
    if not tier_0 and not tier_1 and not tier_2:
        runtime_warnings.append(
            f"could not parse word banks from {checklist_path}; tier-0/1/2 checks degraded"
        )

    # ---- Load brand-routing overrides ----
    routing_path = Path(args.routing) if args.routing else BRAND_VOICE_ROUTING
    overrides = load_brand_overrides(routing_path, args.brand)
    if overrides["notes"]:
        runtime_warnings.extend(overrides["notes"])

    # ---- Compose effective thresholds (brand x content-type) ----
    effective = compose_effective_thresholds(
        args.brand, args.content_type, args.platform, overrides
    )
    if effective.get("composition_notes"):
        runtime_warnings.extend(effective["composition_notes"])

    # ---- Baseline mode ----
    baseline_mode, baseline_signals = determine_baseline_mode(
        content_path, frontmatter, args.baseline
    )

    # ---- Named-entity allowlist ----
    allowlist_path = Path(args.heuristic_allowlist) if args.heuristic_allowlist else None
    named_allowlist = _load_named_allowlist(allowlist_path)
    allowlist_source = "operator-provided" if allowlist_path and allowlist_path.exists() \
        else "default-empty"

    # ---- Programmatic measurements ----
    word_hits = measure_word_hits(body, body_start_line,
                                  {"tier_0": tier_0, "tier_1": tier_1,
                                   "tier_2": tier_2, "tier_3": tier_3})
    punct = measure_punctuation(body)
    contraction_count, contraction_rate, word_count = measure_contractions(body)

    is_long_form = word_count > 500
    rhythm = measure_sentence_variance(body, is_long_form)
    antithesis_hits = measure_antithesis(body, body_start_line)
    tricolon_count = measure_tricolons(body)
    hedging_hits = measure_hedging_templates(body, body_start_line)
    closer_detected, closer_line = detect_resolution_closer(body)
    linkedin_opener_hits = measure_linkedin_template_openers(body, body_start_line)
    first_person_count = measure_first_person_operator(body)
    fpo_density = (first_person_count / word_count * 250.0) if word_count else 0.0
    spec = measure_specificity_anchor_density(body, word_count, named_allowlist)
    calibrated_soft_takes = measure_calibrated_soft_takes(body)
    invented_vocab = measure_invented_vocab(body)
    word_swap_hits = measure_word_swap_hits(body, body_start_line, overrides["word_swaps"])
    brand_specific_ban_hits = measure_brand_specific_ban_hits(
        body, body_start_line, overrides["brand_specific_bans"]
    )

    tier_2_overuse = measure_tier_2_overuse(word_hits["tier_2_hits"], word_count)

    # Em-dash density
    em_dash_density = (punct["em_dash_count"] / word_count * 1000.0) if word_count else 0.0

    # ---- Compose result ----
    result = {
        "body_word_count": word_count,
        "tier_0_hits": word_hits["tier_0_hits"],
        "tier_1_hits": word_hits["tier_1_hits"],
        "tier_2_hits": word_hits["tier_2_hits"],
        "tier_2_overuse": tier_2_overuse,
        "tier_3_hits": word_hits["tier_3_hits"],
        "em_dash_count": punct["em_dash_count"],
        "en_dash_count": punct["en_dash_count"],
        "em_dash_density_per_1k_words": round(em_dash_density, 3),
        "double_hyphen_count": punct["double_hyphen_count"],
        "semicolon_count": punct["semicolon_count"],
        "contraction_count": contraction_count,
        "contraction_rate": contraction_rate,
        "sentence_length_mean": rhythm["sentence_length_mean"],
        "sentence_length_stdev": rhythm["sentence_length_stdev"],
        "sentence_length_flag": rhythm["sentence_length_flag"],
        "sentence_count": rhythm["sentence_count"],
        "antithesis_pattern_hits": antithesis_hits,
        "tricolon_count": tricolon_count,
        "hedging_template_hits": hedging_hits,
        "resolution_closer_detected": closer_detected,
        "resolution_closer_line": closer_line,
        "linkedin_template_opener_hits": linkedin_opener_hits,
        "first_person_operator_count": first_person_count,
        "first_person_operator_density_per_250_words": round(fpo_density, 3),
        "specificity_anchor_count": spec["specificity_anchor_count"],
        "specificity_anchor_density_per_150_words": spec["specificity_anchor_density_per_150_words"],
        "specific_number_count": spec["specific_number_count"],
        "dated_event_count": spec["dated_event_count"],
        "named_artifact_count": spec["named_artifact_count"],
        "named_person_or_org_count": spec["named_person_or_org_count"],
        "calibrated_soft_take_hits": calibrated_soft_takes,
        "invented_vocab_concentrations": invented_vocab,
        "word_swap_hits": word_swap_hits,
        "brand_specific_ban_hits": brand_specific_ban_hits,
        "brand_overrides_applied": {
            # EFFECTIVE (operative) thresholds -- composed from brand-level
            # values + per-content-type modifiers. These are what verdicts
            # are computed against.
            "effective_em_dash_target_per_1k_words":
                effective["effective_em_dash_target_per_1k_words"],
            "effective_em_dash_hard_cap_per_page":
                effective["effective_em_dash_hard_cap_per_page"],
            "effective_contraction_floor_pct":
                effective["effective_contraction_floor_pct"],
            "contraction_aggregation_window":
                effective["contraction_aggregation_window"],
            # DIAGNOSTIC -- brand-level values BEFORE per-content-type composition.
            "diagnostic_brand_em_dash_target_per_1k_words":
                overrides["em_dash_density_target_per_1k_words"],
            "diagnostic_brand_em_dash_hard_cap_per_page":
                overrides["em_dash_hard_cap_per_page"],
            "diagnostic_brand_contraction_floor_pct_default":
                overrides["contraction_floor_pct_default"],
            "diagnostic_brand_contraction_floor_pct_all_values_diagnostic":
                overrides.get("contraction_floor_pct_all_values"),
            "diagnostic_em_dash_policy": overrides.get("em_dash_policy"),
            # Loaded-rule counts (metadata; NOT actionable hit counts).
            "word_swap_rules_loaded": len(overrides["word_swaps"]),
            "brand_specific_ban_rules_loaded": len(overrides["brand_specific_bans"]),
            # Composition trail (which row resolved + any fallback notes)
            "composition_notes": effective.get("composition_notes", []),
        },
        "metadata": {
            "brand": args.brand,
            "content_type": args.content_type,
            "platform": args.platform,
            "baseline_mode": baseline_mode,
            "baseline_detection_signals": baseline_signals,
            "content_path": str(content_path) if content_path else None,
            "checklist_path": str(checklist_path),
            "routing_path": str(routing_path),
            "named_entity_allowlist_source": allowlist_source,
            "named_entity_allowlist_size": len(named_allowlist),
        },
        "runtime_warnings": runtime_warnings,
    }

    json.dump(result, sys.stdout, indent=2, ensure_ascii=False)
    sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
