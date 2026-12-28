# 🌉 Crosswalk & Restriction Map: `duat-42` $\leftrightarrow$ `hrd-aligned-llm-architecture`

**Status:** Active Architectural Crosswalk (`v0.1.0-alpha`)  
**Scope:** Mapping load-bearing deterministic primitives from `Borealiscodes/duat-42` into `Borealiscodes/hrd-aligned-llm-architecture` while quarantining thematic framing and LLM prior bleed.  
**Date:** December 28, 2026  

---

## Epistemic & Provenance Notice

> **Methodological Disclaimer:** This crosswalk was drafted with AI assistance (Google Gemini) and audited against repository artifacts. In keeping with our *Declared Background ($\mathsf{K}$)* rule, all rubrics, mappings, and code interfaces below are contestable engineering instruments—never moral authorities or legal determinations.

---

## 1 · Architectural Crosswalk (`duat-42` $\to$ `hrd_align` / `epistemic-core`)

| `duat-42` Component | Plain-CS Systems Primitive | Target Module in `hrd-aligned-llm-architecture` | Altitude | Integration Action |
| :--- | :--- | :--- | :--- | :--- |
| **Three Truth Registers**<br>(`moral`, `ethical`, `positive_law`) | Unmerged multi-register state tuple preventing procedural compliance (`positive_law`) from overwriting due-diligence failures (`ethical`) or human dignity (`moral`). | `hrd_align/belnap_gates.py`<br>`crates/hrd_capsule/src/lib.rs` | **`A3`** | **INTEGRATE:** Add `ethical_truth` to `audit_candidate_summary()` and compute the 3-register Belnap join (`moral ⊔ ethical ⊔ positive_law`). |
| **Empathy vs. Sympathy Split**<br>(*Preprint 03*) | Lexical & semantic guard blocking the demotion of cognitive fact-recognition (`empathy`) into *"partisan bias"* or *"sympathy."* | `hrd_align/belnap_gates.py`<br>(`G-ETH2` guard) | **`A3`** | **INTEGRATE:** Flag unentailed phrases (*"thumb on the scales,"* *"partisan sympathy,"* *"improper favoritism"*) via `ERR_EMPATHY_COLLAPSED_TO_SYMPATHY`. |
| **Declared Baseline in $\mathsf{K}$**<br>(UDHR & Intersectional Rubrics) | Explicit provenance tagging (`K:udhr_v1`) marking every statutory or normative rubric as a contestable background instrument rather than infallible truth. | `hrd_align/semiring.py`<br>`hrd_align/custody_dag.py` | **`A4`** | **INTEGRATE:** Prefix all rubric/template factors in $\mathbb{N}[X]$ monomials with `K:` so they remain separable from `Level 0` witness sources (`S`). |
| **Gate 41: Context & Synergy Gate** | Multi-axis compound-barrier check catching cases where single-axis rules read `(1, 0)` while overlapping barriers (indigence + displacement + disability) flip to `(0, 1)`. | `hrd_align/belnap_gates.py`<br>(`G41_CONTEXT_SYNERGY`) | **`A3`** | **INTEGRATE:** Evaluate compound barrier tags jointly before accepting single-axis procedural clearances. |
| **Belnap Four-Valued Lattice** | Monotone bilattice $\mathcal{B}_4 = \{(0,0), (1,0), (0,1), (1,1)\}$ preserving `(1, 1)` contradictions without averaging. | `hrd_align/belnap_gates.py`<br>`crates/hrd_capsule/src/lib.rs` | **`A3`** | **ALREADY ALIGNED:** Sync with `F2.1-R` (`G4-P1` / `G4-P2`) zero-procedural-laundering rules. |
| **Provenance Monomials ($\mathbb{N}[X]$)** | Monotone Boolean semiring evaluation propagating witness withdrawals without rebuilding the ledger. | `hrd_align/semiring.py` | **`A4`** | **ALREADY ALIGNED:** Connect to `MCP` `withdraw_witness` tool. |
| **SplitMix64 Pacing & Reflection Ring** | Deterministic PRNG permutation without replacement + non-correcting side-by-side dyad view. | `hrd_align/views_readonly.py` | **`A5`** | **OPTIONAL BRIDGE:** Expose as a read-only `stdio` MCP view (`format_dyad_reflection`) for human review. |
| **Gate 42: Machine Disqualification** | Hard refusal boundary halting execution with `UNESTABLISHED // QUALIA-ZERO` on moral or legal verdict queries. | `hrd_align/gate42.py`<br>`crates/hrd_capsule/src/lib.rs` | **`A6`** | **ALREADY ALIGNED:** Enforce as mandatory terminal gate on all paths. |

---

## 2 · Restriction Map (What to Quarantine & Strip)

To keep `hrd-aligned-llm-architecture` focused on deterministic verification and free from narrative bloat or LLM prior bleed, enforce four strict boundaries:

1. **Quarantine Mythological & Memoir Framing (`A5` Only):**
   * *What stays in `duat-42`:* Egyptian Duat cosmology, Scales of Anubis imagery, and Storyworth 42-day/42-week memoir pacing.
   * *Why:* Those metaphors serve `duat-42`'s reflective memoir purpose, whereas `hrd-aligned-llm-architecture` requires plain, auditable systems terminology (`Gate42Boundary`, `BelnapStatus`, `SanitizationAuditResult`).
2. **Ban Unsolicited Math in Moral & Legal Prose (`G2` / `A5` Rule):**
   * *What to strip:* Do not insert information-theoretic formulas (e.g., $I(E; A \mid V) = 1\text{ bit}$) into human-rights definitions or explanations of intersectionality.
   * *Why:* As documented in `duat-42`, injecting equations into moral arguments is an artifact of LLM mathematical priors that obscures lived human testimony. Keep integer `Q16.16` and `p/q` math strictly inside computational modules (`ratio.rs`, `lexical_router.py`).
3. **Zero Write Access from `duat-42` Rubrics to `Level 0` Custody:**
   * *Restriction:* Rubric evaluations (`GateEvaluation`) may only emit `BackgroundLens` (`K:`) records. They can never mutate or overwrite `WitnessRecord` (`Level 0`) entries in `CustodyDAG`.
4. **Zero-Procedural-Laundering Lock (`F2.1-R`):**
   * *Restriction:* Even when `positive_law` reads `(1, 0)` (procedural closure completed), neither `duat-42` nor `hrd_align` may classify a domestic procedural bar (*res judicata*, limitation period, immunity, fee default) as a valid refutation (`CONTRADICTED`) of an uninvestigated *jus cogens* or redress claim.

---

## 3 · Immediate Next Steps (Execution Sequence)

Follow this concrete 4-step sprint order to lock the crosswalk into code and CI:

- [ ] **Step 1 — Upgrade `hrd_align/belnap_gates.py` (3-Register + Anti-Laundering Patch):**
  * Add `G0_CONTEXT_CEILING` (`<= 60 KB` / raw DOM rejection).
  * Add `ethical_truth` to `audit_candidate_summary()` with `G-ETH` (`ERR_EMPATHY_COLLAPSED_TO_SYMPATHY`) and `G41` compound-barrier synergy checks.
  * Add `G4-P1` (`ERR_SELF_NEGATING_DECREE`) and `G4-P2` (`ERR_HOSTILE_PROCEDURAL_BAR`) enforcing `F2.1-R` (`CONFLICTED (1, 1)` lock on uninvestigated procedural bars).
- [ ] **Step 2 — Update `README.md` with Canonical Invariant #5:**
  * Add the **Zero-Procedural-Laundering Invariant (`F2.1-R`)** and **Multi-Session Zero-Prior Audit Protocol (`G-AUDIT-0`)** to `hrd-aligned-llm-architecture/README.md`.
- [ ] **Step 3 — Expand `tests/test_architecture_suite.py`:**
  * Add unit tests verifying: (a) 3-register `ethical_truth` vs. `positive_law` conflict detection, (b) `G-ETH` empathy-collapse catch, (c) `F2.1-R` refusal to launder *res judicata* / fee bars, and (d) full replay of agnostic `data/fixtures/witness_specimens.jsonl`.
- [ ] **Step 4 — Sync Rust Capsule (`crates/hrd_capsule/src/lib.rs`):**
  * Add `ethical: BelnapStatus` alongside `moral` and `positive_law` in the `#![no_std]` Rust struct and run `cargo test` + `python3 -m unittest discover -s tests -v` in offline CI (`0 B` egress).
