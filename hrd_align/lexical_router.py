"""
Altitude A1: Zero-Float Lexical Retrieval & Routing Baseline (FP_OPS = 0).
Uses integer Q16.16 term-overlap + ordered-bigram proximity scoring with UNESTABLISHED abstention.
"""

import re
from typing import Dict, List, Tuple

Q16_ONE = 65_536
WORD_RE = re.compile(r"[a-z0-9_-]{3,}")


def tokenize(text: str) -> List[str]:
    return WORD_RE.findall(text.lower())


def bigrams(tokens: List[str]) -> set:
    return set(zip(tokens, tokens[1:]))


def score_candidate_q16(query: str, doc_text: str) -> int:
    """
    Computes a deterministic Q16.16 lexical + bigram proximity score (FP_OPS = 0).
    Returns an integer in.
    """
    q_toks = tokenize(query)
    if not q_toks:
        return 0
    d_toks = tokenize(doc_text)
    if not d_toks:
        return 0

    q_set = set(q_toks)
    d_set = set(d_toks)
    unigram_hits = len(q_set & d_set)
    unigram_q16 = (unigram_hits * Q16_ONE) // len(q_set)

    q_bi = bigrams(q_toks)
    if not q_bi:
        return unigram_q16

    d_bi = bigrams(d_toks)
    bigram_hits = len(q_bi & d_bi)
    bigram_q16 = (bigram_hits * Q16_ONE) // len(q_bi)

    # Weighted integer blend: 75% unigram recall + 25% ordered bigram proximity
    return (3 * unigram_q16 + bigram_q16) // 4


def route_query_q16(
    query: str,
    candidates: List[Dict[str, str]],
    min_confidence_q16: int = 32_768,  # 0.50 in Q16.16
) -> Tuple[str, str, int]:
    """
    Routes a query across candidate records deterministically.
    Abstains with ('UNESTABLISHED', 'RECALL_BELOW_THRESHOLD', best_score) if below threshold.
    """
    best_id = "UNESTABLISHED"
    best_score = 0
    for cand in candidates:
        sc = score_candidate_q16(query, cand.get("text", ""))
        if sc > best_score:
            best_score = sc
            best_id = cand["doc_id"]

    if best_score < min_confidence_q16:
        return "UNESTABLISHED", "RECALL_BELOW_THRESHOLD", best_score
    return best_id, "LEXICAL_MATCH_ESTABLISHED", best_score

