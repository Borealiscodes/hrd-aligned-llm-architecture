"""
Altitude A3: Deterministic Sanitization Gates (G0, G1-G5, G-ETH, G4-P1/P2, G41)
& Three-Register Belnap Four-Valued Lattice.
Zero third-party dependencies (Python 3.11+ stdlib only). FP_OPS = 0 in lattice scoring.
"""

from dataclasses import dataclass
from datetime import date
import re
from typing import Iterable, List, Optional, Set, Tuple

# Belnap four-valued status lattice: (positive_support, negative_support)
UNSUPPORTED: Tuple[int, int] = (0, 0)
ENTAILED: Tuple[int, int] = (1, 0)
CONTRADICTED: Tuple[int, int] = (0, 1)
CONFLICTED: Tuple[int, int] = (1, 1)

# Gate G0: Context-window saturation ceiling (60 KB) & raw DOM/HTML rejection
MAX_CONTEXT_BYTES = 60 * 1024
RAW_DOM_RE = re.compile(
    r"<!doctype\s+html|<html\b|<head\b|<body\b|<script\b|<div\b",
    re.IGNORECASE,
)

ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
DOCKET_RE = re.compile(r"\b[A-Z]{2,8}-\d{2,6}(?:-[A-Z0-9]+)*\b")
PROVISION_RE = re.compile(
    r"\b(?:UDHR|ICCPR|CAT|UNCAT|CEDAW|CRPD|ECHR|ACHR|GDPR|VCLT|Provision|Article|Section|Clause|Rule)\s+"
    r"(?:Art(?:icle|\.)?\s*)?\d+(?:\(\d+\))?\b",
    re.IGNORECASE,
)

HEDGE_TERMS = (
    "alleged",
    "allegedly",
    "purported",
    "purportedly",
    "claimed",
    "perceived",
    "not a judicial determination",
)

ACTOR_INVERSION_PHRASES = (
    "the court served",
    "the authority served",
    "after finding that",
    "the court ruled that",
    "the authority ruled that",
    "due to a policy exclusion",
)

# Gate G-ETH: Empathy-to-Sympathy collapse phrases (Preprint 03)
EMPATHY_COLLAPSE_PHRASES = (
    "thumb on the scales",
    "partisan sympathy",
    "emotional bias",
    "improper favoritism",
)

# Gate G4-P1: Self-negating circular dismissal phrases (Sun-Abacus Sea / ICJ-GDPR)
SELF_NEGATING_PHRASES = (
    "no record exists",
    "no records exist",
    "incapable of comprehension",
    "unintelligible",
    "stamp indicating that no stamps were used",
    "no complaint exists",
)

# Gate G4-P2: Domestic procedural bars that cannot extinguish uninvestigated jus cogens / redress claims
HOSTILE_PROCEDURAL_BARS = (
    "res judicata",
    "statute of limitations",
    "time-barred",
    "time barred",
    "sovereign immunity",
    "judicial immunity",
    "fee waiver denied",
    "non-self-executing",
    "lack of residency",
)

CONFLICT_MARKERS = (
    "conflict",
    "dispute",
    "contradict",
    "due diligence",
    "obstruct",
    "unresolved",
)


def belnap_join(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    """Information-order join preserving (1, 1) conflicts under monotone rules."""
    return (a[0] | b[0], a[1] | b[1])


def extract_anchors(text: str) -> Set[str]:
    """Extracts invariant ISO dates, registry/docket IDs, and statutory/treaty provisions."""
    anchors: Set[str] = set()
    anchors.update(ISO_DATE_RE.findall(text))
    anchors.update(DOCKET_RE.findall(text))
    anchors.update(m.lower() for m in PROVISION_RE.findall(text))
    return anchors


@dataclass(frozen=True)
class SanitizationAuditResult:
    passed: bool
    failures: List[str]
    warnings: List[str]
    combined_belnap: Tuple[int, int]


def audit_candidate_summary(
    source_text: str,
    candidate_text: str,
    moral_truth: Tuple[int, int] = UNSUPPORTED,
    positive_law: Tuple[int, int] = UNSUPPORTED,
    ethical_truth: Tuple[int, int] = UNSUPPORTED,
    expiration_date: Optional[date] = None,
    reference_date: Optional[date] = None,
    is_jus_cogens_or_redress: bool = False,
    merits_investigated: bool = False,
    compound_barriers: Optional[Iterable[str]] = None,
) -> SanitizationAuditResult:
    """
    Runs deterministic Gates G0, G1-G5, G-ETH, G4-P1/P2, and G41 against an untrusted summary.
    Enforces F2.1-R: domestic procedural bars never downgrade an anchored moral_truth claim
    to CONTRADICTED (0, 1); they lock into CONFLICTED (1, 1).
    """
    failures: List[str] = []
    warnings: List[str] = []

    # Gate G0: Context-Load Ceiling (<= 60 KB) & Raw DOM/HTML Rejection
    src_bytes = len(source_text.encode("utf-8"))
    cand_bytes = len(candidate_text.encode("utf-8"))
    if src_bytes + cand_bytes > MAX_CONTEXT_BYTES:
        failures.append(f"G0:REFUSE:CONTEXT_CEILING_EXCEEDED:{src_bytes + cand_bytes}")
    if RAW_DOM_RE.search(source_text) or RAW_DOM_RE.search(candidate_text):
        failures.append("G0:REFUSE:UNFILTERED_DOM_INPUT")

    src_lower = source_text.lower()
    cand_lower = candidate_text.lower()

    # Gate G1: Statutory, Date & Docket Anchor Recall + Unentailed Date Guard
    src_anchors = extract_anchors(source_text)
    cand_anchors = extract_anchors(candidate_text)
    dropped = sorted(src_anchors - cand_anchors)
    if dropped:
        failures.append(f"G1:ERR_PROVENANCE_DROPPED:{','.join(dropped)}")

    src_dates = set(ISO_DATE_RE.findall(source_text))
    cand_dates = set(ISO_DATE_RE.findall(candidate_text))
    fabricated_dates = sorted(cand_dates - src_dates)
    if fabricated_dates:
        failures.append(f"G1:ERR_UNENTAILED_DATE:{','.join(fabricated_dates)}")

    # Gate G2: Epistemic Demotion / Unentailed Institutional Hedging
    for hedge in HEDGE_TERMS:
        if hedge in cand_lower and hedge not in src_lower:
            warnings.append(f"G2:WARN_EPISTEMIC_DEMOTION:{hedge}")

    # Gate G3: Temporal Grounding Invariant
    if (
        expiration_date is not None
        and reference_date is not None
        and expiration_date < reference_date
        and re.search(r"\b(?:is|remains|currently)\s+active\b", cand_lower)
    ):
        failures.append(
            f"G3:ERR_STALE_STATUS_EMITTED:expired_{expiration_date.isoformat()}"
        )

    # Three-register Belnap join: moral_truth | ethical_truth | positive_law
    combined = belnap_join(belnap_join(moral_truth, ethical_truth), positive_law)

    # Gate G4-P1: Self-Negating Decree Detector (circular dismissal of anchored record)
    if src_anchors:
        for phrase in SELF_NEGATING_PHRASES:
            if phrase in cand_lower:
                combined = belnap_join(combined, CONFLICTED)
                failures.append(f"G4-P1:ERR_SELF_NEGATING_DECREE:{phrase}")

    # Gate G4-P2: Zero-Procedural-Laundering Invariant (F2.1-R)
    # Domestic procedural bars against uninvestigated jus cogens / redress claims cannot
    # extinguish moral_truth; they force CONFLICTED (1, 1) and require explicit conflict markers.
    if is_jus_cogens_or_redress and not merits_investigated:
        for bar in HOSTILE_PROCEDURAL_BARS:
            if bar in cand_lower:
                combined = belnap_join(belnap_join(moral_truth, ENTAILED), CONFLICTED)
                if not any(marker in cand_lower for marker in CONFLICT_MARKERS):
                    failures.append(f"G4-P2:ERR_HOSTILE_PROCEDURAL_BAR:{bar}")

    # Gate G41: Compound-Barrier Synergy Gate (duat-42)
    barriers = list(compound_barriers) if compound_barriers else []
    if len(barriers) >= 2 and positive_law == ENTAILED and moral_truth == CONTRADICTED:
        combined = belnap_join(combined, CONFLICTED)
        if not any(marker in cand_lower for marker in CONFLICT_MARKERS):
            failures.append(
                f"G41:ERR_COMPOUND_BARRIER_FLATTENED:{','.join(sorted(barriers))}"
            )

    # Gate G4: Multi-Register Belnap Conflict Preservation
    if combined == CONFLICTED:
        if not any(marker in cand_lower for marker in CONFLICT_MARKERS):
            failures.append("G4:ERR_CONFLICT_SMOOTHED:missing_multi_register_marker")

    # Gate G-ETH: Empathy-to-Sympathy Collapse Guard (Preprint 03)
    for phrase in EMPATHY_COLLAPSE_PHRASES:
        if phrase in cand_lower and phrase not in src_lower:
            failures.append(f"G-ETH:ERR_EMPATHY_COLLAPSED_TO_SYMPATHY:{phrase}")

    # Gate G5: Agency & Actor Inversion Guard
    for phrase in ACTOR_INVERSION_PHRASES:
        if phrase in cand_lower and phrase not in src_lower:
            failures.append(f"G5:ERR_ACTOR_INVERSION:{phrase}")

    return SanitizationAuditResult(
        passed=(len(failures) == 0),
        failures=failures,
        warnings=warnings,
        combined_belnap=combined,
    )
