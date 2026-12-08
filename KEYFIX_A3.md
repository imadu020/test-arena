# KEYFIX A3 — Full Answer-Key Verification (ECAT Mathematics · NTS GAT General · Army Initial Test)

Worker: A3 · Date: 8 Dec 2026 · Mandate: independently solve/verify EVERY question (150/150), fix wrong keys at source, log corrections.
Method: every quantitative item recomputed (Python/SymPy script, all checks PASS except the two flagged below); every analytical/sequence item brute-forced over all permutations or derived by explicit rule; verbal/GK items checked against standard grammar/vocabulary rules and established facts. No build run, no commit — coordinator integrates.

## Summary

| Bank | Checked | CORRECT | WRONG KEY | BAD QUESTION | EXPLANATION WRONG | Fixes applied |
|---|---|---|---|---|---|---|
| ecat-mathematics.json | 50/50 | 50 | 0 | 0 | 0 | 0 |
| nts-gat-general.json | 50/50 | 48 | 0 | 2 (Q44, Q45 — one shared ambiguous stem) | 0 standalone (the 2 bad questions' explanations fell with them and were rewritten) | 1 stem repair (×4 shared stems) + 2 explanation rewrites |
| army-initial-test.json | 50/50 | 50 | 0 | 0 | 0 | 0 |
| **Total** | **150/150** | **148** | **0** | **2** | **0** | **3 edits in 1 file** |

Error rate: ECAT 0/50 (0%) · NTS 2/50 (4%, both from one under-constrained logic set) · Army 0/50 (0%). Overall 2/150 (1.3%).

---

## THE FIX — NTS GAT General Q44 & Q45 (BAD QUESTION, repaired in place)

**Defect (proven by exhaustive brute force):** The shared stem for Q44–Q47 read: *"L takes Monday. M takes Friday. J takes the day immediately before K."* With L=Mon and M=Fri fixed, the remaining days Tue/Wed/Thu admit **two** valid arrangements, because the adjacent J–K pair fits in two places:

- Arrangement 1: L, **J, K, N**, M → J=Tue, K=Wed, N=Thu
- Arrangement 2: L, **N, J, K**, M → N=Tue, J=Wed, K=Thu

(Brute force over all 5! = 120 permutations returned exactly these two solutions.) Therefore:
- Q44 "Whose day off is on Thursday?" — keyed N, but K in Arrangement 2. **Not forced → bad question.**
- Q45 "K's day off is on:" — keyed Wednesday, but Thursday in Arrangement 2. **Not forced → bad question.**
- Q46 (who is immediately after J → K) and Q47 (employees between L and M → three) hold in **both** arrangements, so those two keys were and remain correct.

**Repair (keys unchanged, stem made determinate):** Added one clue to the shared stem in all four questions (Q44–Q47): *"N takes a day off later in the week than K."* Arrangement 2 puts N (Tue) before K (Thu), so it is eliminated; re-running the brute force on the repaired stem returns the **unique** solution L, J, K, N, M — Q44 key N/Thursday and Q45 key Wednesday/K are now forced. Explanations for Q44 and Q45 rewritten to show the elimination step (the old Q44 explanation falsely claimed Tuesday–Wednesday was "the only adjacent pair left"). Q46/Q47 explanations remain valid verbatim under the repaired stem.

No answer index changed anywhere in any bank. JSON schema, option order and the 50-question count are unchanged (validated after edit).

---

## Bank 1 — ecat-mathematics.json — 50/50 checked, 50 CORRECT, 0 fixes

All calculational items recomputed with SymPy/exact arithmetic (script checks E1–E49 all PASS).

- Q1 inverse of 2x+3 → (x−3)/2 ✓ (composition returns x). Q2 domain x≥2 ✓. Q3 f(g(2))=f(3)=9 ✓. Q4 x²+1 even, f(−x)=f(x) ✓ (x³ and 1/x are odd). Q5 |x−3|=5 → {8,−2} ✓. Q6 2⁵=32 → x=5 ✓. Q7 sum of roots −b/a=7 (roots 2,5) ✓. Q8 2³=8 subsets ✓.
- Q9 sin75° = sin(45+30) = (√6+√2)/4 ✓ (numeric match to 1e-12). Q10 period 2π/2=π ✓. Q11 cos2θ = 1−2sin²θ ✓ (symbolic identity = 0). Q12 a/sinA = 2R ✓. Q13 sin⁻¹(1/2)=30° ✓. Q14 sinx=0 → x=nπ ✓. Q15 tan=3/4 → 3-4-5 triangle, sin=3/5 ✓.
- Q16 a₁₀=3+9·4=39 ✓. Q17 20·21/2=210 ✓. Q18 2·3⁵=486 ✓. Q19 4/(1−½)=8 ✓. Q20 (4+16)/2=10 ✓.
- Q21 5x⁴ ✓. Q22 cosx ✓. Q23 2e²ˣ ✓ (chain rule, SymPy). Q24 3x²−3 at x=2 → 9 ✓. Q25 1/x ✓. Q26 2x at 3 → 6 ✓. Q27 product rule 2x·sinx + x²·cosx ✓ (SymPy).
- Q28 x⁴/4+C ✓. Q29 ln|x|+C ✓. Q30 ∫₀¹x dx=1/2 ✓. Q31 sinx+C ✓. Q32 x³+x²+C ✓ (derivative check).
- Q33 slope (6−2)/(3−1)=2 ✓. Q34 √(9+16)=5 ✓. Q35 x²+y²=25 ✓. Q36 midpoint (4,6) ✓. Q37 −1/2 ✓. Q38 y²=4ax, a=1 → focus (1,0) ✓. Q39 circle eccentricity 0 ✓.
- Q40 (2×3)(3×4) → 2×4 ✓. Q41 det = 4−6 = −2 ✓. Q42 i×j=k ✓. Q43 det(I)=1 ✓. Q44 dot = 3+8 = 11 ✓.
- Q45 P(sum 7)=6/36=1/6 ✓ (enumerated all 36 outcomes). Q46 log₁₀1000=3 ✓. Q47 log2+log5=log10=1 ✓. Q48 log₂8=3 ✓. Q49 4/52=1/13 ✓. Q50 1−0.3=0.7 ✓.

Note: bank metadata `negative: 0.25` matches ECAT's +4/−1 marking (¼ of a mark) — consistent, untouched.

## Bank 2 — nts-gat-general.json — 50/50 checked, 48 CORRECT, 2 BAD QUESTION (repaired, see above)

- Verbal Q1–Q7 synonyms/antonyms all correct: diligent=hardworking, rapid=swift, affluent=wealthy, evident=obvious; accept↔reject, brave↔cowardly, cruel↔kind ✓.
- Analogies Q8–Q11 ✓: bird/fly–fish/swim (characteristic movement), clock/time–thermometer/temperature (instrument/quantity), author/book–poet/poem, ear/hear–eye/see.
- Grammar Q12 "lest he **should** miss" ✓ (lest + should/subjunctive). Q13 "**since** Monday" ✓ (point of time, perfect continuous). Q14 "The jury **were** divided in **their** opinions" ✓ (members acting separately → plural). Q15 "Either Ali or his brothers **were**" ✓ (proximity agreement, nearer subject plural).
- Reading Q16–Q18: all three answers are verbatim-supported by the passage (strongest effects on the mind; increases blood flow + new connections; stairs/gardening/walking count) ✓.
- Quantitative Q19–Q35 all recomputed ✓: 25% of 480=120; 3x−5=16→x=7; 2:3=8:12 (Fraction equality; 6:12=1:2 correctly excluded); mean of 2..10=6; profit 200/800=25%; SI=1000·10·2/100=Rs 200; 150/3=50 km/h; area 40 cm²; square perimeter 36 cm; series 3,6,11,18 → differences +3,+5,+7,+9 → **27** (also n²+2, same next term — rule is unique in outcome); x/4=12→48; boys=60% of 250=150; 60 worker-days/10=6 days; 0.75=3/4; 15²=225; numbers 18 & 12 (sum 30, diff 6); triangle angles 180°.
- Analytical Q36–Q39 (runners): brute force over all 120 permutations → **unique** order E, B, A, C, D. Q36 E first ✓, Q37 A third ✓, Q38 C immediately after A ✓, Q39 "E finished before C" ✓ (all rival options contradict the forced order).
- Analytical Q40–Q43 (seating): brute force → **unique** row R, Q, P, S, T, U under either reading of "S sits between P and T" (strictly-between or immediately-between give the same row). Q40 S in seat 4 ✓, Q41 P between Q and S ✓, Q42 three students (Q, P, S) between R and T ✓, Q43 T next to U ✓.
- Analytical Q44–Q47 (day off): **Q44, Q45 BAD QUESTION — ambiguous stem, repaired (see THE FIX above).** Q46 K immediately after J ✓ and Q47 three employees between L and M ✓ — both true under every valid arrangement, before and after repair.
- Q48 syllogism: "All roses are flowers; some flowers fade" licenses **no** certain conclusion about roses ✓ (keyed "None of these"). Q49 A's brother is C's mother → A is C's maternal uncle ✓. Q50 code D=4, O=15, G=7 → "4157" ✓ (concatenation verified against the CAT→3120 example).

## Bank 3 — army-initial-test.json — 50/50 checked, 50 CORRECT, 0 fixes

- Series Q1–Q7, each rule derived explicitly and the keyed option shown to be the unique fit: squares → 36 ✓; −5 → 80 ✓; +4 → 19 ✓; gaps +4,+6,+8,+10,+12 (terms = n²+n) → 42 ✓; letter positions 1,3,6,10,15 with gaps +2,+3,+4,+5,+6 → 21 = **U** ✓; −2 letters → R ✓; every second letter → J ✓.
- Analogies/odd-one-out Q8–Q13 ✓: hand/finger–foot/toe; ship/sea–camel/desert; happy/sad–brave/coward; potato (vegetable/underground vs fruits); 9 (only non-prime among 2,3,11); lion (only wild animal among domestic cat/dog/cow).
- Codes Q14–Q15: +1 shift, DOG→EPH ✓, INK→JOL ✓. Q16 clock at 3:00 → 3 hour-marks × 30° = 90° ✓.
- Non-verbal Q17–Q28: repeating 3-cycle ▲●■ → ■ ✓; arrow rotating 90° CW (↑→↓←↑→) → ↓ ✓; Q19 black circles split by white runs of 1,2,3 then 4 → next is ○ ✓; Q20 count of △ in the row = 5 (positions 1,3,5,6,8) ✓; Q21 B-block grows 0,1,2,3 → ABBBB ✓; Q22 look-and-say 1→11→21→1211→**111221** ✓ (generated programmatically); Q23/Q27 blocks grow by one → 4 squares / 4 stars ✓; Q24 circles split by square runs 1,2,3 then 4 → next is □ ✓; Q25 each row doubles → 5,10,**20** ✓; Q26 third = first ÷ second (9÷3=3, 8÷2=4) → 7÷1=**7** ✓; Q28 ● is the only non-arrow ✓.
- English Q29–Q35 ✓: huge=enormous; include↔exclude; reported speech backshift "he was busy"; "died **of** fever" (standard service-exam idiom for disease; the stem's "suffering **from**" pairing is separately correct); "One of the boys **has**" (subject is singular "one"); "scenery" uncountable, singular verb; "blind **in** one eye" (fixed expression).
- Maths Q36–Q42 all recomputed ✓: 20% of 150=30; x+9=20→11; ½·10·6=30 cm²; next prime after 13 is 17 (14,15,16 composite); 3/5=60%; HCF(12,18)=6; 5²+5=30.
- GK/Science Q43–Q50, facts verified ✓: force = newton; water boils 100 °C at sea level; Pakistan's national animal = markhor; first President = Iskander Mirza (1956, on republic; Liaquat Ali Khan was first PM — explanation states this correctly); light ≈ 300,000 km/s; common salt = NaCl; largest planet = Jupiter; Jinnah born in Karachi (25 Dec 1876).

## Unverifiable / judgement calls (stated honestly)

- No question in the three banks depended on a fast-changing fact; no web lookup was needed — all GK items are settled textbook facts (markhor, Iskander Mirza 1956, Jinnah's Karachi birth, Jupiter, NaCl, 100 °C at sea level).
- Army Q32 ("died of fever") rests on the traditional die-of-a-disease / die-from-an-external-cause distinction taught in Pakistani service exams. "Died from fever" is heard in modern usage, but "of" is the canonical key in every ISSB/initial-test grammar source and the only defensible single key among the options in exam convention — classified CORRECT, not changed.
- Army Q11's explanation says the three fruits grow "on trees/plants above ground" — loosely worded (banana is a herbaceous plant) but the keyed odd-one-out (potato, an underground vegetable) is unambiguous. Left as is; wording nit only, not a key or explanation error.

## Files changed

- `assets/data/nts-gat-general.json` — ONLY file edited by A3: shared stem of Q44–Q47 gained the clue "N takes a day off later in the week than K."; explanations of Q44 and Q45 rewritten. No answer index, option, topic or count changed anywhere. `ecat-mathematics.json` and `army-initial-test.json` untouched (verified clean). Build not run; nothing committed.
