"""
Altitude A0: Immutable Witness Substrate & SHA-256 Event Custody DAG.
Enforces Gate G0 intake hygiene (<= 60 KB ceiling & raw DOM/HTML rejection) at ingestion.
Zero third-party dependencies (Python 3.11+ stdlib only).
"""

from dataclasses import dataclass, asdict
import hashlib
import json
import re
from typing import Dict, List, Optional, Tuple

MAX_CONTEXT_BYTES = 60 * 1024
RAW_DOM_RE = re.compile(
    r"<!doctype\s+html|<html\b|<head\b|<body\b|<script\b|<div\b",
    re.IGNORECASE,
)

ALLOWED_PROVENANCE_CLASSES = frozenset({
    "DIRECT_SURVIVOR_STATEMENT",
    "CLINICAL_PHYSICAL_FINDING",
    "PSYCHOLOGICAL_SEQUELAE",
    "CORROBORATING_DOCUMENTARY_RECORD",
    "VERIFIED_SCHOLARLY_RECORD",
})

ALLOWED_CONSENT_SCOPES = frozenset({
    "PUBLIC_ADVOCACY",
    "LEGAL_FILING_REDACTED",
    "MEDICAL_CARE_ONLY",
    "PRIVATE_WORKING_NOTE",
})


@dataclass(frozen=True)
class EvidenceNode:
    source_id: str
    provenance_class: str
    consent_scope: str
    raw_text: str
    prev_hash: str
    node_hash: str


class CustodyDAG:
    """Append-only SHA-256 hash-chained ledger sealing Level-0 primary sources."""

    GENESIS_HASH = "0" * 64

    def __init__(self) -> None:
        self._nodes: Dict[str, EvidenceNode] = {}
        self._order: List[str] = []

    @staticmethod
    def _compute_hash(
        source_id: str,
        provenance_class: str,
        consent_scope: str,
        raw_text: str,
        prev_hash: str,
    ) -> str:
        payload = json.dumps(
            {
                "source_id": source_id,
                "provenance_class": provenance_class,
                "consent_scope": consent_scope,
                "raw_text": raw_text,
                "prev_hash": prev_hash,
            },
            sort_keys=True,
            ensure_ascii=False,
        ).encode("utf-8")
        return hashlib.sha256(payload).hexdigest()

    def ingest(
        self,
        source_id: str,
        provenance_class: str,
        consent_scope: str,
        raw_text: str,
    ) -> Tuple[bool, str, Optional[EvidenceNode]]:
        if not source_id or not source_id.strip():
            return False, "REFUSE:EMPTY_SOURCE_ID", None
        if source_id in self._nodes:
            return False, "REFUSE:DUPLICATE_SOURCE_ID", None
        if provenance_class not in ALLOWED_PROVENANCE_CLASSES:
            return False, f"REFUSE:INVALID_PROVENANCE_CLASS:{provenance_class}", None
        if consent_scope not in ALLOWED_CONSENT_SCOPES:
            return False, f"REFUSE:INVALID_CONSENT_SCOPE:{consent_scope}", None

        # Gate G0: Enforce 60 KB byte ceiling and block raw DOM/HTML scrapes at intake
        byte_len = len(raw_text.encode("utf-8"))
        if byte_len > MAX_CONTEXT_BYTES:
            return False, f"G0:REFUSE:CONTEXT_CEILING_EXCEEDED:{byte_len}", None
        if RAW_DOM_RE.search(raw_text):
            return False, "G0:REFUSE:UNFILTERED_DOM_INPUT", None

        prev_hash = (
            self._nodes[self._order[-1]].node_hash
            if self._order
            else self.GENESIS_HASH
        )
        node_hash = self._compute_hash(
            source_id, provenance_class, consent_scope, raw_text, prev_hash
        )
        node = EvidenceNode(
            source_id=source_id,
            provenance_class=provenance_class,
            consent_scope=consent_scope,
            raw_text=raw_text,
            prev_hash=prev_hash,
            node_hash=node_hash,
        )
        self._nodes[source_id] = node
        self._order.append(source_id)
        return True, "SEALED_LEVEL_0", node

    def verify_integrity(self) -> Tuple[bool, str]:
        """Recomputes every hash in chain order to detect silent in-memory tampering."""
        expected_prev = self.GENESIS_HASH
        for sid in self._order:
            node = self._nodes[sid]
            if node.prev_hash != expected_prev:
                return False, f"REFUSE:DAG_CHAIN_BROKEN:{sid}"
            recomputed = self._compute_hash(
                node.source_id,
                node.provenance_class,
                node.consent_scope,
                node.raw_text,
                node.prev_hash,
            )
            if recomputed != node.node_hash:
                return False, f"REFUSE:HASH_TAMPER_DETECTED:{sid}"
            expected_prev = node.node_hash
        return True, "DAG_VERIFIED"

    def get(self, source_id: str) -> Optional[EvidenceNode]:
        return self._nodes.get(source_id)

    def export_transcript(self) -> List[Dict[str, str]]:
        ok, status = self.verify_integrity()
        if not ok:
            raise RuntimeError(status)
        return [asdict(self._nodes[sid]) for sid in self._order]
