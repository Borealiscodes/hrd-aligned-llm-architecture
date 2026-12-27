"""
Altitude A2: Pre-Softmax Finite-State & Prefix-Trie Logit Masking.
Zeroes out prohibited token IDs (-inf bias) before Softmax sampling on open weights.
"""

from typing import Dict, Iterable, List, Set

NEG_INF = float("-inf")


class PrefixTrieMask:
    """Deterministic prefix-trie enforcing hard lexical exclusions prior to Softmax."""

    def __init__(self) -> None:
        self._root: Dict[int, dict] = {}
        self._terminal: Set[int] = set()

    def ban_token_sequence(self, token_ids: Iterable[int]) -> None:
        seq = list(token_ids)
        if not seq:
            return
        node = self._root
        for tid in seq[:-1]:
            node = node.setdefault(tid, {})
        node[seq[-1]] = {"__BAN__": True}

    def prohibited_next_tokens(self, generated_prefix: List[int]) -> Set[int]:
        """Returns exact token IDs that would complete a banned sequence at step t."""
        banned: Set[int] = set()
        # Check every suffix of the current prefix against the ban trie
        for start in range(len(generated_prefix) + 1):
            node = self._root
            matched = True
            for tid in generated_prefix[start:]:
                if tid not in node or node[tid] is True:
                    matched = False
                    break
                node = node[tid]
            if matched and isinstance(node, dict):
                for next_tid, child in node.items():
                    if isinstance(child, dict) and child.get("__BAN__"):
                        banned.add(next_tid)
        return banned

    def apply_logit_mask(
        self, raw_logits: List[float], generated_prefix: List[int]
    ) -> List[float]:
        """Adds -inf to prohibited logits prior to Softmax normalization."""
        banned = self.prohibited_next_tokens(generated_prefix)
        if not banned:
            return list(raw_logits)
        return [
            NEG_INF if idx in banned else val
            for idx, val in enumerate(raw_logits)
        ]

