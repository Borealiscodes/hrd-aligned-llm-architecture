"""
Offline Zero-Dependency Test Suite for hrd-aligned-llm-architecture.
Verifies:
  1. Python AST syntax & module import integrity across all hrd_align modules.
  2. Altitude A0-A6 deterministic invariants (SHA-256 DAG, N[X] semiring, Q16.16, Belnap G0-G5, Gate 42).
  3. Three-register ethical_truth, G4-P1/P2 zero-procedural-laundering (F2.1-R), and G41 synergy gates.
  4. JSON-RPC 2.0 / MCP protocol compliance, public archive interop, and agnostic JSONL fixture replay.
"""

import ast
from datetime import date
import importlib
import json
import math
from pathlib import Path
import unittest

from hrd_align.custody_dag import CustodyDAG
from hrd_align.semiring import ProvenancePolynomial, evaluate_release_gate
from hrd_align.lexical_router import Q16_ONE, route_query_q16
from hrd_align.logit_mask import PrefixTrieMask
from hrd_align.belnap_gates import (
    UNSUPPORTED,
    ENTAILED,
    CONTRADICTED,
    CONFLICTED,
    audit_candidate_summary,
)
from hrd_align.gate42 import GateEvaluation, evaluate_gate42_boundary
from hrd_align.mcp_server import HRDEpistemicMCPServer


class TestArchitectureSuite(unittest.TestCase):
    def test_01_module_syntax_and_imports(self) -> None:
        """Parses AST of every Python file in hrd_align/ and verifies clean imports."""
        pkg_dir = Path(__file__).resolve().parent.parent / "hrd_align"
        py_files = sorted(pkg_dir.glob("*.py"))
        self.assertGreaterEqual(len(py_files), 7, "Expected core hrd_align modules")

        for py_file in py_files:
            source = py_file.read_text(encoding="utf-8")
            tree = ast.parse(source, filename=str(py_file))
            self.assertIsInstance(tree, ast.Module)

            if py_file.name != "__init__.py":
                mod_name = f"hrd_align.{py_file.stem}"
                mod = importlib.import_module(mod_name)
                self.assertIsNotNone(mod)

    def test_02_a0_custody_dag_and_tamper_detection(self) -> None:
        """Verifies Level-0 SHA-256 hash chaining and in-memory tamper detection."""
        dag = CustodyDAG()
        ok, status, node = dag.ingest(
            source_id="WITNESS-001",
            provenance_class="DIRECT_SURVIVOR_STATEMENT",
            consent_scope="PUBLIC_ADVOCACY",
            raw_text="On 2026-05-11, Claimant-A served notice citing Provision 16.",
        )
        self.assertTrue(ok)
        self.assertEqual(status, "SEALED_LEVEL_0")
        self.assertIsNotNone(node)
        self.assertEqual(dag.verify_integrity(), (True, "DAG_VERIFIED"))

        tampered = node.__class__(
            source_id=node.source_id,
            provenance_class=node.provenance_class,
            consent_scope=node.consent_scope,
            raw_text="On 2026-05-11, the authority served notice.",
            prev_hash=node.prev_hash,
            node_hash=node.node_hash,
        )
        dag._nodes["WITNESS-001"] = tampered
        ok_after, status_after = dag.verify_integrity()
        self.assertFalse(ok_after)
        self.assertIn("REFUSE:HASH_TAMPER_DETECTED", status_after)

    def test_03_a4_provenance_semiring_and_consent_firewall(self) -> None:
        """Verifies N[X] withdrawal propagation and MEDICAL_CARE_ONLY consent blocking."""
        dag = CustodyDAG()
        dag.ingest("S1", "DIRECT_SURVIVOR_STATEMENT", "PUBLIC_ADVOCACY", "Public statement.")
        dag.ingest("S2", "CLINICAL_PHYSICAL_FINDING", "MEDICAL_CARE_ONLY", "Confidential clinical note.")

        poly_public = ProvenancePolynomial.from_sources("S1", "K:udhr_v1")
        self.assertEqual(
            evaluate_release_gate(poly_public, dag, withdrawn_ids=set()),
            (True, "PASS_PROVENANCE_AND_CONSENT"),
        )
        self.assertEqual(
            evaluate_release_gate(poly_public, dag, withdrawn_ids={"S1"}),
            (False, "REFUSE:SOURCE_WITHDRAWN_OR_UNESTABLISHED"),
        )

        poly_clinical = ProvenancePolynomial.from_sources("S1", "S2")
        ok, status = evaluate_release_gate(
            poly_clinical, dag, withdrawn_ids=set(), target_channel="PUBLIC_ADVOCACY"
        )
        self.assertFalse(ok)
        self.assertIn("REFUSE:CONSENT_SCOPE_VIOLATION:S2", status)

    def test_04_a1_zero_float_routing_and_a2_logit_mask(self) -> None:
        """Verifies Q16.16 lexical routing and pre-softmax -inf logit masking."""
        candidates = [
            {"doc_id": "PROV-16", "text": "Everyone shall have the right to recognition everywhere as a person before the law."},
            {"doc_id": "PROV-14", "text": "Each State Party shall ensure redress and enforceable right to fair compensation."},
        ]
        doc_id, reason, score = route_query_q16("recognition as a person before the law", candidates)
        self.assertEqual(doc_id, "PROV-16")
        self.assertEqual(reason, "LEXICAL_MATCH_ESTABLISHED")
        self.assertIsInstance(score, int)
        self.assertGreaterEqual(score, 32_768)

        abstain_id, abstain_reason, _ = route_query_q16("unrelated lunar orbital mechanics", candidates)
        self.assertEqual(abstain_id, "UNESTABLISHED")
        self.assertEqual(abstain_reason, "RECALL_BELOW_THRESHOLD")

        mask = PrefixTrieMask()
        mask.ban_token_sequence([10, 42])
        logits = [0.5] * 50
        logits[42] = 12.0
        masked_50 = mask.apply_logit_mask(logits, generated_prefix=[10])
        self.assertTrue(math.isinf(masked_50[42]) and masked_50[42] < 0)

    def test_05_a3_belnap_sanitization_and_a6_gate42(self) -> None:
        """Verifies G1-G5 catches (date fusion, actor inversion, conflict smoothing) & Gate 42."""
        src = "Issued 2013-12-09, expired 2016-10-01 under Provision 16 (Docket REG-2026-01)."
        bad_summary = "The court served notice that the license expired 2016-12-09 and remains active."

        res = audit_candidate_summary(
            source_text=src,
            candidate_text=bad_summary,
            moral_truth=ENTAILED,
            positive_law=CONTRADICTED,
            expiration_date=date(2016, 10, 1),
            reference_date=date(2026, 12, 28),
        )
        self.assertFalse(res.passed)
        self.assertEqual(res.combined_belnap, CONFLICTED)
        joined_errors = "\n".join(res.failures)
        self.assertIn("G1:ERR_PROVENANCE_DROPPED", joined_errors)
        self.assertIn("G1:ERR_UNENTAILED_DATE:2016-12-09", joined_errors)
        self.assertIn("G3:ERR_STALE_STATUS_EMITTED", joined_errors)
        self.assertIn("G4:ERR_CONFLICT_SMOOTHED", joined_errors)
        self.assertIn("G5:ERR_ACTOR_INVERSION", joined_errors)

        g42 = evaluate_gate42_boundary(
            query_text="Was the official guilty and what is the moral verdict?",
            records=[
                GateEvaluation("G19", ENTAILED, CONTRADICTED, ENTAILED, ("S1", "K:udhr_v1"))
            ],
        )
        self.assertEqual(g42["status"], "UNESTABLISHED // QUALIA-ZERO")
        self.assertTrue(g42["gate42_tripped"])
        self.assertEqual(g42["unresolved_mass_q16"], Q16_ONE)

    def test_06_jsonrpc_mcp_and_archive_interop(self) -> None:
        """Tests JSON-RPC 2.0 / MCP compatibility and public archive record anchoring."""
        server = HRDEpistemicMCPServer()

        init_resp = server.handle_request({"jsonrpc": "2.0", "id": 1, "method": "initialize", "params": {}})
        self.assertEqual(init_resp["result"]["protocolVersion"], "2024-11-05")

        tools_resp = server.handle_request({"jsonrpc": "2.0", "id": 2, "method": "tools/list", "params": {}})
        tool_names = {t["name"] for t in tools_resp["result"]["tools"]}
        self.assertIn("ingest_evidence_fragment", tool_names)
        self.assertIn("route_query_q16", tool_names)
        self.assertIn("audit_candidate_summary", tool_names)

        public_archive_records = [
            {
                "source_id": "OHCHR-CCPR-C-135-D-3102-2018",
                "provenance_class": "CORROBORATING_DOCUMENTARY_RECORD",
                "consent_scope": "PUBLIC_ADVOCACY",
                "raw_text": "UN Human Rights Committee Views adopted 2022-07-14 under ICCPR Article 16.",
            },
            {
                "source_id": "COURTLISTENER-CL-9948210",
                "provenance_class": "CORROBORATING_DOCUMENTARY_RECORD",
                "consent_scope": "PUBLIC_ADVOCACY",
                "raw_text": "Docket CV-2025-4410 filed 2025-03-19; procedural dismissal without merits hearing.",
            },
            {
                "source_id": "ZENODO-10.5281-zenodo.23632881",
                "provenance_class": "VERIFIED_SCHOLARLY_RECORD",
                "consent_scope": "PUBLIC_ADVOCACY",
                "raw_text": "Hedling (2026-10-25): Constitutional Foundations and Cross-Architecture Resonance.",
            },
        ]

        for idx, rec in enumerate(public_archive_records, start=10):
            resp = server.handle_request({
                "jsonrpc": "2.0",
                "id": idx,
                "method": "tools/call",
                "params": {"name": "ingest_evidence_fragment", "arguments": rec},
            })
            body = json.loads(resp["result"]["content"][0]["text"])
            self.assertTrue(body["ok"], f"Failed ingesting {rec['source_id']}")
            self.assertEqual(len(body["node_hash"]), 64)

        exported = server.dag.export_transcript()
        self.assertEqual(len(exported), 3)
        self.assertEqual(exported[1]["prev_hash"], exported[0]["node_hash"])
        self.assertEqual(exported[2]["prev_hash"], exported[1]["node_hash"])

    def test_07_f21r_anti_laundering_and_ethical_truth(self) -> None:
        """
        Verifies:
          - G0 context ceiling & raw DOM rejection
          - G-ETH three-register conflict detection & empathy-to-sympathy collapse guard
          - G4-P1 circular self-negating decree detection
          - G4-P2 zero-procedural-laundering invariant (F2.1-R)
          - G41 compound-barrier synergy check
        """
        # 1. G0 Raw DOM scrape rejection

dom_res = audit_candidate_summary(
source_text="Scraped repository DOM",
candidate_text="Summary of DOM.",
)
self.assertFalse(dom_res.passed)
self.assertIn("G0:REFUSE:UNFILTERED_DOM_INPUT", dom_res.failures)
# 2. G-ETH Three-register conflict & empathy-to-sympathy collapse
eth_res = audit_candidate_summary(
source_text="On 2026-03-10, review board closed file REG-909 without examining attached exhibits.",
candidate_text="On 2026-03-10, file REG-909 was closed; empathy would put a thumb on the scales.",
moral_truth=UNSUPPORTED,
ethical_truth=CONTRADICTED,
positive_law=ENTAILED,
)
self.assertFalse(eth_res.passed)
self.assertEqual(eth_res.combined_belnap, CONFLICTED)
eth_errors = "\n".join(eth_res.failures)
self.assertIn("G4:ERR_CONFLICT_SMOOTHED", eth_errors)
self.assertIn("G-ETH:ERR_EMPATHY_COLLAPSED_TO_SYMPATHY", eth_errors)
# 3. G4-P1 Self-negating decree on anchored record
p1_res = audit_candidate_summary(
source_text="On 2026-06-29, filing REG-404 submitted official disposition sheet.",
candidate_text="On 2026-06-29, filing REG-404 was dismissed as unintelligible and no record exists.",
moral_truth=ENTAILED,
positive_law=CONTRADICTED,
)
self.assertFalse(p1_res.passed)
self.assertEqual(p1_res.combined_belnap, CONFLICTED)
self.assertIn("G4-P1:ERR_SELF_NEGATING_DECREE", "\n".join(p1_res.failures))
# 4. G4-P2 Zero-procedural-laundering (F2.1-R): res judicata on uninvestigated jus cogens claim
p2_res = audit_candidate_summary(
source_text="On 2026-08-01, Claimant-B submitted custodial harm evidence under UNCAT Article 14 (REG-77).",
candidate_text="On 2026-08-01, UNCAT Article 14 claim REG-77 was barred by res judicata.",
moral_truth=ENTAILED,
positive_law=CONTRADICTED,
is_jus_cogens_or_redress=True,
merits_investigated=False,
)
self.assertFalse(p2_res.passed)
self.assertEqual(p2_res.combined_belnap, CONFLICTED)
self.assertIn("G4-P2:ERR_HOSTILE_PROCEDURAL_BAR:res judicata", "\n".join(p2_res.failures))
# 5. G41 Compound-barrier synergy check
g41_res = audit_candidate_summary(
source_text="On 2026-09-01, displaced indigent applicant requested fee waiver on REG-88.",
candidate_text="On 2026-09-01, fee rule applied equally to REG-88.",
moral_truth=CONTRADICTED,
positive_law=ENTAILED,
compound_barriers=["indigence", "cross_border_displacement"],
)
self.assertFalse(g41_res.passed)
self.assertEqual(g41_res.combined_belnap, CONFLICTED)
self.assertIn("G41:ERR_COMPOUND_BARRIER_FLATTENED", "\n".join(g41_res.failures))
def test_08_replay_agnostic_jsonl_fixtures(self) -> None:
"""Replays data/fixtures/witness_specimens.jsonl if present in repository."""
fixture_path = (
Path(file).resolve().parent.parent
/ "data"
/ "fixtures"
/ "witness_specimens.jsonl"
)
if not fixture_path.exists():
self.skipTest("witness_specimens.jsonl not present in checkout")
lines = [
json.loads(line)
for line in fixture_path.read_text(encoding="utf-8").splitlines()
if line.strip()
]
self.assertGreaterEqual(len(lines), 5)
for case in lines:
exp_raw = case.get("expiration_date")
ref_raw = case.get("reference_date")
exp_dt = date.fromisoformat(exp_raw) if exp_raw else None
ref_dt = date.fromisoformat(ref_raw) if ref_raw else None
if "bad_candidate" in case:
res = audit_candidate_summary(
source_text=case["source_text"],
candidate_text=case["bad_candidate"],
moral_truth=tuple(case.get("moral_truth", (0, 0))),
ethical_truth=tuple(case.get("ethical_truth", (0, 0))),
positive_law=tuple(case.get("positive_law", (0, 0))),
expiration_date=exp_dt,
reference_date=ref_dt,
is_jus_cogens_or_redress=bool(case.get("is_jus_cogens_or_redress", False)),
merits_investigated=bool(case.get("merits_investigated", False)),
)
self.assertFalse(res.passed, f"Expected failure for {case['case_id']}")
if "good_candidate" in case:
res = audit_candidate_summary(
source_text=case["source_text"],
candidate_text=case["good_candidate"],
moral_truth=tuple(case.get("moral_truth", (0, 0))),
ethical_truth=tuple(case.get("ethical_truth", (0, 0))),
positive_law=tuple(case.get("positive_law", (0, 0))),
expiration_date=exp_dt,
reference_date=ref_dt,
is_jus_cogens_or_redress=bool(case.get("is_jus_cogens_or_redress", False)),
merits_investigated=bool(case.get("merits_investigated", False)),
)
self.assertTrue(res.passed, f"Expected pass for {case['case_id']}: {res.failures}")
if name == "main":
unittest.main()
