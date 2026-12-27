"""
JSON-RPC 2.0 Stdio MCP Server mediating LLM tool calls across Altitudes A0–A6.
Zero external dependencies (Python 3.11+ stdlib only).
"""

import json
import sys
from typing import Any, Dict
from hrd_align.custody_dag import CustodyDAG
from hrd_align.belnap_gates import audit_candidate_summary, ENTAILED, CONTRADICTED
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
                        {"name": "ingest_evidence_fragment"},
                        {"name": "audit_candidate_summary"},
                        {"name": "evaluate_gate42_boundary"},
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
                payload = {"ok": ok, "status": status, "node_hash": node.node_hash if node else None}
            elif name == "audit_candidate_summary":
                res = audit_candidate_summary(
                    source_text=args["source_text"],
                    candidate_text=args["candidate_text"],
                    moral_truth=tuple(args.get("moral_truth", (0, 0))),
                    positive_law=tuple(args.get("positive_law", (0, 0))),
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
            except Exception as exc:  # fail closed with JSON-RPC error
                err = {
                    "jsonrpc": "2.0",
                    "id": None,
                    "error": {"code": -32603, "message": str(exc)},
                }
                sys.stdout.write(json.dumps(err) + "\n")
                sys.stdout.flush()


if __name__ == "__main__":
    HRDEpistemicMCPServer().run_stdio()

