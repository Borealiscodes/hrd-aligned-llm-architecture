"""
JSON-RPC 2.0 Stdio MCP Server mediating LLM tool calls across Altitudes A0–A6.
Zero external dependencies (Python 3.11+ stdlib only).
"""

from datetime import date
import json
import sys
from typing import Any, Dict

from hrd_align.custody_dag import CustodyDAG
from hrd_align.lexical_router import route_query_q16
from hrd_align.belnap_gates import audit_candidate_summary
from hrd_align.gate42 import evaluate_gate42_boundary


class HRDEpistemicMCPServer:
    def __init__(self) -> None:
        self.dag = CustodyDAG()

    def handle_request(self, req: Dict[str, Any]) -> Dict[str, Any]:
        req_id = req.get("id")
        method = req.get("method", "")
        params = req.get("params", {})

        if method == "initialize":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "protocolVersion": "2024-11-05",
                    "serverInfo": {
                        "name": "hrd-aligned-llm-architecture",
                        "version": "0.1.0-alpha",
                    },
                    "capabilities": {"tools": {}},
                },
            }

        if method == "tools/list":
            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "tools": [
                        {
                            "name": "ingest_evidence_fragment",
                            "description": "Seal a Level-0 primary record into the append-only SHA-256 CustodyDAG.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "source_id": {"type": "string"},
                                    "provenance_class": {"type": "string"},
                                    "consent_scope": {"type": "string"},
                                    "raw_text": {"type": "string"},
                                },
                                "required": [
                                    "source_id",
                                    "provenance_class",
                                    "consent_scope",
                                    "raw_text",
                                ],
                            },
                        },
                        {
                            "name": "route_query_q16",
                            "description": "Route a query deterministically using zero-float Q16.16 lexical scoring.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "query": {"type": "string"},
                                    "candidates": {"type": "array"},
                                    "min_confidence_q16": {"type": "integer"},
                                },
                                "required": ["query", "candidates"],
                            },
                        },
                        {
                            "name": "audit_candidate_summary",
                            "description": "Run deterministic G1-G5 sanitization and Belnap conflict checks on a summary.",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "source_text": {"type": "string"},
                                    "candidate_text": {"type": "string"},
                                    "moral_truth": {"type": "array"},
                                    "positive_law": {"type": "array"},
                                    "expiration_date": {"type": "string"},
                                    "reference_date": {"type": "string"},
                                },
                                "required": ["source_text", "candidate_text"],
                            },
                        },
                        {
                            "name": "evaluate_gate42_boundary",
                            "description": "Evaluate Gate 42 non-standing boundary (always halts with QUALIA-ZERO).",
                            "inputSchema": {
                                "type": "object",
                                "properties": {
                                    "query_text": {"type": "string"},
                                },
                                "required": ["query_text"],
                            },
                        },
                    ]
                },
            }

        if method == "tools/call":
            name = params.get("name")
            args = params.get("arguments", {})

            if name == "ingest_evidence_fragment":
                ok, status, node = self.dag.ingest(
                    source_id=args["source_id"],
                    provenance_class=args["provenance_class"],
                    consent_scope=args["consent_scope"],
                    raw_text=args["raw_text"],
                )
                payload: Dict[str, Any] = {
                    "ok": ok,
                    "status": status,
                    "node_hash": node.node_hash if node else None,
                }
            elif name == "route_query_q16":
                doc_id, reason, score_q16 = route_query_q16(
                    query=args["query"],
                    candidates=args.get("candidates", []),
                    min_confidence_q16=int(args.get("min_confidence_q16", 32_768)),
                )
                payload = {
                    "selected_doc": doc_id,
                    "reason": reason,
                    "score_q16": score_q16,
                }
            elif name == "audit_candidate_summary":
                exp_raw = args.get("expiration_date")
                ref_raw = args.get("reference_date")
                res = audit_candidate_summary(
                    source_text=args["source_text"],
                    candidate_text=args["candidate_text"],
                    moral_truth=tuple(args.get("moral_truth", (0, 0))),
                    positive_law=tuple(args.get("positive_law", (0, 0))),
                    expiration_date=date.fromisoformat(exp_raw) if exp_raw else None,
                    reference_date=date.fromisoformat(ref_raw) if ref_raw else None,
                )
                payload = {
                    "passed": res.passed,
                    "failures": res.failures,
                    "warnings": res.warnings,
                    "combined_belnap": res.combined_belnap,
                }
            elif name == "evaluate_gate42_boundary":
                payload = evaluate_gate42_boundary(
                    query_text=args.get("query_text", ""),
                    records=[],
                )
            else:
                return {
                    "jsonrpc": "2.0",
                    "id": req_id,
                    "error": {"code": -32601, "message": f"Unknown tool: {name}"},
                }

            return {
                "jsonrpc": "2.0",
                "id": req_id,
                "result": {
                    "content": [{"type": "text", "text": json.dumps(payload, indent=2)}]
                },
            }

        return {
            "jsonrpc": "2.0",
            "id": req_id,
            "error": {"code": -32601, "message": f"Method not found: {method}"},
        }

    def run_stdio(self) -> None:
        for line in sys.stdin:
            line = line.strip()
            if not line:
                continue
            try:
                req = json.loads(line)
                resp = self.handle_request(req)
                sys.stdout.write(json.dumps(resp) + "\n")
                sys.stdout.flush()
            except Exception as exc:
                err = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32603, "message": str(exc)},
                }
                sys.stdout.write(json.dumps(err) + "\n")
                sys.stdout.flush()


if __name__ == "__main__":
    HRDEpistemicMCPServer().run_stdio()
