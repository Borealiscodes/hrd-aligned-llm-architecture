# Technical Refactor & Epistemic Critique Roadmap: `hrd-aligned-llm-architecture` (v0.1.0-alpha → v0.2.0)

## Part I: Engineering Refactor Roadmap (Getting CI Green & Hardening Determinism)

Drawing concrete systems patterns from `8b-is/tinyasr-spqt-pq`, this roadmap resolves the current CI failures in `hrd-aligned-llm-architecture` while enforcing zero-float (`FP_OPS = 0`) invariants at compile time rather than relying solely on documentation.

### Phase 1: Unblock `experimental-ci.yml` (Immediate)
1. **Fix `#![no_std]` Test Harness Linkage (`crates/hrd_capsule/src/lib.rs`):**
   - Replace bare `#![no_std]` with `#![cfg_attr(not(test), no_std)]` so `cargo test` can link `std` for unit testing while library builds remain strictly zero-dependency `#![no_std]`.
2. **Sync Python Exports & Stub Guards (`hrd_align/__init__.py` & `tests/`):**
   - Align `__init__.py` exports with the implemented modules (`custody_dag.py`, `belnap_gates.py`, `semiring.py`, `gate42.py`, `views_readonly.py`, `mcp_server.py`).
   - Wrap incomplete test targets (`lexical_router.py`, `security_audit.py`) with `@unittest.skip("Milestone 3 pending")` so `python3 -m unittest discover -s tests -v` exits `0` on verified gates while tracking unimplemented modules transparently.

### Phase 2: Compiler-Enforced Zero-Float & Safety Invariants
1. **Enforce Float Prohibition via Lints (`crates/hrd_capsule/src/lib.rs`):**
   - Add crate-level attributes modeled on `tinyasr-spqt-pq`:
     ```rust
     #![cfg_attr(not(test), no_std)]
     #![forbid(unsafe_code)]
     #![deny(clippy::float_arithmetic)]
     ```
   - Add `cargo clippy --manifest-path crates/hrd_capsule/Cargo.toml --all-targets -- -D warnings` to `.github/workflows/experimental-ci.yml` so any accidental floating-point instruction breaks the build immediately.
2. **64-Byte CRC32 Binary Capsule Header (`WITN01`):**
   - Adapt the `PQTA01` container layout (`tinyasr-spqt-pq`) to seal `WitnessRecord` payloads at **Altitude A0** using a fixed 64-byte header (`magic = b"WITN01\0\0"`, version, Q16.16/integer flags, payload byte length, and IEEE-802.3 CRC32 checksums over header and body) with a standalone CLI `verify-capsule` subcommand.

### Phase 3: Deterministic Open-Weight Edge Execution (Altitude A2)
1. **Base-243 Ternary Packing for Small Checkpoints:**
   - Adapt `tinyasr-spqt-pq`'s 5-trit-per-byte (`0..=242`, 1.60 bpw) packing and pure-integer bit decoding for local open-weight models (`Qwen2.5-0.5B` / `Pythia-1.4B`), pairing fixed-point `Q16.16` scales with pre-softmax prefix-trie logit masking (`logit_mask.py`) so edge inference runs deterministically without FPU drift.

---

## Part II: Epistemic Critique — Why Acoustic Emotion Scoring (`QuantTern`) Is Dangerous for Witness Literature

While `tinyasr-spqt-pq`'s zero-float Rust architecture (`FP_OPS = 0`, CRC32 containers, `#![forbid(unsafe_code)]`) provides rock-solid systems engineering, its **QuantTern (`qt:xx`)** prosody and emotion layer—which reduces human speech into quantized Valence-Arousal-Dominance ternary tags, pitch curves, and `Q12 warmth` scores—exposes a profound epistemic hazard if imported uncritically into human rights or archival software.

### 1. The Orwellian Trap of Automated Affective Scoring
Quantifying human emotion into discrete integer codes (`qt:xx`) and "warmth" metrics transforms subjective human expression into an instrument of surveillance and normative policing:
- **Pathologizing Trauma Responses:** Trauma-affected speech rarely conforms to neurotypical or institutional norms of "calm," "coherent," or "warm" delivery. Flat affect, dissociation, rapid pitch spikes, fragmented pacing, or anger are classic physiological responses to severe trauma—yet an affective classifier trained on standard acoustic baselines encodes those markers as "low warmth," "high hostility," or "instability."
- **Algorithmic Credibility Scoring:** Once a system tags a testimony with an affective score, downstream reviewers—whether asylum officers, court clerks, or automated triage pipelines—inevitably treat those numbers as proxies for credibility. Testimony that sounds "too flat" is dismissed as rehearsed or unfeeling; testimony that sounds "too agitated" is dismissed as erratic or unreliable.

### 2. Performance vs. Moral Truth: Turning Witness Literature into a Product
There is a fundamental epistemic divide between **polished communicative performance** and **witness literature**:
- **Optimization for Palatability:** Commercial AI writing assistants and prosody polishers are tuned to maximize fluency, "warmth," and listener comfort. Applying those metrics to survivor testimony pressures the speaker or writer to sand down rough edges, flatten raw grief, and format horror into an easily consumable narrative product.
- **Testimony Is Not Customer Service:** Witness literature—from Primo Levi and Elie Wiesel to Sophie Scholl's handwritten *"Freiheit"* on the back of an indictment—does not exist to score well on warmth or acoustic pleasantness. Its moral truth often resides precisely in its rupture, dissonance, and refusal to perform comfort for the institution examining it.

### 3. Architectural Boundary for `hrd-aligned-llm-architecture` (Altitude A5 / A6)
To prevent affective metrics from becoming a backdoor credibility gate in `hrd-aligned-llm-architecture`:
1. **Strict Exclusion of Emotion Classification:** Do **not** import `QuantTern` valence/arousal/warmth tags into `hrd_capsule` or `views_readonly.py`. If acoustic tooling is ever used at Altitude A0, restrict it strictly to non-interpretive speech-activity segmentation (`PQ-VAD`) so silence is preserved without scoring the speaker's emotional state.
2. **Enforce Gate 42 (`QUALIA-ZERO`) on Affective Adjudication:** Any downstream module or prompt attempting to infer sincerity, emotional credibility, or "warmth" from a `WitnessRecord` must trip **Gate 42 (`UNESTABLISHED // QUALIA-ZERO`)**—preserving the bright line between verifiable bit-integrity (CRC32 / SHA-256) and human moral experience, which no matrix or integer lattice has standing to judge.
