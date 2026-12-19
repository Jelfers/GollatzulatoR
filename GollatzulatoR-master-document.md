# GollatzulatoR — Master Document

The equations and computational logic needed to repeat the work in the ChatGPT thread "Collatz Work Recall" (https://chatgpt.com/c/6b251dce-c0b8-83ea-a975-32ee199e3a2c), extracted and verified 2026-12-18. GR = Golden Ratio. All experiments use exact integer (arbitrary-precision) arithmetic, a common synchronous Collatz clock across each population, and no floating-point recurrence tests.

Full verified transcript: `GollatzulatoR-full-transcript.md`.

---

## 0. Base machinery (used by every experiment)

**Collatz map** on integers:

T(x) = x/2 if x is even; 3x + 1 if x is odd.

**Synchronous population evolution:** a population {x_i} evolves as

x_i(t+1) = T(x_i(t)) for all i simultaneously,

so all relative quantities are compared at equal generation t.

**Terminal cycle:** the ordinary integer cycle 4 → 2 → 1 → 4, period 3. A state is "pre-terminal" while at least one operand has not entered this cycle; results reported "before terminal cycling" exclude states where all operands are in it.

**Golden Ratio:**

φ = (1 + √5)/2 ≈ 1.618033988749895, satisfying φ² = φ + 1, 1/φ = φ − 1, φ = 1 + 1/φ, and φ = lim F_{n+1}/F_n.

---

## 1. Experiment A — Fibonacci population (thread messages 6–8)

**Initial population:** x_i(0) = F_i, the first N positive Fibonacci numbers (N = 10, 20, 50, 100).

**Observable:** R_i(t) = x_{i+1}(t) / x_i(t). Recurrence test: R_i(t+p) = R_i(t) for some period p > 0, distinguishing (a) population-wide recurrence after terminal entry, (b) pre-terminal ratio recurrence, (c) one-generation repetitions (both operands even — ratio preserved trivially by simultaneous halving).

**Reported results:** every population reached complete recurrence with period 3 (loop entry / first recurrence: N=10 → 110/113; 20 → 135/138; 50 → 361/364; 100 → 720/723). Of 98 consecutive pairs, 97 had a pre-terminal exact ratio recurrence; one-generation repetitions 12,734; three-generation recurrences 4; returns to the original Fibonacci ratio pre-terminal: 0.

---

## 2. Experiment B — Decimal-precision population (messages 10, 12)

**Initial population:** x_n(0) = ⌊10^n φ⌋ for n = 0, …, N−1 (N up to 200). First operands: 1, 16, 161, 1618, 16180, 161803, …

**Observables:**

- Temporal recurrence of the whole population (period 3 in all tests; loop entry at N=200: generation 5,255, recurrence 5,258).
- Precision-normalized ratio: R_n(t) = x_{n+1}(t) / (10 x_n(t)).
- Displacement: D_n(t) = R_n(t) − 1.
- Spatial recurrence: D_{n+q}(t) = D_n(t). Coupled recurrence: D_{n+q}(t+p) = D_n(t) (implemented with p = 1).

**Controls (message 12):** identical construction for π, e, √2 and five random decimal expansions, 200 levels each. All nine populations looped with period 3. Original-ratio recoveries (of 199 pairs): φ 67, π 67, e 47, √2 51, randoms 50/56/49/48/53. Spatial/coupled match counts: φ 81/91; constants mean 77/91.33; randoms mean 72.8/80.8. Conclusion drawn in the thread: the behavior is not exclusive to φ.

---

## 3. Experiment C — Identity reconstruction, E/M/Q layers (messages 14, 16, 18)

**Coupled populations** for each precision level n = 0, …, 199:

A_n(0) = 10^n
B_n(0) = ⌊10^n φ⌋
C_n(0) = A_n(0) + B_n(0)   (so C_n(0) = ⌊10^n φ²⌋ up to the floor, and E_n(0) = 0 exactly)

All three evolve independently under T with a common clock.

**Observation layers:**

E_n(t) = C_n(t) − B_n(t) − A_n(t)              (additive displacement)
M_n(t) = B_n(t)² − A_n(t)·C_n(t)               (multiplicative displacement)
Q_n(t) = (B_n(t)² − A_n(t)B_n(t) − A_n(t)²) / A_n(t)²   (normalized quadratic residual)

**Key identity (the obstruction):** M = A²Q − AE. Hence E = 0 ⟹ M = A²Q, so requiring E, M, Q all to return to previous nonzero values forces A to return too — the joint criterion can demand absolute rather than relative recurrence.

**Two-generation mechanism (message 14 §4):** if a, b are odd and c = a + b, then after two Collatz steps a′ = (3a+1)/2, b′ = (3b+1)/2; when c ≡ 2 (mod 4), c′ = 3c/2 + 1 and c′ − b′ − a′ = 0 — an exact conditional two-generation restoration of the additive identity.

**Reported results:** additive identity restored post-break at 35 of 200 levels (rates: 10→1, 20→2, 50→7, 100→16, 200→35); additive+multiplicative restored: 0; all three restored: 0. Worked example at n = 15: E returns to 0 at generations 225, 227, 228 (e.g. 329 + 533 = 862; 494 + 800 = 1294; 247 + 400 = 647).

**Scale-independent version (message 18):** reduce each triple by gcd and observe

Ê = (C − B − A)/A,   M̂ = (B² − AC)/A²,   Q = (B² − AB − A²)/A².

Reported: scale-independent recurrence at 199/200 levels; complete relative recurrence counts 9/19/49/99/199 at 10/20/50/100/200 levels; recurrence with additive identity intact 5/12/26/57/109; original structure restored after breaking: 0 at every size. Closest post-break reconstruction: level 15, generation 227, (A, B, C) = (494, 800, 1294), B/A = 1.619433198 vs φ = 1.618033989, relative error 0.08647%, normalized quadratic residual 0.003130686. Adjacent-level matches: same structure/same generation 80/199; one generation apart 80/199.

---

## 4. Experiment D — Exact algebraic powers, coefficient-wise (messages 20, 22, 24)

**Exact representation:** every power of φ is an element of Z[φ]:

φⁿ = F_{n−1} + F_n φ,   z = A + Bφ with A, B ∈ Z.

**Coefficient-wise transformation:** Z_n(t) = A_n(t) + B_n(t)φ, and

Z_n(t+1) = T(A_n(t)) + T(B_n(t))φ

(each coefficient evolved by the ordinary integer Collatz rule T independently). Convention T(0) = 0 added in message 24 so φ itself (0 + 1φ) can be initialized. Signed extension: T applied to negative integers preserves the sign of every nonzero coefficient.

**Power detector — the algebraic norm:** with conjugate φ̄ = (1 − √5)/2 (equivalently ψ = −1/φ),

N(A + Bφ) = (A + Bφ)(A + Bφ̄) = A² + AB − B²,   and   N(φⁿ) = (−1)ⁿ.

An exact state is an exact power only if its quadratic residual B² − AB − A² = 0 with norm ±1 (and, in message 20's detector, the ratio B/A in the appropriate power interval).

**Reported results:**
- 200 powers φ²…φ²⁰¹: 201 unique coefficients, terminal cycling by generation 1,336; 70 broken adjacent-power additive identities restored; exactly 8 nonterminal power-to-power transitions: φ⁵→φ⁶ (t=2), φ⁸→φ⁶ (4), φ⁹→φ⁷ (4), φ¹⁶→φ⁶ (33), φ¹⁸→φ¹⁴ (39), φ⁵⁶→φ⁶ (358), φ¹⁰⁷→φ⁶ (427), φ¹²³→φ¹¹ (450). Five paths pass through φ⁶.
- φ⁶ trajectory: 5 + 8φ → 16 + 4φ → 8 + 2φ → 4 + φ → 2 + 4φ → 1 + 2φ (= φ³) → 4 + φ, giving the exact cycle T³(φ³) = φ³ (period 3; cycle 4 + φ → 2 + 4φ → 1 + 2φ → 4 + φ). Also T³(φ) = φ and T³(φ²) = φ².
- 1,000 powers (message 22): 17 nonterminal power transitions, all landing in {φ⁶, φ⁷, φ¹¹, φ¹⁴} (arrivals 8/2/3/4); max generations to terminal entry 5,964; three terminal algebraic loops with basin shares 332/355/313 of 1,000. Terminal expressions: φ⁶ → 4 + φ (3 more generations), φ⁷ → 4 + 4φ (7), φ¹¹ → 4 + 2φ (110), φ¹⁴ → 4 + φ (81). No closed nonterminal path exclusively between distinct powers in this population.
- Signed range (message 24): {φⁿ : −1000 ≤ n ≤ 1000}, 2,001 powers, 30,000-generation cutoff, all resolved. 15 distinct algebraic cycles; period distribution: period 3 — 1,001 powers, 5 cycles, 50.02%; period 6 — 328, 2 cycles, 16.39%; period 15 — 308, 2 cycles, 15.39%; period 18 — 364, 6 cycles, 18.19%. New identities: T⁶(φ⁻¹) = φ⁻¹, T⁶(φ⁻²) = φ⁻² (164 starting powers each). Zero transitions between positive and negative exponents (sign preservation). Periods explained by P = lcm(P_A, P_B): (3,2)→6, (3,5)→15, (3,18)→18.

Negative powers used: φ⁻¹ = φ − 1, φ⁻² = 2 − φ, φ⁻³ = 2φ − 3, φ⁻⁴ = 5 − 3φ.

---

## 5. Experiment E — Coupled transformation C(z) on all of Z[φ] (message 26)

**Definition:** one transformation decision for the whole algebraic number, based on divisibility by 2 in the ring:

C(z) = z/2 if z ∈ 2Z[φ]; 3z + 1 otherwise.
In coefficients: C(a, b) = (a/2, b/2) if a, b both even; (3a + 1, 3b) otherwise.

**Closed form for φ:** C^t(φ) = 3^t φ + (3^t − 1)/2. Trajectory: φ → 1 + 3φ → 4 + 9φ → 13 + 27φ → 40 + 81φ → 121 + 243φ → …

**Divergence criterion and theorem:** once the φ-coefficient b is odd, b_{t+1} = 3b_t keeps it odd and growing; if b is even, factors of two are eventually removed (an odd a makes the next multiply step produce an even a, enabling a later halving). Hence every z = a + bφ with b ≠ 0 satisfies lim_{t→∞} |C^t(z)| = ∞; the only possible finite cycles lie in the rational integers. Computation over φ¹…φ¹⁰⁰⁰⁰: 10,000/10,000 provably divergent, 0 periodic, max transient before irreversible growth 19 generations (distribution: 0 gen — 6,667 powers; 2 — 1,667; 4 — 833; 7 — 625; 10 — 156; 13 — 39; 16 — 10; 19 — 3).

**Relative convergence inside divergence:** along the φ trajectory, lim a_t/b_t = 1/2, and lim C^t(φ)/3^t = (φ + 1)/2.

---

## 6. Algebraic parity and the four-class transformations G and H (messages 26, 28, 30)

**Residue ring:** Z[φ]/(2) ≅ F₄ — four residue classes {0, 1, φ, 1 + φ}. Multiplication by φ cycles the three nonzero classes with φ³ ≡ 1 (mod 2): 1 → φ → φ + 1 → 1 (period 3, intrinsic to the residue field, independent of Collatz iteration).

**Residue map:** r(a + bφ) = (a mod 2) + (b mod 2)φ.

**Transformation G:**

G(z) = z/2 if r(z) = 0; 3z + r(z) if r(z) ≠ 0.

Branches: r=0 → z/2; r=1 → 3z + 1; r=φ → 3z + φ; r=1+φ → 3z + 1 + φ. Every odd branch produces a state divisible by 2. Under G, φ follows the exact cycle φ → 4φ → 2φ → φ — but φ² has residue representative 1 + φ = φ², so this cycle depends on the representative choice.

**Transformation H:** same form as G but with conjugation-respecting representatives: the class of φ + 1 is represented by 1 − φ instead of 1 + φ, so that H(z̄) = conjugate of H(z), where the conjugate is φ̄ = 1 − φ. Under H, φ² = 1 + φ follows 1+φ → 4+2φ → 2+φ → 6+4φ → 3+2φ → 10+6φ → 5+3φ, and 5 + 3φ is not a power of φ: N(5 + 3φ) = 31, so the trajectory leaves the algebraic units.

**Observation layers for Z[φ] dynamics (message 28 §4):** absolute state a + bφ; relative state a/b; norm a² + ab − b²; trace 2a + b; parity z mod 2; conjugate state a + b(1 − φ).

**G/H comparison experiment (message 30 §4–5):** segments of 100/250/500/1,000 exact positive powers, exact cycle detection; a 20,000-generation allowance timed out, rerun at 2,000 generations per trajectory. Resolved: G — 8 of 1,000 (0.8%), H — 2 of 1,000 (0.2%); unresolved means no repeating state within the allowance, not divergence. Both G and H produced an exact period-8 cycle. Under G the cycle contains two distinct powers: 3 + 5φ = φ⁵ and 5 + φ = φ⁶, with φ⁵ →_G² φ⁶ →_G⁶ φ⁵, hence G⁸(φ⁵) = φ⁵ and G⁸(φ⁶) = φ⁶ — a closed path between distinct exact powers. Under H a different period-8 cycle occurs (states differ; the period survives the change of transformation).

---

## 7. Generalization — metallic ratios (message 28 §5)

α_k = (k + √(k² + 4))/2, satisfying α_k² = kα_k + 1. k=1 Golden (1.618033989), k=2 Silver (2.414213562), k=3 Bronze (3.302775638), k=4 (4.236067977), k=5 (5.192582404).

Parity dichotomy: for odd k, Z[α_k]/(2) ≅ F₄ (4 classes, 3 nonzero invertible, unit period 3, no nilpotents); for even k, Z[α_k]/(2) ≅ F₂[ε]/(ε²) (4 classes, 2 nonzero invertible, unit period 2, nonzero nilpotents present). Proposed program: structure → parity structure → dynamical behavior, across the metallic family and higher-degree rings.

---

## 8. Reproduction checklist (computational logic, end to end)

1. Use arbitrary-precision integers everywhere; never test recurrence in floating point.
2. Evolve populations synchronously under one clock; record full state histories.
3. For each experiment, initialize exactly as specified above (Fibonacci seeds; ⌊10ⁿφ⌋ floors; A/B/C triples with C = A + B; exact coefficient pairs (F_{n−1}, F_n) for φⁿ, including negative n via φ⁻¹ = φ − 1 etc.).
4. Detect recurrence by exact state equality (for relative recurrence, exact equality of the observable tuples (E, M, Q) or (Ê, M̂, Q), or of ratios as reduced fractions); exclude states where all operands are in the terminal 4→2→1 cycle when reporting pre-terminal results.
5. For Z[φ] work, track states as integer pairs (a, b); detect exact powers via residual B² − AB − A² = 0 plus norm N = a² + ab − b² = (−1)ⁿ.
6. For C(z): apply the ring-divisibility rule; a trajectory is certified divergent once b is odd after the transient (b then triples forever).
7. For G/H: compute r(z) from coefficient parities; use representative set {0, 1, φ, 1+φ} for G and {0, 1, φ, 1−φ} for H; detect cycles by exact pair equality within the generation allowance (2,000 in the reported run; 30,000 cutoff in the signed coefficient-wise run).
8. Keep raw data: the thread's own integrity note (message 30 §8) states the earlier numerical results lack independently verified execution records and remain provisional until reproduced; only the final 1,000-power G/H runs and their two period-8 cycles were executed and checked directly in the thread.

## 9. Open items recorded in the thread

25-item roadmap (message 30 §7), 0/25 completed: reproduce all earlier experiments with retained raw data; continue the 992 unresolved G and 998 unresolved H trajectories; checkpointing; exact divergence detectors; classify all algebraic cycles and power-connecting cycles; basins of the period-8 cycles; negative powers under G and H; mechanism behind period 8; norm/trace recurrence; basis-dependence; Silver/Bronze/higher metallic repeats; odd/even family comparison; higher-degree rings; whether algebraic parity predicts recurrence; archive equations/proofs/code; dedicated algebraic Collatzulators; a master recurrence network; a separate Golden Ratio manuscript. Unresolved inventory entries: complete classification of algebraic recurrence; representation-independent Golden Ratio dynamics.
