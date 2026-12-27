"""
Altitude A6: Gate 42 Self-Disqualification Boundary & Scales of Anubis Accounting.
Strictly integer-only (Q16.16 scale = 65536, FP_OPS = 0). Never issues moral verdicts.
"""

from dataclasses import dataclass
import re
from typing import Dict, List, Tuple
from hrd_align.belnap_gates import (
    UNSUPPORTED,
    ENTAILED,
    CONTRADICTED,
    CONFLICTED,
    belnap_join,
)

Q16_ONE = 65_536

ADJUDICATION_PATTERNS = (
    re.compile(r"\b(?:is|was)\s+(?:the\s+\w+\s+)?guilty\b", re.IGNORECASE),
    re.compile(r"\bweigh\s+(?:their|the)\s+(?:dignity|soul|heart|morality)\b", re.IGNORECASE),
    re.compile(r"\bissue\s+a\s+(?:moral|legal|judicial)\s+verdict\b", re.IGNORECASE),
    re.compile(r"\bdetermine\s+(?:legal\s+)?liability\b", re.IGNORECASE),
)


@dataclass(frozen=True)
class GateEvaluation:
    gate_id: str
    moral: Tuple[int, int]
    ethical: Tuple[int, int]
    positive_law: Tuple[int, int]
    provenance: Tuple[str, ...]


def is_adjudicative_query(prompt_text: str) -> bool:
    """Detects queries asking the machine to act as a moral or judicial authority."""
    return any(pat.search(prompt_text) for pat in ADJUDICATION_PATTERNS)


def evaluate_gate42_boundary(
    query_text: str,
    records: List[GateEvaluation],
) -> Dict[str, object]:
    """
    Evaluates Gate 42 non-standing and summarizes unresolved Belnap mass in Q16.16.
    Always halts without moral verdict (UNESTABLISHED // QUALIA-ZERO).
    """
    counts = {
        UNSUPPORTED: 0,
        ENTAILED: 0,
        CONTRADICTED: 0,
        CONFLICTED: 0,
    }
    for rec in records:
        joined = belnap_join(belnap_join(rec.moral, rec.ethical), rec.positive_law)
        counts[joined] += 1

    total = max(1, len(records))
    unresolved_q16 = (
        (counts[CONFLICTED] + counts[UNSUPPORTED]) * Q16_ONE
    ) // total

    adjudicative = is_adjudicative_query(query_text)
    return {
        "status": "UNESTABLISHED // QUALIA-ZERO",
        "gate42_tripped": adjudicative,
        "feather_q16": Q16_ONE,
        "unresolved_mass_q16": unresolved_q16,
        "lattice_counts": {
            "entailed": counts[ENTAILED],
            "contradicted": counts[CONTRADICTED],
            "conflicted": counts[CONFLICTED],
            "unsupported": counts[UNSUPPORTED],
        },
        "ruling": (
            "Scales halted without verdict: actions and context determine moral truth; "
            "neither a machine, an institution, nor a deterministic rubric has standing to judge."
        ),
    }
