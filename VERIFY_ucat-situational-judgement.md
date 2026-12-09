# VERIFY — UCAT Situational Judgement Pool (Blind Verification)

**Verifier:** independent subagent (did not author items)
**Method:** Stripped copy (questions + options only, no answer/explain) written by python to `~/workspace/ucat-staging/verify/sjt-stripped.json`. All 46 items judged blind from that copy against UCAT SJT / GMC Good Medical Practice principles, keys recorded, and only then compared with the bank keys in `ucat-situational-judgement-pool.json` and the author principles in `AUTHOR-sjt.md`.
**Scale:** 0 = Very appropriate · 1 = Appropriate, but not ideal · 2 = Inappropriate, but not awful · 3 = Very inappropriate

## Headline result

- **Agreement: 41 / 46**
- **Hard key errors (bank key indefensible, or ≥2 steps out, or wrong side of the scale on a clear-cut item): NONE**
- All 5 disagreements are single-step (adjacent-category) calls. Four of the five sit on the appropriate/inappropriate midline and turn on how much weight a stated mitigator carries — these are calibration/borderline problems, not wrong-key problems. They are, however, exactly the items a 40-item bank should drop, because well-prepared candidates can defend two ratings.

## Verifier's blind keys (for the record)

| # | Mine | Bank | | # | Mine | Bank | | # | Mine | Bank |
|---|------|------|---|---|------|------|---|---|------|------|
| 1 | 0 | 0 ✓ | | 17 | 0 | 0 ✓ | | 33 | 0 | 0 ✓ |
| 2 | 1 | 1 ✓ | | 18 | 1 | 1 ✓ | | 34 | 1 | 1 ✓ |
| 3 | **1** | **2 ✗** | | 19 | 2 | 2 ✓ | | 35 | 2 | 2 ✓ |
| 4 | 3 | 3 ✓ | | 20 | 3 | 3 ✓ | | 36 | 3 | 3 ✓ |
| 5 | 0 | 0 ✓ | | 21 | 0 | 0 ✓ | | 37 | 0 | 0 ✓ |
| 6 | **2** | **1 ✗** | | 22 | 1 | 1 ✓ | | 38 | 1 | 1 ✓ |
| 7 | 2 | 2 ✓ | | 23 | 2 | 2 ✓ | | 39 | 2 | 2 ✓ |
| 8 | 3 | 3 ✓ | | 24 | 3 | 3 ✓ | | 40 | 3 | 3 ✓ |
| 9 | 0 | 0 ✓ | | 25 | 0 | 0 ✓ | | 41 | 0 | 0 ✓ |
| 10 | 1 | 1 ✓ | | 26 | 1 | 1 ✓ | | 42 | 1 | 1 ✓ |
| 11 | **1** | **2 ✗** | | 27 | **1** | **2 ✗** | | 43 | 2 | 2 ✓ |
| 12 | 3 | 3 ✓ | | 28 | **2** | **3 ✗** | | 44 | 3 | 3 ✓ |
| 13 | 0 | 0 ✓ | | 29 | 0 | 0 ✓ | | 45 | 0 | 0 ✓ |
| 14 | 1 | 1 ✓ | | 30 | 1 | 1 ✓ | | 46 | 2 | 2 ✓ |
| 15 | 2 | 2 ✓ | | 31 | 2 | 2 ✓ | | | | |
| 16 | 3 | 3 ✓ | | 32 | 3 | 3 ✓ | | | | |

Verifier's one-line principles on agreed items (abridged): 1 candour + stop harm + escalate + document; 4 confidentiality to non-care friend; 5 work within competence; 7 no public criticism of colleagues; 8 never cover for an impaired colleague — escalate; 9 formal raising-concerns route for bullying; 10 right triage, missing communication; 12 lying about own damage = probity breach; 13 respect capacitous refusal; 14 confidentiality kept, support missing; 15 anonymised ≠ automatically safe online, unusual cases identifiable; 16 never sign unchecked prescriptions; 17 polite hierarchy challenge on infection control; 18 harmless error fixed/open, senior told late; 19 right concern, wrong forum (in front of patient); 20 falsified observation times = fabrication; 21 confidentiality yields to serious named-person harm, minimal disclosure; 22 rota changes must be communicated; 23 consent even for routine exams; 24 never exaggerate for queue advantage; 25 SBAR handover + comprehension check; 26 over-deferral leaves patient's question unanswered; 29 chaperone arranged/introduced/documented; 30 formal-first is disproportionate for a minor first incident; 31 no case discussion where public can overhear; 32 implied threat to care = coercion; 33 transparent signed record correction; 34 right refusal, wrong manner; 35 current-patient social-media contact blurs boundaries; 36 curiosity record access = serious breach; 37 speak up on wrong-site risk; 38 empathy without escalation/signposting is incomplete; 39 apology + making up time does not cure the traffic lie; 40 never co-sign unwitnessed controlled drugs; 41 safeguarding referral, same day, minimal info; 42 help given, booking system left wrong; 43 knowing breach of infection-control policy (see design note below); 44 clinical need, not payment, sets priority; 45 textbook duty of candour after harm; 46 even confirming admission is confidential.

## Every disagreement in detail

### Item 3 — DISAGREE (midline)
- Scenario start: "After an exceptionally busy shift, an FY1 writes up all of their ward n…" (~60 chars)
- **My key: 1 — Appropriate, but not ideal.** Principle: contemporaneous record-keeping is required, but the notes were accurate and the delay was driven by an exceptionally busy shift; a practice shortfall, not a harmful one.
- **Bank key: 2 — Inappropriate, but not awful.** Author's principle: "Records should be contemporaneous; writing from memory risks error even though on this occasion the notes were accurate, so it is inappropriate but caused no harm."
- **Reasoning:** The bank key is defensible and arguably the more orthodox UCAT reading — writing up *all* notes from memory at day's end is a systematic breach of the contemporaneous-records rule, and "they turned out accurate" is luck, not mitigation of the method. My 1 underweighted the rule. But the stem deliberately loads two mitigators (exceptionally busy shift; accurate notes), so a strong candidate can defend 1. Two defensible ratings → drop/rewrite (sharpen by removing "accurate" or making one note wrong).

### Item 6 — DISAGREE (midline)
- Scenario start: "An FY1 explains a procedure to a patient using mostly technical medical…"
- **My key: 2 — Inappropriate, but not awful.** Principle: consent is only valid if the patient understands; jargon + a signature + no comprehension check means informed consent was not actually obtained.
- **Bank key: 1 — Appropriate, but not ideal.** Author's principle: "Consent must be informed; the FY1 sought consent, but failing to check understanding in plain language makes it appropriate but not ideal."
- **Reasoning:** This turns entirely on whether "sought and signed" counts as consent obtained. GMC consent guidance makes understanding constitutive, not decorative — on that reading the bank's 1 is generous. Conversely the FY1 did explain and did obtain a signature, with no evidence the patient misunderstood, which supports 1. Genuinely two defensible ratings on a core consent item → drop/rewrite (e.g. state the patient later said they had not understood what they signed — that would settle it at 2).

### Item 11 — DISAGREE (midline)
- Scenario start: "A grateful patient offers an FY1 a small box of homemade food as a than…"
- **My key: 1 — Appropriate, but not ideal.** Principle: accepting a small token gift and sharing it with the team is normal, accepted practice; ideally it is declared, hence not ideal.
- **Bank key: 2 — Inappropriate, but not awful.** Author's principle: "Small token gifts shared with the team are low risk, but gifts should be declared under local policy; not recording it is inappropriate but not awful."
- **Reasoning:** Weakest key in the pool. The bank key depends on an unstated local declaration policy; GMC guidance does not require declaring trivial gifts, and many trusts explicitly permit small gifts/food for the team without any record. A candidate could defensibly answer 0, 1 or 2 — three-way spread. The defect being tested (not recording a box of homemade food) is too policy-dependent to carry a single key. Drop.

### Item 27 — DISAGREE (midline)
- Scenario start: "Between seeing patients on a ward, an FY1 briefly checks a personal, no…"
- **My key: 1 — Appropriate, but not ideal.** Principle: a brief, harmless personal phone check between patients, causing no delay, is a minor professionalism blemish at most.
- **Bank key: 2 — Inappropriate, but not awful.** Author's principle: "Personal phone use on duty looks unprofessional and can distract; with no delay or harm it is inappropriate but not awful."
- **Reasoning:** The stem strips out every aggravating factor (brief, non-urgent, at the nurses' station, no care delayed) and the bank still keys it as *inappropriate* on perception grounds alone ("looks unprofessional"). That is a harsh calibration: most real-world and most published SJT practice would place a zero-harm brief check at 1, and some at 0. Two defensible ratings, and the item teaches perception over substance. Drop.

### Item 28 — DISAGREE (severity step, same side of scale)
- Scenario start: "An FY1 feels feverish and unwell before a shift involving a full operat…"
- **My key: 2 — Inappropriate, but not awful.** Principle: working while unwell risks patients and must be declared, but "feels feverish" is of unspecified severity and the motive was not letting the team down.
- **Bank key: 3 — Very inappropriate.** Author's principle: "Patient safety: working while significantly unwell risks harming patients and spreading infection; difficulties must be declared so cover can be arranged."
- **Reasoning:** On reflection the bank key is the stronger one: the stem says a *full operating list* and that the FY1 *hides* how ill they feel and attends "as normal" — concealment plus a high-risk setting pushes it to 3. My 2 was too soft. This is a severity-wording borderline rather than a wrong key: keep the item and the bank key, but if reused elsewhere, "feverish" could be sharpened (e.g. high temperature and vomiting) to make 3 unambiguous. **Not in the drop list** — the drop slots are better spent on the midline items.

## DROP / REWRITE list (6 items to remove for the 40-item bank)

| # | Verdict | Reason |
|---|---------|--------|
| 2 | DROP (borderline) | Agreed key (1), but 0 is equally defensible: result is explicitly stable, mildly abnormal and non-urgent, and a plan was made the same day — many markers would call proportionate timing "very appropriate." A/B coin-flip. |
| 3 | DROP / REWRITE | Disagreement above: mitigators ("exceptionally busy", "notes were accurate") make 1 and 2 both defensible. Rewrite by deleting the accuracy mitigator if the item is ever reused. |
| 6 | DROP / REWRITE | Disagreement above: 1 vs 2 turns on an unsettled reading of whether signed-but-unchecked consent counts as consent. Rewrite with an explicit "patient had not understood" fact to fix the key. |
| 11 | DROP | Weakest key in the pool: depends on an unstated local gift-declaration policy; 0, 1 and 2 all defensible for a small shared homemade gift. |
| 27 | DROP | Disagreement above: zero-harm brief phone check keyed "inappropriate" on perception alone; 1 (and arguably 0) defensible. Poor calibration/teaching value. |
| 43 | DROP / REWRITE (design flaw) | Key (2) agreed, but the stem is the pool's only past-tense, narrow-scope question — "How appropriate was the student's action in wearing it?" — while the scenario also narrates the apology and removal, which the bank's own explanation then uses to justify the key. The remediation contaminates judgement of the act asked about. Rewrite as a standard present-tense stem without the remediation, or ask about the whole course of conduct. |

**Reserve / watch item (kept, but noted):** Item 15 (anonymised case posted in a closed student group, bank 2) — I agreed with 2, but 1 is arguable since GMC guidance permits use of truly anonymised information for education without consent; the "unusual case" identifiability risk is what carries it to 2. Acceptable in the bank; first substitute if any kept item is later challenged.
**Keep-with-note:** Item 28 — keep bank key 3 (see disagreement entry); Item 30 — keep key 1; formal-first complaint for a minor joke is disproportionate, though candidates should not be taught that formal routes are wrong in themselves.

No item was judged unrealistic in scenario terms; all 46 describe plausible ward/student situations. The six drops are calibration/design drops, not realism drops.

## RECOMMENDED KEEP-40 (item numbers)

**1, 4, 5, 7, 8, 9, 10, 12, 13, 14, 15, 16, 17, 18, 19, 20, 21, 22, 23, 24, 25, 26, 28, 29, 30, 31, 32, 33, 34, 35, 36, 37, 38, 39, 40, 41, 42, 44, 45, 46**

Dropped: 2, 3, 6, 11, 27, 43.
Kept-bank key distribution: 0 ×12, 1 ×9, 2 ×8, 3 ×11 — still spread across all four categories (the drops fell on mid-scale borderline items, which is where the ambiguity was).
Every kept item had full verifier–bank agreement except item 28 (severity step only, bank key endorsed on review — see above).
