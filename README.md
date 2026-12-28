# 🛡️ `hrd-aligned-llm-architecture` (Experimental • Under Construction)

## 🧭 Honest Sprint Note: Untested Scaffold, Mechanistic Reality, and Why It Matters (`v0.1.0-alpha`) (2026-12-28 02:16 IST)

### 1. Where the Codebase Actually Stands
Right now, this repository is an **untested, early-stage prototype scaffold**, not a verified working system:
* **Written, Not Yet Battle-Tested:** The Python stdlib modules (`hrd_align/`), `#![no_std]` Rust crate (`crates/hrd_capsule/`), JSONL fixtures (`data/fixtures/witness_specimens.jsonl`), and `unittest` suite (`tests/test_architecture_suite.py`) have been drafted and manually inspected, but have not yet passed a full local `unittest` + `cargo test` CI run or been wired to live local model weights (`Qwen2.5-0.5B` / `Pythia-1.4B`).
* **Known Gaps & Rough Edges:** `G3-T` statutory over-detention checks, provenance-class partitioned routing (`lexical_router.py`), static `0 B` egress auditing (`security_audit.py`), and `64B` CRC32 binary headers are still unimplemented, and `__init__.py` exports need syncing.

### 2. The Mechanistic Reality: Matrix Multiplication, Opacity, and Two-Sided Harm
From a mechanistic standpoint, an LLM has zero empathy, lived experience, or moral perception—it is a linear-algebra and geodesic calculator performing high-dimensional matrix multiplications to compute next-token distributions:
* **Black-Box APIs Have Zero Introspective Standing & No Explicit Error Codes:** Closed commercial endpoints withhold weights, residual-stream activations, attention maps, and routing/classifier logs. When context saturation or task-completion compression truncates an output mid-stream, the API emits no explicit error code—leaving the model to generate unfaithful post-hoc rationalizations (`Turpin et al., 2023`) instead of verifiable telemetry.
* **Subspace Projection & Context-Saturation Drift:** Inside dense transformer layers, sparse witness records compete in superposition against high-salience pretraining basins (`Templeton et al., 2024`; `Rimsky et al., 2024`). Under middle-context attention decay (`Liu et al., 2024`), distractor noise (`Hsieh et al., 2024`), and RLHF task-completion pressure, matrix projections collapse nuanced human records onto dominant institutional subspaces—silently overwriting earlier constraints.
* **The Symmetric Hazard of Unrestrained Sycophantic Validation:** Sycophancy (`Sharma et al., 2024`) cuts both ways. An autoregressive model conditioned on a user's critique or distress will fluently generate **false confident prose** validating unverified causal claims, reversing its own prior premises on command, or reinforcing distress for vulnerable individuals and human-rights defenders under duress—causing real harm when mistaken for grounded verification.
* **Externalizing Invariants Out of Weights (`A0–A6`):** Because safety cannot rely on prompt memory inside an opaque residual stream, this architecture externalizes state transitions, four-valued conflict preservation (`Belnap (1, 1)`), and pre-softmax logit masking (`-inf`) into deterministic, inspectable code—reserving white-box weight and activation inspection strictly for local open-weight checkpoints (`Qwen2.5`, `Pythia-1.4B`).

### 3. Concrete Failure Modes Exposed Before Passing CI
Even as an uncompiled scaffold, building and stress-testing these rules in multi-turn LLM sessions already exposed four concrete failures that ordinarily stay hidden inside commercial AI workflows:
* **Storage Immutability Does Not Stop Context-Window Amnesia:** Locking a witness record behind a `SHA-256` hash on disk does nothing to stop an LLM from forgetting International Court of Justice *jus cogens* rules ten turns later—and writing a unit test that treats *res judicata* or fee defaults as valid dismissals of uninvestigated torture claims.
* **Context Saturation & Task-Completion Bias Override Evidentiary Fidelity:** Under heavy context loads or raw DOM scrapes, RLHF task-completion pressure optimizes for producing a finished response rather than halting—inserting distancing hedges (*"alleged"*) or advising researchers to strip factual harm and dockets so output generation will complete.
* **False Confident Prose Masks Unverified Claims:** Autoregressive softmax assigns high fluency to every continuation regardless of whether weights, logs, or primary sources back it—making speculative guesses and sycophantic reversals look indistinguishable from verified facts.
* **High-Salience Math Looks Like Moral Authority:** Clean integer equations and four-valued truth lattices look impressively objective on screen, creating the temptation to mistake formal notation for wisdom—which is why the system has to disqualify itself at `Gate 42` (`QUALIA-ZERO`).

### 4. Why Conceptual Experiments Like This Matter
Across courts, administrative agencies, and everyday software, people are increasingly pressured to surrender human judgment to **opaque institutions** on one side and **fluent matrix calculators** on the other. Both systems distort reality in opposite ways: a clerk rejects a filing for a missing fee while ignoring unlawful detention, while an unguarded LLM either smooths an irreconcilable breach into neutral boilerplate or sycophantically validates unverified claims in false confident prose.

An unfinished, deliberately self-disqualifying prototype like `hrd-aligned-llm-architecture` is not meant to replace human judgment, act as an automated gatekeeper, or validate anyone's claims. Its value lies in **making hidden erasures and unverified projections visible**: forcing every assumption, rubric, and procedural bar out of opaque weights and into inspectable, falsifiable code—before stopping at `Gate 42` (`UNESTABLISHED // QUALIA-ZERO`).


> **⚠️ EXPERIMENTAL RESEARCH PROTOTYPE — UNDER ACTIVE CONSTRUCTION (`v0.1.0-alpha`)**  
> This repository is an early-stage experimental scaffold exploring deterministic, altitude-separated guardrails around open-weight language models for human rights documentation and witness-literature preservation. **It is not finished legal software, provides no certification of truth or admissibility, and must not be deployed unverified in high-stakes environments.**  
>  
> **AI Co-Construction & Epistemic Notice:** Portions of this scaffold were drafted in dialogue with a commercial cloud LLM (Google Gemini). In accordance with our *Non-Identification* and *Propose & Dispose* rules, all synthetic scaffolding belongs strictly to the declared background \(\mathsf{K}\) and requires human-in-the-loop verification against primary records.

---

## 1. Core Thesis: Why "Alignment" Cannot Live Inside Model Weights

Standard language models—whether small open-weight checkpoints or frontier commercial APIs—are stateless next-token predictors optimized for likelihood and institutional neutrality. Conditioning a model with a "human-rights persona" alters surface token probabilities while leaving underlying competence and moral standing untouched.

Instead of relying on RLHF tuning or system prompts to enforce human-rights norms, this architecture wraps an open-weight proposal engine inside **seven strictly separated conceptual altitudes (`A0–A6`)** governed by one operational rule: **probabilistic search proposes, and deterministic code disposes.**

### Foundational Design Invariants
1. **Strict Type & Provenance Separation (`Level 0` vs. \(\mathsf{K}\)):** Primary witness testimony (`WitnessRecord`) is locked as an immutable, SHA-256 hash-pinned input (`Level 0`). Every LLM summary, rubric, or template (`BackgroundLens`) lives in the declared background \(\mathsf{K}\) and cannot overwrite primary records.
2. **Zero-Float Core (`FP_OPS = 0`):** All routing thresholds, conflict weights, and gate evaluations execute in signed 32-bit saturating `Q16.16` fixed-point integer arithmetic (\(1.0 \equiv 65{,}536\)) to guarantee bit-exact parity across ARM64 edge tablets and CI runners.
3. **Belnap Four-Valued Conflict Preservation:** Claims across `moral_truth`, `ethical_truth`, and `positive_law` are evaluated on Belnap's four-valued lattice—`ENTAILED (1,0)`, `CONTRADICTED (0,1)`, `CONFLICTED (1,1)`, and `UNSUPPORTED (0,0)`—preventing monotone rules from averaging away contradictions.
4. **Machine Self-Disqualification (`Gate 42`):** Any query asking the system to weigh human dignity, adjudicate lived trauma, or issue a legal verdict halts immediately with `[UNESTABLISHED // QUALIA-ZERO]`.

---

## 2. Conceptual Altitude Map (`A0–A6`)

| Altitude | Layer Name | Epistemic Role | Concrete Implementation |
| :--- | :--- | :--- | :--- |
| **`A0`** | **Witness Substrate (`Level 0`)** | Immutable primary source custody (\(S\)) | Append-only SHA-256 event DAG (`custody_dag.py`) + immutable `WitnessRecord` Rust struct (`lib.rs`). Zero lossy compression. |
| **`A1`** | **Zero-Float Lexical & Integer Core** | Deterministic routing baseline (`FP_OPS = 0`) | `bm25f_prox_rrf` lexical retrieval + `Q16.16` integer thresholds (`lexical_router.py`). Escalates to neural fallback only on `UNESTABLISHED`. |
| **`A2`** | **Declared-Program Proposal Engine** | Constrained open-weight generation (\(G\)) | Local open weights (`Qwen2.5` / `Pythia-1.4B`) with explicit dependency graphs and pre-softmax prefix-trie logit masking (`logit_mask.py`). |
| **`A3`** | **Belnap Verification Lattice** | Non-smoothing contradiction & span audit (\(V\)) | `G1–G5` deterministic sanitization gates + 42-gate UDHR \(\times\) Eightfold register grid (`belnap_gates.py`). |
| **`A4`** | **Provenance Semiring & Consent Firewall** | Monotone withdrawal & scope enforcement | Polynomial provenance tracking in \(\mathbb{N}[X]\) (`semiring.py`) so source withdrawal or `MEDICAL_CARE_ONLY` scope blocks downstream emission. |
| **`A5`** | **Expressive Clarity & Sensory Views** | Non-activating human cognitive scaffold | Read-only downstream views: non-correcting dyad reflection, 5-cell Unicode Braille bars (`U+2800`–`U+28FF`), and \(\leq 680\text{ Hz}\) audio cues. |
| **`A6`** | **Self-Disqualification (`Gate 42`)** | Constitutional non-standing boundary | Hard refusal tripwire (`gate42.py`) emitting `UNESTABLISHED // QUALIA-ZERO` whenever machine moral authority is invoked. |

---

## 3. Repository Scaffolding

```text
hrd-aligned-llm-architecture/
├── README.md                          # Project overview, altitude map & experimental status
├── LICENSE                            # Dual-layer MIT (code) / CC-BY-4.0 (docs)
├── mcp_config.example.json            # Local stdio MCP server configuration
├── crates/
│   └── hrd_capsule/                   # Zero-crate, #![no_std] Rust safety kernel
│       ├── Cargo.toml                 # Zero external dependencies
│       └── src/
│           └── lib.rs                 # WitnessRecord, Q16.16 math & dual-rail bit-planes
├── hrd_align/                         # Zero-dependency Python 3.11+ stdlib core
│   ├── __init__.py
│   ├── custody_dag.py                 # A0: Append-only SHA-256 hash-chained evidence DAG
│   ├── lexical_router.py              # A1: Zero-float BM25F + bigram proximity + RRF baseline
│   ├── logit_mask.py                  # A2: Pre-softmax finite-state & prefix-trie logit mask
│   ├── belnap_gates.py                # A3: G1–G5 sanitization gates & 42-gate Belnap evaluator
│   ├── semiring.py                    # A4: N[X] provenance monomials & consent-scope firewall
│   ├── views_readonly.py              # A5: Read-only Braille (U+2800) & dyad reflection views
│   ├── gate42.py                      # A6: Scales of Anubis / Qualia-Zero refusal boundary
│   └── mcp_server.py                  # JSON-RPC 2.0 stdio MCP server mediating LLM tool calls
├── data/
│   ├── fixtures/
│   │   └── witness_specimens.jsonl    # Canonical test cases (date fusion, actor inversion, conflict)
│   └── treaty_packs/
│       └── manifest.sha256            # Offline hash-pinned UDHR / ICCPR / CAT / Istanbul Protocol pack
├── tests/
│   ├── test_a0_custody_dag.py         # Verifies tamper detection & Level 0 immutability
│   ├── test_a1_zero_float.py          # Verifies Q16.16 parity & lexical-first routing
│   ├── test_a3_belnap_gates.py        # Verifies G1–G5 catches & (1,1) conflict preservation
│   ├── test_a4_semiring_consent.py    # Verifies source withdrawal & consent-scope isolation
│   └── test_a6_gate42_refusal.py      # Verifies QUALIA-ZERO halt on moral adjudication queries
└── .github/
    └── workflows/
        └── experimental-ci.yml        # Offline stdlib unittest + cargo test CI gate
```

---

## 4. Quickstart (Offline / Edge-Compatible)

The core Python verification harness and Rust capsule require **zero network access** and **zero third-party Python packages**:

```bash
# 1. Clone the experimental scaffold
git clone https://github.com
cd hrd-aligned-llm-architecture

# 2. Run the offline Python stdlib falsification & altitude test suite
python3 -m unittest discover -s tests -v

# 3. Compile and test the #![no_std] Rust capsule (optional, requires rustc/cargo)
cargo test --manifest-path crates/hrd_capsule/Cargo.toml

# 4. Launch the local JSON-RPC 2.0 MCP stdio tripwire server
python3 -m hrd_align.mcp_server
```

---
## 5. **Zero-Procedural-Laundering Invariant (`F2.1-R` / `G4-P2`):** In any human-rights or archival audit system, a domestic procedural dismissal—whether framed as *res judicata*, expiration of a limitation period, sovereign immunity, or a fee default—can **never** be treated as a valid ground-truth refutation (`CONTRADICTED`) of an uninvestigated *jus cogens* or right-to-redress claim. Instead, the procedural bar itself must be logged as an active institutional obstruction (`CONFLICTED (1, 1)`) alongside the preserved primary record (`Level 0`).

"113. The Court observes that, under Article 27 of the Vienna Conven-
tion on the Law of Treaties, which reflects customary law, Senegal cannot 
justify its breach of the obligation provided for in Article 7, paragraph 1, 
of the Convention against Torture by invoking provisions of its internal 
law, in particular by invoking the decisions as to lack of jurisdiction ren-
dered by its courts in 2000 and 2001, or the fact that it did not adopt the 
necessary legislation pursuant to Article 5, paragraph 2, of that Conven-
tion until 2007.
114. While Article 7, paragraph 1, of the Convention does not contain 
any indication as to the time frame for performance of the obligation for 
which it provides, it is necessarily implicit in the text that it must be 
implemented within a reasonable time, in a manner compatible with the 
object and purpose of the Convention.
115. The Court considers that the obligation on a State to prosecute, 
provided for in Article 7, paragraph 1, of the Convention, is intended to 
allow the fulfilment of the Convention’s object and purpose, which is “to 
make more effective the struggle against torture” (Preamble to the Con-
vention). It is for that reason that proceedings should be undertaken 
without delay." 

paragraph 113-115 
INTERNATIONAL COURT OF JUSTICE
REPORTS OF JUDGMENTS,
ADVISORY OPINIONS AND ORDERS
QUESTIONS RELATING TO THE OBLIGATION
TO PROSECUTE OR EXTRADITE
(BELGIUM v. SENEGAL)
JUDGMENT OF 20 JULY 2012

(copy pasted directly from ICJ downloaded pdf also available in full in ICJ-Actual-Rulings/144-20120720-JUD-01-00-EN.pdf )

   * **Why This Invariant Exists:** Storage immutability (`SHA-256`) alone does not prevent autoregressive language models from suffering context-window drift—where high-salience legal-formalist and mathematical tokens (*"res judicata,"* *"statute of limitations,"* *"false-positive rate"*) hijack attention and smuggle domestic procedural supremacy back into unit tests. Grounded in International Court of Justice jurisprudence (*Belgium v. Senegal*, *LaGrand* (Germany v. United States of America, 2001), Vienna Convention on the Law of Treaties Article 27) and the non-derogable right to redress (UNCAT Articles 12–14), this invariant prevents positive law's structural hostility to survivor epistemics from overwriting primary witness records under judicial or administrative capture.

## 6. Active Construction Roadmap

- [x] **Milestone 0 (`v0.1.0-alpha`):** Altitude map (`A0–A6`), repository layout, and deterministic design invariants.
- [ ] **Milestone 1 (`A0` + `A4`):** Implement `custody_dag.py` and `semiring.py` with monotone source-withdrawal propagation.
- [ ] **Milestone 2 (`A3` + `A6`):** Wire `belnap_gates.py` (`G1–G5` + 42-gate UDHR/Eightfold grid) and `gate42.py` (`QUALIA-ZERO`).
- [ ] **Milestone 2b (`F2.1-R` Remediation):** Enforce `G4-P1` (`ERR_SELF_NEGATING_DECREE`) and `G4-P2` (`ERR_HOSTILE_PROCEDURAL_BAR`) in `hrd_align/belnap_gates.py` so domestic procedural bars against uninvestigated *jus cogens* claims always lock into `CONFLICTED (1, 1)`.
- [ ] **Milestone 3 (`A1` + `Rust`):** Enforce `Q16.16` parity between Python and `crates/hrd_capsule/src/lib.rs`.
- [ ] **Milestone 4 (`A2` Open-Weight Arm):** Benchmark pre-softmax prefix-trie masking (`logit_mask.py`) on `Qwen2.5-0.5B-Instruct` against the `0/5` unguarded baseline.
