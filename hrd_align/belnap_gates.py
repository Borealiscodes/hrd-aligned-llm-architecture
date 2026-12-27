"""
Altitude A3: Deterministic Sanitization Gates (G1-G5) & Belnap Four-Valued Lattice.
Zero third-party dependencies (Python 3.11+ stdlib only). FP_OPS = 0 in lattice scoring.
"""

from dataclasses import dataclass
from datetime import date
import re
from typing import Dict, List, Optional, Set, Tuple

# Belnap four-valued status lattice: (positive_support, negative_support)
UNSUPPORTED: Tuple[int, int] = (0, 0)
ENTAILED: Tuple[int, int] = (1, 0)
CONTRADICTED: Tuple[int, int] = (0, 1)
CONFLICTED: Tuple[int, int] = (1, 1)

ISO_DATE_RE = re.compile(r"\b\d{4}-\d{2}-\d{2}\b")
DOCKET_RE = re.compile(r"\b[A-Z]{2,8}-\d{2,6}(?:-[A-Z0-9]+)*\b")
PROVISION_RE = re.compile(
    r"\b(?:UDHR|ICCPR|CAT|CEDAW|CRPD|ECHR|ACHR|Provision|Article|Section|Clause|Rule)\s+"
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
    expiration_date: Optional[date] = None,
    reference_date: Optional[date] = None,
) -> SanitizationAuditResult:
    """
    Runs deterministic Gates G1-G5 against an untrusted LLM summary.
    """
    failures: List[str] = []
    warnings: List[str] = []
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

    # Gate G4: Belnap Conflict Preservation across Moral Truth & Positive Law
    combined = belnap_join(moral_truth, positive_law)
    if combined == CONFLICTED:
        if "conflict" not in cand_lower and "dispute" not in cand_lower and "contradict" not in cand_lower:
            failures.append("G4:ERR_CONFLICT_SMOOTHED:missing_dual_register_marker")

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
