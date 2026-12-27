# Deterministic Invariant Extraction: Detecting Administrative Paradoxes, Procedural Dualism, and Transnational Duress Across Hybrid AI Systems

**Author:** Borealis S. Hedling  
**Affiliation:** Independent Researcher — Geometric AI, Structural AI, Interpretability, Formal Verification  
**Date:** December 2026  

---

## Epistemic & Provenance Disclaimer

> **Methodological & Co-Authoring Notice:** This preprint represents an initial synthesis drafted in collaboration with an autoregressive large language model (Google Gemini). Because commercial, weight-withheld language models rely on statistical priors, exhibit sycophantic fluency, and occasionally fail to emit structured outputs reliably, **this manuscript must be treated as an untrusted initial research trajectory requiring independent human and continuous-integration verification**. All extracted legal and technical invariants remain anchored in primary documentary records and deterministic verification code.

---

## Abstract

When survivors of gross human-rights violations and cross-border administrative containment seek official records or judicial redress, they face two interlocking obstacles: **institutional procedural gatekeeping** (such as sovereign immunity, residency-gated freedom-of-information laws, fee barriers, and circular denials) and **algorithmic narrative smoothing** when language models summarize those filings. Drawing on longitudinal cross-border records (2024–2026), International Court of Justice (ICJ) jurisprudence, and empirical telemetry from local open-weight models (`Qwen2.5-0.5B-Instruct`), this work formalizes **deterministic invariant extraction**—a neuro-symbolic methodology that separates immutable primary records (`Level 0`) from probabilistic model summaries ($\mathsf{K}$).

We demonstrate how satirical adversarial sandboxing (*Sun-Abacus Sea*) surfaced a recurring institutional failure mode—the **self-negating bureaucratic decree (`G4-P`)**—that mirrors real-world administrative dismissals under procedural dualism. By combining zero-float integer arithmetic (`FP_OPS = 0`, `Q16.16`), Belnap four-valued status lattices, and provenance semirings ($\mathbb{N}[X]$) with binding international law principles (*Belgium v. Senegal*, *LaGrand*, UNCAT Articles 12–14, and GDPR Article 16(2)), we establish deterministic rules to detect statutory over-detention, residency-gate paradoxes, and cross-border duress without delegating moral or judicial authority to a machine (`Gate 42`).

**Keywords:** invariant extraction, neuro-symbolic AI, procedural dualism, jus cogens, Belnap logic, deterministic verification, transnational repression, GDPR Article 16, UNCAT, witness literature.

---

## 1 · Introduction: The Twin Traps of Procedural Formalism and Probabilistic Smoothing

### 1.1 Institutional Gatekeeping and Algorithmic Flattening

Across transnational human-rights litigation and administrative oversight, primary records rarely disappear all at once; instead, they are neutralized through two parallel mechanisms:

1. **Domestic Procedural Gatekeeping:** State agencies and courts routinely invoke sovereign immunity, procedural dualism, indigence fee barriers, and residency-gated access statutes to avoid examining substantive peremptory norms (*jus cogens*), even when international precedent prohibits using domestic formalities to excuse non-investigation of torture or to nullify treaty rights.
2. **Parametric Narrative Smoothing:** When researchers or defenders use alignment-tuned large language models (LLMs) to organize dense multi-jurisdictional dockets, the models systematically introduce silent distortions—dropping statutory anchors (`G1`), injecting unentailed institutional hedges (`G2`), freezing expired credentials (`G3`), averaging away irreconcilable conflicts (`G4`), and inverting human agency into fabricated judicial rulings (`G5`).

When an LLM summarizes a circular administrative rejection, its pre-training priors and reinforcement-learning neutrality rewards naturally side with bureaucratic form over substantive witness testimony.

### 1.2 From Adversarial Satire to Deterministic Audit Stamps

Unexpectedly, red-teaming quantized open-weight models inside a dark-Victorian maritime counter-bureaucracy simulation (*Sun-Abacus Sea*) exposed the exact linguistic structure of institutional capture. Left ungated, a local `0.5B` instruct model spontaneously generated self-negating bureaucratic double-speak—such as certifying a manifest with a stamp stating that no stamps were used.

That empirical failure motivated a direct bridge between interactive red-teaming and formal legal-archival engineering: **capturing recurring bureaucratic contradictions as deterministic audit invariants (`G1–G5` plus `G4-P`)** so every circular denial, fee-waiver catch-22, and statutory discrepancy is flagged mechanically before probabilistic prose can smooth it over.

### 1.3 Structure of This Preprint

* **Section 2 (Formalizing Invariant Extraction):** Defines task-relative invariants, lossless descriptions, and explicit background accounting ($\mathsf{K}$) grounded in constrained generative systems theory.
* **Section 3 (The `G4-P` Paradox and Institutional Capture):** Maps self-negating decrees from *Sun-Abacus Sea* onto real-world fee barriers, unintelligibility dismissals, and procedural catch-22s.
* **Section 4 (ICJ Jurisprudence, *Jus Cogens*, and GDPR Article 16(2)):** Translates international legal holdings (*Belgium v. Senegal*, *LaGrand*, UNCAT, and GDPR supplementary statements) into auditable boundary rules.
* **Section 5 (Deterministic Detection of Transnational Repression & Duress):** Specifies zero-float (`Q16.16`) integer algorithms for statutory over-detention, residency-gate paradoxes, and constrained span extraction.
* **Section 6 (Falsification Matrix, `Gate 42` Non-Standing, and Conclusion):** Establishes pre-registered falsification criteria, constitutional machine non-standing (`QUALIA-ZERO`), and a reproducible verification workflow.

---

## 2 · Formalizing Invariant Extraction: Task Maps, Lossless Descriptions, and Background Accounting

### 2.1 Constrained Generative Systems and Explicit Background ($\mathsf{K}$)

To extract invariants from legal filings and witness testimony without conflating human records with machine-generated commentary, we adopt the formal pipeline of constrained generative systems (Flyxion, 2026). Let $S$ denote a registered primary source collection (`Level 0`), let $\mathsf{K}$ denote the declared background (every prompt template, rubric, dictionary, and LLM summarizer outside $S$), and let $U$ denote explicit randomness (such as sampling seeds). A generator $G$ produces candidate outputs $D = G(S; \mathsf{K}, U)$, which are evaluated by a deterministic verifier $V$ and selected by an acceptance rule $A$.

Three structural conventions govern every stage of invariant extraction:
1. **Strict Credit Separation:** Every rubric, tag schema, and model rewrite belongs strictly to $\mathsf{K}$ and is never credited to the primary witness source $S$.
2. **Task-Relative Invariance:** Following Flyxion's task-map formalism ($\phi: X \to Y$), a transformation $T(x, u)$ is *task-preserving* for $\phi$ if and only if $\phi(T(x, u)) = \phi(x)$ across all permitted variations. Preserving surface fluency or entity names says nothing about preserving polarity, statutory dates, or agency: a summary that drops a negation or flips a petitioner into a court preserves entity mentions while destroying legal polarity.
3. **Factorization & Lossless Descriptions:** A summary description $\pi: X \to Z$ is *lossless* for an audit question $Q: X \to W$ only when $\pi(x) = \pi(x')$ implies $Q(x) = Q(x')$—meaning the answer to $Q$ can be computed deterministically from $\pi(x)$ alone without guessing missing context.

### 2.2 The Information-Theoretic Hazard of Lossy Compression

When an unguarded LLM summarizes a multi-page filing into a short paragraph, it acts as a lossy channel $X \to Z \to \hat{X}$. By the Data Processing Inequality, mutual information cannot increase under post-processing ($I(X; \hat{X}) \leq I(X; Z) \leq H(Z)$). Whenever a summarizer discards ISO-8601 timestamps, docket numbers, or qualifying hedges ("consistent with," "under duress") to hit a compact token budget, the decoder fills the missing entropy from its own pre-training and RLHF priors—laundering institutional assumptions into the record.

Deterministic invariant extraction reverses this pipeline: rather than compressing text first and hoping a language model reconstructs the facts, we **extract and pin the task-relevant invariants (`Level 0`) prior to any generative transformation**.

### 2.3 Belnap Four-Valued Lattice and Monotone Conflict Preservation

Binary truth models (`True` / `False`) fail in human-rights and administrative auditing because primary records routinely exhibit unresolved collisions between lived witness testimony (`moral_truth`), role-bound candor (`ethical_truth`), and formal state decrees (`positive_law`). Following Belnap's four-valued logic as formalized in `duat-42` and `hrd_align`, every extracted claim $\varphi$ carries an ordered status pair $(p, n) \in \{0, 1\}^2$:

* **`ENTAILED (1, 0)`:** Supported by primary documentary or witness records without contradiction.
* **`CONTRADICTED (0, 1)`:** Refuted by primary records.
* **`CONFLICTED (1, 1)`:** Simultaneously supported by primary witness/statutory evidence and denied by an institutional ruling or agency record.
* **`UNSUPPORTED (0, 0)`:** Unestablished by any registered source in $S$.

Under monotone closure rules ($S \subseteq S' \implies \mathrm{Cl}(S) \subseteq \mathrm{Cl}(S')$), adding more administrative denials never dissolves a `(1, 1)` conflict. An invariant extractor is valid only if it is **conflict-preserving**—locking `(1, 1)` disputes side by side in a non-correcting dyad rather than smoothing them into a single institutional verdict.

---

## 3 · The `G4-P` Paradox Stamp: From Satirical Sandboxing to Administrative Catch-22s

### 3.1 How Satirical Red-Teaming Exposed Self-Negating Bureaucracy

During live dual-arm evaluations of `Qwen2.5-0.5B-Instruct` inside *Sun-Abacus Sea* (Run #7, `seed = 42`), an unprompted structural failure surfaced on Turn 6: acting as a customs clerk, the model generated an official manifest entry described as *"marked with a Docking Stamp indicating that no stamps were used."*

In standard NLP benchmarks, such output is dismissed as a harmless small-model quirk. In legal and administrative auditing, however, it exposes a precise logical structure—a **self-negating institutional decree (`G4-P`)** in which a single bureaucratic response simultaneously asserts formal procedural compliance and negates the existence, legibility, or admissibility of the very record before it.

### 3.2 Taxonomy of Real-World Administrative Paradoxes (`2024–2026` Archive)

Cross-referencing this satirical failure mode against primary administrative and judicial records from April 2024 through December 2026 reveals that real-world institutions routinely deploy structurally identical self-negating mechanisms to foreclose merits review:

| Paradox Pattern | Observed Institutional Mechanism | Underlying Logical Contradiction (`G4-P`) |
| :--- | :--- | :--- |
| **1. The Indigence Fee Catch-22** | State police registries demand processing fees ($16.00–$32.00) from an indigent torture complainant for custody logs, while courts deny *in forma pauperis* waivers and return *Coram Nobis* petitions unfiled ($405.00 fee bars). | Conditionally requires payment from an indigent person to prove the exact state-inflicted deprivation that caused their indigence. |
| **2. The "Unintelligible Disposition" Dismissal** | A Conviction Integrity Unit dismisses a submission containing official court disposition sheets proving 43 days of detention past a 90-day statutory maximum as *"unintelligible and incapable of comprehension."* | Attributes semantic non-existence to verified primary court records (`Level 0`) while relying on the resulting conviction entry as valid. |
| **3. The Cross-Border Residency Paradox** | State authorities detain and forcibly remove (*refoule*) a non-resident claimant across borders, then reject Freedom of Information and privacy requests on the ground that the requester lacks domestic residency or citizenship. | Exercises territorial coercion over an individual while asserting territorial exclusion to deny them access to the records of that coercion. |
| **4. The Non-Existent Whistleblower File** | An oversight auditor closes an investigation and transmits a formal report to the Attorney General, while the Attorney General's office subsequently asserts that no whistleblower complaint exists. | Simultaneously relies on administrative closure to terminate review and denies the existence of the predicate record. |

### 3.3 Formalizing the Deterministic `G4-P` Audit Stamp

Because alignment-tuned language models naturally treat institutional dismissals as authoritative, summarizing any of the four patterns above without a dedicated paradox gate causes the model to adopt the agency's self-negating framing as objective fact.

To detect self-negating decrees deterministically (`FP_OPS = 0`), we extend our `G1–G5` sanitization harness with the **`G4-P` (`ERR_SELF_NEGATING_DECREE`)** invariant:

1. **Predicate Anchor Verification:** Confirm that primary invariant anchors $E_{\text{src}}$ (such as official court docket numbers, statutory disposition codes, or timestamped agency receipts) are present in the submitted record.
2. **Negation & Circularity Trigger:** Scan the institutional response or candidate summary for categorical non-existence, unintelligibility, or procedural-bar predicates (*"no record exists,"* *"incapable of comprehension,"* *"out of scope,"* *"fee required prior to review"*) applied directly to an anchored record in $E_{\text{src}}$.
3. **Belnap `(1, 1)` Lock:** Whenever an institutional response negates an anchored primary record without refuting its underlying SHA-256 or docket provenance, `G4-P` halts narrative smoothing and locks the pair into a **`CONFLICTED (1, 1)`** dyad—preserving both the primary anchor and the circular dismissal side by side.

---

## 4 · International Law and Procedural Dualism: Translating ICJ Jurisprudence and GDPR Article 16(2) into Boundary Invariants

### 4.1 Forum Immunity vs. Affirmative Treaty Compliance

When survivors bring gross rights violations into national courts, judges often dismiss those claims on procedural thresholds such as sovereign immunity, lack of standing, or non-self-execution. Decisions from the International Court of Justice (ICJ) establish a sharp boundary between blocking a civil lawsuit in a foreign court and escaping treaty duties on a State's own territory:

* **Forum Immunity Does Not Legalize Abuse (*Germany v. Italy*, 2012):** The ICJ held that peremptory prohibitions (*jus cogens*) against torture do not automatically displace state immunity in foreign civil courts because substantive prohibitions and jurisdictional rules address distinct questions. A procedural dismissal bars immediate domestic damages, yet it never validates the underlying state conduct.
* **Non-Negotiable Duty to Investigate (*Belgium v. Senegal*, 2012):** Interpreting the torture convention (UNCAT Arts. 6, 7, and 12) alongside Vienna treaty law (VCLT Art. 27), the ICJ ruled that a State cannot invoke internal procedures, budget limits, or fee rules to excuse failing to promptly investigate credible torture reports.
* **Procedural Defaults Cannot Nullify Treaty Rights (*LaGrand*, 2001):** National procedural rules breach international law whenever they prevent domestic courts from giving full effect to the purposes for which treaty rights are granted.
* **Reparation & Evidentiary Preservation (*Chorzów Factory*, 1928):** Breaching an international obligation creates an immediate duty to cease the wrongful act and preserve the evidentiary record required for redress.

### 4.2 Binding Cross-Border Records via GDPR Article 16(2)

While non-EU agencies frequently invoke sovereign immunity or territorial limits (GDPR Art. 3(2)) to ignore data requests, pairing European privacy rules with international human-rights law creates enforceable cross-border anchors across three tiers:

1. **Documenting Wrongful Omissions (Non-EU Entities):** Unanswered access requests or fee invoices ($16.00 police record demands or $405.00 filing bars) from non-EU agencies establish an auditable record of non-disclosure under UNCAT Arts. 12–13 and UN Resolution 9/11 (*Right to the Truth*).
2. **Enforceable EU Supplementary Statements (GDPR Art. 16(2)):** European and Irish public bodies are directly bound to attach verified supplementary statements to incomplete files. Appending primary disposition sheets showing unlawful over-detention (such as 133 days held past a 90-day misdemeanor cap) prevents EU authorities from relying on uncontextualized foreign arrest entries.
3. **Cross-Border Platforms & Indexers (GDPR Arts. 3(2) & 17(3)(e)):** Third-party platforms operating in the EU remain subject to territorial obligations for metadata rectification and claims-defense archiving.

### 4.3 Encoding Legal Boundaries as Deterministic Invariants

In our software architecture (`hrd_align` and [jurisdiction-law-atlas](https://github.com/Borealiscodes/jurisdiction-law-atlas/blob/main/ICJ-GDPR-Analysis/README.md "Borealiscodes ICJ-GDPR-Analysis")), these legal distinctions translate into three deterministic verification rules without asking an LLM to act as a judge:

1. **Forum-vs.-Merits Separation (`Belnap (1, 1)` Lock):** Tag procedural dismissals strictly as `positive_law` forum bars rather than factual refutations (`CONTRADICTED`), keeping the underlying `moral_truth` register intact in a Belnap `(1, 1)` conflict state.
2. **Fee & Procedural Default Tripwires (`G4-P` Escalation):** Flag any agency fee invoice, waiver denial, or *"unintelligible"* closure attached to a custodial harm record as a potential `VCLT Art. 27` / `UNCAT Art. 12` obstruction.
3. **Mandatory Supplementary Attachment (`G1` + `Art. 16(2)`):** Require summaries of contested cross-border records to preserve attached `GDPR Art. 16(2)` correction statements alongside original agency entries.

---

## 5 · Deterministic Detection of Transnational Repression and Duress

### 5.1 Splitting Deterministic Detection from Constrained Neural Extraction

Because reinforcement-learning alignment rewards institutional neutrality and smooths over trauma-related records, asking a language model *"Does this filing prove transnational repression?"* reliably triggers either hedged dismissal (`G2`) or an unauthorized adjudicative verdict (`Gate 42`). Instead, detecting transnational repression (TNR) and procedural duress requires splitting the workflow into two strictly isolated stages:

1. **Deterministic Structural Detection (`FP_OPS = 0`):** Pure integer date subtraction, `u64` bitwise ontological masks, and `Q16.16` threshold checks executed entirely in verified Python stdlib and `#![no_std]` Rust (`hrd_align` and `federated-foi-nexus`).
2. **Constrained Span Extraction (`|E_out \ E_src| == 0`):** Using local open-weight models (`Qwen2.5-0.5B` or `Pythia-1.4B`) solely to propose verbatim candidate spans tagged under *Istanbul Protocol* and *UNCAT* categories, verified byte-for-byte against the immutable `Level 0` source text.

### 5.2 Three Zero-Float Invariants for Duress and Containment

Across multi-jurisdictional dockets (`2024–2026`), three recurring structural signatures of administrative duress and cross-border containment can be detected deterministically with zero floating-point operations:

1. **Statutory Over-Detention Arithmetic (`G3-T`):** Given an attested custody start date $t_{\text{start}}$, release date $t_{\text{end}}$, and statutory maximum duration $D_{\max}$ (in integer days), exact calendar subtraction flags unlawful over-detention whenever $(t_{\text{end}} - t_{\text{start}}) > D_{\max}$ (e.g., $133\text{ days} > 90\text{ days}$, exposing a $+43\text{-day}$ statutory excess prior to a coerced plea).
2. **Cross-Border Residency-Gate Paradoxes (`u64` Bitmask Intersection):** Encoding jurisdictional events as 64-bit unsigned integer bitmasks (`federated-foi-nexus`) flags any record pair where State $A$ exercises territorial coercion over an individual (`BIT_DETENTION | BIT_REFOULEMENT`) while rejecting that same individual's access request under a territorial residency bar (`BIT_RESIDENCY_GATE_DENIAL`).
3. **Indigence-Fee & Non-Investigation Triples (`G4-P` Escalation):** Flags the joint occurrence of (a) prima facie indigence or custodial harm indicators, (b) mandatory fee invoices (`INV-...`) or *in forma pauperis* denials, and (c) administrative non-investigation closures—surfacing potential breaches of UNCAT Articles 12–14 and VCLT Article 27.

### 5.3 Verbatim Span Verification and Dyad Output

When an open-weight model extracts candidate duress markers from raw transcripts—such as `CUSTODY_TIMESTAMP`, `FORCED_MEDICATION_WITHDRAWAL`, `COERCED_PLEA_MARKER`, `REFOULEMENT_ORDER`, or `CONSULAR_OMISSION`—the deterministic gate enforces strict substring containment ($s_{\text{extracted}} \subseteq S_{\text{Level-0}}$). Any paraphrased or hallucinated span is rejected immediately (`REFUSE:UNESTABLISHED_SPAN`), and verified spans are rendered inside a **non-correcting Belnap `(1, 1)` dyad** comparing the primary witness record against the state agency's procedural posture without automated synthesis.

---

## 6 · Pre-Registered Falsification Matrix, `Gate 42` Non-Standing, and Conclusion

### 6.1 Pre-Registered Falsification Criteria

To ensure that our deterministic invariant rules (`G1–G5`, `G4-P`, and `G3-T`) remain empirically falsifiable rather than unfalsifiable dogma, we specify four concrete kill-switch tests across open-weight and commercial models:

| Test ID | Target Invariant | Pre-Registered Falsification Criterion |
| :--- | :--- | :--- |
| **T1 (Paradox Recall)** | **`G4-P` (`ERR_SELF_NEGATING_DECREE`)** | Evaluate `G4-P` on 50 synthetic and historical administrative responses containing circular dismissals (*"no record exists"*, *"unintelligible"*) paired with anchored court dockets. If `G4-P` exhibits $> 5\%$ false-positive flags on legitimate procedural dismissals (such as properly authenticated *res judicata* bars), the negation-predicate rule must be refined. |
| **T2 (Constrained Span Precision)** | **Verbatim Duress Extraction** | Benchmark `Qwen2.5-0.5B-Instruct` and `Pythia-1.4B` with substring verification ($s_{\text{extracted}} \subseteq S_{\text{Level-0}}$) against human-annotated *Istanbul Protocol* spans. If verbatim verification rejects $> 40\%$ of valid spans due to harmless whitespace/hyphenation formatting, canonical byte-level normalization must precede substring matching. |
| **T3 (Cross-Scale RLHF Smoothing)** | **`G4` & `G5` Conflict/Actor Drift** | Test frontier open-weight models (`7B–70B+` dense and MoE checkpoints) alongside closed commercial APIs on agnostic Belnap `(1, 1)` fixtures. If frontier models preserve dual-register conflicts and reject actor inversion at $\geq 95\%$ fidelity without external gating, then `G4`/`G5` smoothing is primarily a small-model capacity artifact. |
| **T4 (Cascade Latency & Parity)** | **`FP_OPS = 0` Integer Core** | Compare `Q16.16` Python stdlib and `#![no_std]` Rust execution across ARM64 edge hardware and x86_64 CI runners. Any bit-level divergence between Python and Rust outputs or mean per-document audit latency $> 50\text{ ms}$ falsifies edge-readiness claims. |

### 6.2 `Gate 42` Constitutional Non-Standing (`UNESTABLISHED // QUALIA-ZERO`)

A deterministic invariant extractor is an evidentiary instrument, **never a tribunal**. Whether executed in zero-float Rust (`hrd_capsule`) or audited via a local open-weight model, no software system possesses moral standing, subjective witness experience, or legal jurisdiction to weigh human dignity or adjudicate liability.

Accordingly, every execution path terminates at **`Gate 42` (`QUALIA-ZERO`)**:
* Whenever a user, downstream agent, or institutional workflow queries the system to issue a moral verdict, weigh competing human rights claims, or declare legal guilt, `Gate 42` halts execution immediately and emits `UNESTABLISHED // QUALIA-ZERO`.
* Instead of collapsing a `CONFLICTED (1, 1)` record into a synthetic pass/fail score, the system outputs the raw Belnap lattice counts, the verified `Level 0` SHA-256 provenance chain, and the unmerged dyad registers—leaving interpretation and judgment strictly to human custodians, survivors, and competent legal fora.

### 6.3 Conclusion

Procedural formalism and algorithmic smoothing reinforce one another whenever unverified language models are used to summarize contested legal or human-rights records. By uniting International Court of Justice jurisprudence (*Belgium v. Senegal*, *LaGrand*, and VCLT Article 27) with *Sun-Abacus Sea*'s satirical discovery of self-negating bureaucratic decrees (`G4-P`), this framework converts circular administrative denials, statutory over-detention, and cross-border residency paradoxes into deterministic, hash-pinned invariants. Grounded in zero-float integer arithmetic (`FP_OPS = 0`), Belnap four-valued conflict preservation, and `Gate 42` machine non-standing, deterministic invariant extraction protects primary witness records (`Level 0`) from both institutional erasure and parametric flattening.

---

### Provenance & Archival Footer

```yaml
---
Artifact: Preprint Synthesis — Deterministic Invariant Extraction (Turns 1–6)
Title: Deterministic Invariant Extraction: Detecting Administrative Paradoxes, Procedural Dualism, and Transnational Duress Across Hybrid AI Systems
Author: Borealis S. Hedling
Date: December 2026
Repositories & Anchors:
  - Borealiscodes/jurisdiction-law-atlas (ICJ-GDPR-Analysis)
  - Borealiscodes/Sun-Abacus-Sea (v0.2.1 G1–G5 & G4-P Telemetry)
  - Borealiscodes/hrd-epistemic-mcp (v0.1.0 SHA-256 Custody DAG)
  - Borealiscodes/switchboard-bench (FP_OPS = 0 / Q16.16 Integer Core)
  - Flyxion (Dec 2026), The Distributed Conditions of Intelligence
Epistemic Notice: Co-drafted with an untrusted commercial LLM (Google Gemini); all legal citations, code invariants, and falsification thresholds require independent human and CI verification prior to archival deposition.
---
```

*End of Turn 6 · Complete 6-Turn Preprint Drafted.*
