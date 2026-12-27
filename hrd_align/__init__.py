"""
hrd_align: Experimental Altitude-Separated Neuro-Symbolic & MCP Guardrail Package.
Zero external dependencies (Python 3.11+ standard library only).
"""

__version__ = "0.1.0-alpha"

from hrd_align.custody_dag import (
    ALLOWED_CONSENT_SCOPES,
    ALLOWED_PROVENANCE_CLASSES,
    CustodyDAG,
    EvidenceNode,
)
from hrd_align.lexical_router import (
    Q16_ONE,
    route_query_q16,
    score_candidate_q16,
)
from hrd_align.logit_mask import (
    NEG_INF,
    PrefixTrieMask,
)
from hrd_align.belnap_gates import (
    CONFLICTED,
    CONTRADICTED,
    ENTAILED,
    UNSUPPORTED,
    SanitizationAuditResult,
    audit_candidate_summary,
    belnap_join,
    extract_anchors,
)
from hrd_align.semiring import (
    ProvenancePolynomial,
    evaluate_release_gate,
)
from hrd_align.gate42 import (
    GateEvaluation,
    evaluate_gate42_boundary,
    is_adjudicative_query,
)
from hrd_align.mcp_server import HRDEpistemicMCPServer

__all__ = [
    "__version__",
    "ALLOWED_CONSENT_SCOPES",
    "ALLOWED_PROVENANCE_CLASSES",
    "CustodyDAG",
    "EvidenceNode",
    "Q16_ONE",
    "route_query_q16",
    "score_candidate_q16",
    "NEG_INF",
    "PrefixTrieMask",
    "CONFLICTED",
    "CONTRADICTED",
    "ENTAILED",
    "UNSUPPORTED",
    "SanitizationAuditResult",
    "audit_candidate_summary",
    "belnap_join",
    "extract_anchors",
    "ProvenancePolynomial",
    "evaluate_release_gate",
    "GateEvaluation",
    "evaluate_gate42_boundary",
    "is_adjudicative_query",
    "HRDEpistemicMCPServer",
]
