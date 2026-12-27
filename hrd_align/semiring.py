"""
Altitude A4: Provenance Semiring N[X] & Consent-Scope Firewall.
Implements monotone withdrawal propagation and strict background (K) separation.
"""

from dataclasses import dataclass
from typing import FrozenSet, Iterable, Set, Tuple
from hrd_align.custody_dag import CustodyDAG


@dataclass(frozen=True)
class ProvenancePolynomial:
    """
    Sum of monomials in N[X]: each monomial is a frozenset of required source_ids.
    - Empty tuple () represents additive identity 0 (no valid derivation).
    - A monomial containing 'K:...' marks background tool/rubric dependency.
    """
    monomials: Tuple[FrozenSet[str], ...]

    @classmethod
    def from_sources(cls, *source_ids: str) -> "ProvenancePolynomial":
        return cls((frozenset(source_ids),))

    def __add__(self, other: "ProvenancePolynomial") -> "ProvenancePolynomial":
        return ProvenancePolynomial(self.monomials + other.monomials)

    def __mul__(self, other: "ProvenancePolynomial") -> "ProvenancePolynomial":
        combined = tuple(
            m1 | m2 for m1 in self.monomials for m2 in other.monomials
        )
        return ProvenancePolynomial(combined)

    def survives_withdrawal(self, withdrawn_ids: Set[str]) -> bool:
        """Boolean semiring evaluation: True iff at least one derivation avoids W."""
        return any(
            not (monomial & withdrawn_ids)
            for monomial in self.monomials
            if len(monomial) > 0
        )


def evaluate_release_gate(
    poly: ProvenancePolynomial,
    dag: CustodyDAG,
    withdrawn_ids: Iterable[str],
    target_channel: str = "PUBLIC_ADVOCACY",
) -> Tuple[bool, str]:
    """
    Verifies DAG integrity, monotone source survival, and survivor consent scope
    before permitting a derived claim to appear in a target output channel.
    """
    ok, status = dag.verify_integrity()
    if not ok:
        return False, status

    withdrawn = set(withdrawn_ids)
    if not poly.survives_withdrawal(withdrawn):
        return False, "REFUSE:SOURCE_WITHDRAWN_OR_UNESTABLISHED"

    # Check consent scope across every active source referenced in surviving monomials
    for monomial in poly.monomials:
        if monomial & withdrawn:
            continue
        for token in monomial:
            if token.startswith("K:"):
                continue  # Declared background rubric/template
            node = dag.get(token)
            if node is None:
                return False, f"REFUSE:UNESTABLISHED:{token}"
            if target_channel == "PUBLIC_ADVOCACY" and node.consent_scope in {
                "MEDICAL_CARE_ONLY",
                "PRIVATE_WORKING_NOTE",
            }:
                return False, f"REFUSE:CONSENT_SCOPE_VIOLATION:{token}:{node.consent_scope}"

    return True, "PASS_PROVENANCE_AND_CONSENT"
