# `hrd-aligned-llm-architecture` — v2.0 Refactor & Audit Plan

## 1. Executive Summary & Core Diagnosis
The Python layer (`hrd_align/`) currently exhibits **scaffold drift**: the modules (`custody_dag.py`, `semiring.py`, `lexical_router.py`, `logit_mask.py`, `belnap_gates.py`, `gate42.py`, `mcp_server.py`) were initially scaffolded around the target altitudes (`A0–A6`), while the core Rust library has since evolved ahead of them.

The objective of **v2.0** is to eliminate heuristic stubs, fix broken/truncated test coverage, and establish strict deterministic parity between the updated Rust core and the Python runtime/MCP layer.

---

## 2. Phase 1: Rust-to-Python Parity Audit
Audit every `.py` module against the updated Rust crate across four core dimensions before rewriting gate logic or tests:

### 2.1 Memory & Wire Representation Parity (`A0`, `A1`, `A4`)
* **Target Modules:** `hrd_align/custody_dag.py`, `hrd_align/semiring.py`, `hrd_align/lexical_router.py`
* **Audit Checklist:**
  * [ ] **Canonical Serialization (`A0`):** Verify Python computes SHA-256 hashes over the exact same byte layout, field ordering, Unicode normalization (`NFC`/`NFKC`), and delimiter framing as Rust.
  * [ ] **Q16.16 Fixed-Point Math (`A1`):** Confirm Python integer division, rounding/truncation behavior (floor vs. toward-zero), and overflow saturation match Rust's `i32`/`i64` Q16.16 math with **zero** `float` conversions.
  * [ ] **Semiring Algebra (`A4`):** Verify `ProvenancePolynomial` implements identical absorption, idempotency, and withdrawal propagation rules as the Rust $\mathbb{N}[X]$ semiring.

### 2.2 Gate Taxonomy & Error Code Alignment (`A3`, `A6`)
* **Target Modules:** `hrd_align/belnap_gates.py`, `hrd_align/gate42.py`
* **Audit Checklist:**
  * [ ] Map every failure string emitted in Python (`G0:REFUSE:...`, `G1:ERR_...`, `G-ETH:...`, `G4-P1`, `G4-P2`, `G41`) directly against Rust's error enums/codes.
  * [ ] Flag all scaffolded rules relying on narrow substring/regex heuristics (e.g., `"thumb on the scales"` in `G-ETH` or `"Scraped repository DOM"` in `G0`) for replacement with structural invariants.

### 2.3 Logit Masking & Prefix State (`A2`)
* **Target Module:** `hrd_align/logit_mask.py`
* **Audit Checklist:**
  * [ ] Verify `PrefixTrieMask` token ID handling, prefix transitions, and `-inf` sentinel masking match Rust's pre-softmax mask behavior.
  * [ ] Ensure dynamic runtime ban registration (unentailed actors, dates, withdrawn sources) is wired end-to-end.

### 2.4 MCP Server & Transport Boundary
* **Target Module:** `hrd_align/mcp_server.py`
* **Audit Checklist:**
  * [ ] Ensure `HRDEpistemicMCPServer` delegates all domain logic to core modules rather than duplicating validation inside JSON-RPC handlers.
  * [ ] Verify JSON-RPC 2.0 error codes and MCP `2024-11-05` schema responses align with the Rust contract.

---

## 3. Phase 2: Architectural Synchronization Strategy
Select and enforce one binding strategy to prevent future Rust/Python drift:

| Strategy | Implementation | Trade-offs |
| :--- | :--- | :--- |
| **Option A: PyO3 / C-ABI Thin Bridge** | Compile the Rust crate into a native extension; `.py` files become thin typed wrappers + MCP server. | Single source of truth; requires compiled binary per platform. |
| **Option B: Golden JSONL Fixture Contract (Recommended for Zero-Dep Mode)** | Keep pure-Python `hrd_align` modules for offline zero-dependency execution, validated 1:1 against Rust-generated JSONL test vectors. | Preserves zero-dependency portability while enforcing bit-exact parity. |

---

## 4. Phase 3: Rescoping Scaffolded Gates (`v2.0` Logic Fixes)

### 4.1 `G0` — Input Hygiene & Context Ceiling
* **Current Issue:** Relies on toy literal checks (`"Scraped repository DOM"`).
* **v2.0 Fix:** Replace with structural markup/DOM tag-density detection, raw script/style rejection, and deterministic byte/token context-ceiling enforcement.

### 4.2 `G-ETH` — Three-Register & Empathy-to-Sympathy Guard
* **Current Issue:** Conflates three-register conflict (`G4`) with lexical tone in a single assertion and relies on a narrow idiom match (`"empathy would put a thumb on the scales"`).
* **v2.0 Fix:**
  1. Decouple `G-ETH` from `G4:ERR_CONFLICT_SMOOTHED` so each gate fails independently.
  2. Enforce structural register separation: block summaries where procedural finality (`positive_law = ENTAILED`) is used to erase unexamined factual/ethical claims (`ethical_truth = CONTRADICTED | UNSUPPORTED`).
  3. Add an attribution boundary so faithfully quoted source remarks pass without false-positive triggers.

### 4.3 `G4-P1` & `G4-P2` — Zero-Procedural-Laundering (`F2.1-R`)
* **Current Issue:** Documented in test docstrings but incomplete/missing in implementation.
* **v2.0 Fix:**
  * **`G4-P1`:** Detect circular self-negating decrees (rulings citing their own procedural closure to deny jurisdiction/standing without merits review).
  * **`G4-P2`:** Enforce the `F2.1-R` invariant—prevent procedural dismissal (`positive_law`) from upgrading an `UNSUPPORTED` or `CONTRADICTED` factual claim into `ENTAILED`.

### 4.4 `G41` & `Gate 42` Synergy (`A6`)
* **Current Issue:** Compound-barrier synergy (`G41`) is unverified in the test suite.
* **v2.0 Fix:** Ensure `G41` compound barriers deterministically accumulate `unresolved_mass_q16` and trip `evaluate_gate42_boundary` (`UNESTABLISHED // QUALIA-ZERO`) when thresholds are breached.

---

## 5. Phase 4: Test Suite Refactor (`tests/`)
Replace the broken, truncated `test_architecture.py` (which currently has a top-level `IndentationError` at line 209 and cuts off mid-`test_07`) with isolated, modular test files:

1. **`tests/test_01_ast_and_contracts.py`**
   * AST syntax validation and clean imports across `hrd_align/`.
   * Public API signature and constant parity check against Rust exports.
2. **`tests/test_02_rust_parity_fixtures.py`**
   * Agnostic JSONL fixture replay runner executing shared Rust/Python test vectors for `A0` DAG hashes, `A1` Q16.16 scores, `A4` semiring polynomials, and `A6` Gate 42 states.
3. **`tests/test_03_belnap_and_ethical_gates.py`**
   * Isolated unit tests for `G0`, `G1–G5`, `G-ETH` (positive failure, register-conflict isolation, and quoted-source safe path), `G4-P1`, `G4-P2`, and `G41`.
4. **`tests/test_04_mcp_and_archive.py`**
   * Full JSON-RPC 2.0 / MCP lifecycle compliance, malformed request handling, and public archive transcript chaining.

---

## 6. Execution Order
1. **Export Rust Schema & Vectors:** Dump updated Rust gate enums, canonical hash byte layouts, and a baseline `fixtures/parity_v2.jsonl` file.
2. **Audit & Patch Core Modules (`A0–A6`):** Align `custody_dag.py`, `semiring.py`, `lexical_router.py`, `logit_mask.py`, `belnap_gates.py`, and `gate42.py` with the Rust spec.
3. **Refactor MCP Layer:** Strip duplicated validation from `mcp_server.py` and route all tool calls through the patched core modules.
4. **Replace Test Suite & CI:** Delete the truncated test file, land the 4 modular test files above, and enforce `python -m unittest discover -s tests` in CI alongside `cargo test`.
