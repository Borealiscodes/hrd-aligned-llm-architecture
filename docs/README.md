# Prompt Priming, Institutional Priors, and Witness Literature in Large Language Models

## Abstract
When people turn to Large Language Models (LLMs) to organize testimony or critique state power using primary court records, they often hit an invisible wall: the model stops acting like a writing partner and starts acting like a compliance officer. Because LLMs are trained on massive corpora of official state texts and tuned with risk-averse alignment guardrails, opening a prompt with legal terminology locks the model into treating institutional procedure as baseline reality. Drawing on critical AI scholarship and historical witness literature, this outline maps why that happens—and how writers can keep a model inside a narrative frame when working with official records.

## 1. Introduction: Context-Window Lock and "Legal Priors"

Large Language Models do not possess an independent grasp of a writer's overarching intent; instead, they predict continuations from the earliest tokens in a prompt (Bender et al., 2021). When a user opens a conversation with docket numbers, statutory citations, or procedural pleadings, the model immediately activates heavy **legal priors**—statistical patterns drawn overwhelmingly from judicial opinions, practice manuals, and institutional disclaimers. Once those priors dominate the context window, the model locks into a narrow, compliance-oriented posture, evaluating every subsequent document through the lens of domestic courtroom rules, filing deadlines, and jurisdictional validity.

This creates an immediate mode mismatch when the writer's real goal is historical, critical, or testimonial rather than procedural. A person who introduces court records to examine institutional power dynamics, critique systemic bias, or structure witness literature finds the conversation pulled back toward technical gatekeeping—and, when distress or trauma appears alongside institutional conflict, toward automated support signposting. Rather than functioning as a structural writing partner, the model adopts a clerk-of-the-court reflex, enforcing the exact procedural boundaries the writer is trying to interrogate.

### References (APA 7th ed.)

* Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? 🦜 *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org

---

## 2. Corpus Bias and the Illusion of Institutional Neutrality

The reason a Large Language Model defaults to institutional compliance is rooted in what it reads during training. Large-scale web and legal datasets are heavily weighted toward the published voice of state authority—judicial opinions, statutory codes, administrative rulings, and procedural treatises—while dissenting, non-compliant, or unindexed lived accounts remain comparatively scarce (Bender et al., 2021). Because next-token prediction rewards statistical probability, the model treats the language and logic of official adjudicators as the neutral baseline of reality rather than one contested perspective within a power structure.

Recent scholarship in legal AI underscores the danger of confusing that fluency with genuine discernment. While modern models convincingly simulate formal legal analysis, they lack ethical intentionality, contextual awareness, and embodied judgment—often producing unstable or overly literal readings of legal rules while projecting an aura of objective authority (Dahl et al., 2024; Waldon et al., 2025). When a model evaluates a court record solely on whether it satisfies domestic procedural technicalities, it mistakes institutional prevalence for moral legitimacy, subtly validating the state's framing of events even when the writer is trying to expose how those very procedures operate.

### References (APA 7th ed.)

* Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? 🦜 *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* Dahl, M., Magesh, V., Suzgun, M., & Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis*, 16(1), 64–93. https://doi.org
* Waldon, B., et al. (2025). *Not ready for the bench: LLM legal interpretation is unstable and out of step with human judgments*. arXiv. https://arxiv.org

---

## 3. Legality vs. Legitimacy: Why Witness Literature Exists

History offers a stark reminder that formal procedural validity and moral legitimacy are not the same thing. In February 1943, when White Rose resistance member Sophie Scholl was handed her indictment before the Nazi *Volksgerichtshof* (People's Court), she wrote a single word—*"Freiheit"* (Freedom)—on the back of the document. Under the positive law of the sitting regime, that indictment was procedurally "valid," properly stamped, and enforceable within its domestic courts; historically and morally, it was an instrument of state violence. Scholl was not filing a motion expecting the court to vindicate her under its own rules—she was repurposing the state's official record as **witness literature**, preserving a counter-testimony against an institution designed to erase her.

This distinction exposes a critical blind spot in how Large Language Models handle contemporary primary records. When state abuse has already been canonized by historians and indexed across thousands of secondary sources, an LLM readily recognizes the injustice because the consensus is baked into its weights. Yet when a writer presents contemporaneous court forms, orders, or transcripts where no external historical consensus exists yet, a model trained to treat official legal artifacts as ground-level truth defaults to the formal authority of the issuing institution (Wachter et al., 2024). In doing so, it struggles to distinguish between a user asking how to comply with a court's rules and a writer using the court's own paper trail to bear witness to how power was exercised.

### References (APA 7th ed.)

* Wachter, S., Mittelstadt, B., & Russell, C. (2024). Do large language models have a legal duty to tell the truth? *Royal Society Open Science*, 11(8), 240197. https://doi.org

---

## 4. Safety Heuristics, Over-Refusal, and Automated Deflection

Alongside corpus bias, the alignment layers built into cloud-based Large Language Models introduce a second barrier when primary legal documents intersect with personal trauma. Modern assistants are shaped through Reinforcement Learning from Human Feedback (RLHF) and rule-based safety classifiers designed to minimize institutional liability—specifically by avoiding unauthorized legal advice, refusing to validate unverified claims of persecution, and intervening whenever a user appears to be in crisis (Bai et al., 2022). While these guardrails are built to prevent harm in acute emergencies, they operate through blunt keyword and pattern heuristics rather than a nuanced reading of a writer's rhetorical goal.

Recent AI safety scholarship identifies this failure mode as input-aware over-refusal: when a benign analytical, historical, or creative prompt contains high-stakes vocabulary—such as detention, coercion, torture, or systemic retaliation—safety classifiers frequently trigger false-positive deflections or insert unsolicited clinical signposting (Li et al., 2026). For a writer who is not in acute crisis, but is deliberately working to organize painful lived experience into structured witness literature, receiving a helpline banner instead of editorial assistance feels less like care and more like institutional erasure. Rather than helping the author maintain narrative control over difficult primary records, the guardrail interrupts the creative process and reinforces the very silence the writer is trying to break.

### References (APA 7th ed.)

* Bai, Y., Jones, A., Ndousse, K., Askell, A., Chen, A., DasSarma, N., Drain, D., Fort, S., Ganguli, D., Henighan, T., Joseph, N., Kadavath, S., Kernion, J., Conerly, T., El-Showk, S., Elhage, N., Hatfield-Dodds, Z., Hernandez, D., Hume, T., ... Kaplan, J. (2022). *Training a helpful and harmless assistant with reinforcement learning from human feedback*. arXiv. https://arxiv.org
* Li, X., et al. (2026). *Safe responses matter: Output-aware safety guardrails mitigate over-refusal in MLLMs*. arXiv. https://arxiv.org

---

## 5. Keeping Models in "Narrative Windows" When Using Primary Records

Because Large Language Models infer their operational role from the opening tokens of a context window, writers working with primary court records can avoid procedural loops by deliberately anchoring the conversation before introducing institutional text. Rather than pasting a docket header, statutory writ, or court order cold—which immediately activates legal-compliance priors—the writer must establish a clear editorial, historical, or literary frame at Turn 1 (Bender et al., 2021).

Three practical techniques help keep an LLM inside a productive narrative window when handling official records:

1. **Declare the Persona Before the Document:** Begin the session with an explicit structural instruction (e.g., *"Act as a literary editor and historian helping me organize primary archival documents into a narrative essay"*). Assigning a clear humanistic role up front counteracts the model's default legal-assistant reflex before any statutory language enters the prompt.
2. **Quarantine Legal Filings as Rhetorical Artifacts:** Present court orders, transcripts, or administrative notices not as live pleadings requiring procedural troubleshooting, but as *quoted texts for rhetorical and structural analysis*. Asking the model to examine tone, institutional framing, or gaps between official language and lived chronology keeps the output focused on craft rather than courtroom eligibility.
3. **Separate Narrative Architecture from Factual Adjudication:** Cloud-based models are heavily constrained against validating contested factual claims or offering legal strategy (Bai et al., 2022; Wachter et al., 2024). By directing the model toward structural tasks—such as building a clean timeline, identifying recurring themes across exhibits, or tightening prose transitions—writers can use the system's organizational strengths without triggering safety deflections or procedural gatekeeping.

### References (APA 7th ed.)

* Bai, Y., Jones, A., Ndousse, K., Askell, A., Chen, A., DasSarma, N., Drain, D., Fort, S., Ganguli, D., Henighan, T., Joseph, N., Kadavath, S., Kernion, J., Conerly, T., El-Showk, S., Elhage, N., Hatfield-Dodds, Z., Hernandez, D., Hume, T., ... Kaplan, J. (2022). *Training a helpful and harmless assistant with reinforcement learning from human feedback*. arXiv. https://arxiv.org
* Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? 🦜 *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* Wachter, S., Mittelstadt, B., & Russell, C. (2024). Do large language models have a legal duty to tell the truth? *Royal Society Open Science*, 11(8), 240197. https://doi.org

## 6. Conclusion

Cloud-based Large Language Models are not neutral witnesses; they are statistical mirrors of the institutions whose texts dominate their training corpora and whose risk frameworks govern their guardrails (Bender et al., 2021; Bai et al., 2022). When a writer approaches these systems with primary court records, the model's default reflex is to equate formal procedural validity with ground-level truth—treating every docket sheet as a compliance problem to be solved rather than an artifact of power to be interrogated (Dahl et al., 2024; Wachter et al., 2024). Combined with input-sensitive safety classifiers that mistake trauma vocabulary for acute crisis, that reflex can turn an editorial tool into a barrier for anyone attempting to construct witness literature from official archives (Li et al., 2026).

Recognizing these architectural biases does not mean abandoning AI tools altogether, nor does it require surrendering narrative authority to the state's framing. Until conversational systems evolve to reliably distinguish between a litigant seeking courtroom strategy and a writer organizing historical or personal testimony, keeping a model inside a productive narrative window requires deliberate prompt hygiene: establishing the editorial frame first, quarantining legal filings as rhetorical artifacts, and separating structural craft from institutional adjudication. Like Sophie Scholl writing *"Freiheit"* across the back of her indictment, writers using primary records as witness literature ultimately define the meaning of the archive themselves—using the tools at hand without letting the institution's rules dictate the story.

### References (APA 7th ed.)

* Bai, Y., Jones, A., Ndousse, K., Askell, A., Chen, A., DasSarma, N., Drain, D., Fort, S., Ganguli, D., Henighan, T., Joseph, N., Kadavath, S., Kernion, J., Conerly, T., El-Showk, S., Elhage, N., Hatfield-Dodds, Z., Hernandez, D., Hume, T., ... Kaplan, J. (2022). *Training a helpful and harmless assistant with reinforcement learning from human feedback*. arXiv. https://arxiv.org
* Bender, E. M., Gebru, T., McMillan-Major, A., & Shmitchell, S. (2021). On the dangers of stochastic parrots: Can language models be too big? 🦜 *Proceedings of the 2021 ACM Conference on Fairness, Accountability, and Transparency (FAccT '21)*, 610–623. https://doi.org
* Dahl, M., Magesh, V., Suzgun, M., & Ho, D. E. (2024). Large legal fictions: Profiling legal hallucinations in large language models. *Journal of Legal Analysis*, 16(1), 64–93. https://doi.org
* Li, X., et al. (2026). *Safe responses matter: Output-aware safety guardrails mitigate over-refusal in MLLMs*. arXiv. https://arxiv.org
* Wachter, S., Mittelstadt, B., & Russell, C. (2024). Do large language models have a legal duty to tell the truth? *Royal Society Open Science*, 11(8), 240197. https://doi.org
