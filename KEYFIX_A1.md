# KEYFIX A1 — Answer-Key Verification Log (Workstream A1)

Scope: 3 banks, 150 questions, every question independently checked against fact/grammar rules; web verification used where a fact was checkable and disputed (border lengths, Indus length, Zakat nisab).
Date: 8 Dec 2026. No build run, no commit — coordinator integrates.

Classifications: CORRECT / WRONG KEY / BAD QUESTION / EXPLANATION WRONG.

---

## 1. ppsc-general-knowledge.json — checked 50/50

- CORRECT: 49
- WRONG KEY: 1
- BAD QUESTION: 0
- EXPLANATION WRONG: 0 (the one wrong explanation travelled with the wrong key below)

### Fix 1 — Q8 (index 7), topic: Pakistan Affairs — WRONG KEY (+ wrong explanation)
- Question: "Pakistan's longest international border is shared with which country?" Options: India / China / Iran / Afghanistan.
- Was: answer = 3 (Afghanistan), explanation claiming Durand Line ~2,600 km beats India's "recognised international border (about 2,300 km)".
- Problem: The ~2,300 km figure for India is wrong. Government of Pakistan geography figures (via TDAP, reproduced by CSS exam-prep references) give India 2,912 km vs Afghanistan 2,430 km; CIA-style totals including the LoC give India ~3,323 km vs Afghanistan ~2,611 km. Under every current count, India is longest. The bank repeated an outdated textbook claim that counts only part of the India frontier.
- Changed to: answer = 0 (India); explanation rewritten: "Pakistan's longest border is with India — about 2,912 km of recognised international border (about 3,323 km if the Line of Control is included). The Durand Line with Afghanistan is shorter, at about 2,430–2,611 km depending on the survey."
- Evidence: Govt of Pakistan/TDAP border table (India 2,912 km, Afghanistan 2,430 km, total land border 6,774 km); corroborated by multiple border-length compilations giving India 3,323 km incl. LoC vs Afghanistan ~2,611 km.

### Notes on questions checked and left CORRECT (judgement calls recorded)
- Q22 (longest river): stem says "generally regarded as" and the key is Nile — the standard GK answer; explanation already acknowledges the Amazon carries more water. CORRECT as framed.
- Q39 (1 GB = 1024 MB): explanation explicitly scopes this to "the binary system used in these tests" — the examination convention. CORRECT as framed.
- All Pakistan Affairs dates (1940, 1947, 1949, 1956, 1960, 1972), science, maths (incl. smallest prime > 7 = 11), computer, Islamiat and Urdu keys (incl. Ghalib = Mirza Asadullah Baig Khan; Shahnama-e-Islam = Hafeez Jalandhari; Bang-e-Dra as Iqbal's first Urdu collection) verified correct.

---

## 2. fpsc-general-knowledge.json — checked 50/50

- CORRECT: 49
- WRONG KEY: 0
- BAD QUESTION: 1
- EXPLANATION WRONG: 0

### Fix 2 — Q15 (index 14), topic: English — BAD QUESTION (defective option wording; key was right)
- Question: "One word: 'A person who speaks many languages' is a:" Options: "Linguist only" / Bilingual / Orator / Polyglot. Key: Polyglot (correct).
- Problem: Option A read "Linguist only" — a malformed, non-parallel distractor (looks like an editing artefact, not a real option) that could confuse candidates about whether it was a qualified correct answer.
- Changed to: Option A is now "Linguist" (a clean distractor — a linguist studies language; the explanation already makes this distinction). Key unchanged (index 3, Polyglot).
- Evidence: Standard one-word substitution lists (polyglot = speaker of many languages; bilingual = two).

### Notes on questions checked and left CORRECT
- Indus explanation ("~3,180 km total, roughly 2,900 km through Pakistan") verified against published figures — CORRECT.
- Silver nisab 52.5 tolas (612.36 g) and gold 7.5 tolas verified — CORRECT.
- 1 KB = 1024 bytes: explanation itself flags the 1000-byte marketing convention and names 1024 as the examination answer — CORRECT as framed.
- All other keys verified: Objectives Resolution 1949, One Unit 1955, Article 251, UN membership 30 Sep 1947, Trygve Lie, OPEC Vienna, SAARC Kathmandu, Sahara, series 2,5,10,17→26 (n²+1), Badr 2 AH, Hijrah 622 CE, Balochistan largest by area, Tarbela on Indus, etc.

---

## 3. css-english.json — checked 50/50

- CORRECT: 49
- WRONG KEY: 0
- BAD QUESTION: 1
- EXPLANATION WRONG: 0

### Fix 3 — Q14 (index 13), topic: Grammar & Correction — BAD QUESTION (two defensible answers)
- Question: "Choose the correct sentence:" A "He is senior to me." (key) / B "He is senior than me." / C "He is senior from me." / D "He is more senior than me."
- Problem: Option D is also grammatically defensible in modern standard English ("more senior than" is widely used and accepted when the comparative is formed with "more"), so the item had two defensible correct answers. The intended CSS rule (Latin comparatives take "to") is only cleanly tested if D is unambiguously wrong.
- Changed to: Option D is now "He is seniorer than me." (unambiguously wrong). Key unchanged (index 0). Explanation unchanged — it states the rule correctly.
- Evidence: The "senior to" rule is the CSS/FPSC examination standard; "more senior than" appears as accepted usage in modern corpora/dictionaries, hence the ambiguity.

### Notes on questions checked and left CORRECT (judgement calls recorded)
- Q16 (committee): "The committee has decided unanimously" — unanimous action = singular in formal examination English; explanation says exactly that. CORRECT under the exam standard (British English permits plural for divided collectives, which "unanimously" rules out here).
- Q25 (died ___ cholera = "of"): "die of a disease" is the standard examination collocation. CORRECT.
- Q4 (VIVID = Lively), Q34–38 analogies, Q39–43 completions ("No sooner…than", "as if she were", "key to success"), and all 7 reading-comprehension keys were re-derived from the passage texts line by line — all match the passages. CORRECT.

---

## Totals (150 questions)

| Classification | Count |
|---|---|
| CORRECT | 147 |
| WRONG KEY | 1 (PPSC Q8) |
| BAD QUESTION | 2 (FPSC Q15, CSS Q14) |
| EXPLANATION WRONG (standalone) | 0 |
| **Total fixes applied** | **3** (1 key + explanation rewrite, 2 minimal option repairs) |

Question counts preserved at exactly 50 per bank; JSON schema unchanged (verified programmatically: every question still has exactly q/options/answer/topic/explain, 4 options, valid answer index).

## Could not verify with full confidence
- Nothing was left unverified-and-kept silently. The one genuinely source-dependent item was PPSC Q8: published border lengths vary by survey and by whether the LoC is counted, but every current authoritative compilation (Govt of Pakistan/TDAP figures and LoC-inclusive totals alike) puts India ahead of Afghanistan, so the fix is stated with both figures and the range for Afghanistan rather than a single false-precision number.
