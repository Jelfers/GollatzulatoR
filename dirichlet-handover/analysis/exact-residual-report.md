# Exact Golden Ratio residuals over all 5,000 checkpoints

Executed 2026-12-19 by Muse. Dataset: `checkpoints_50b.txt`, the
complete retained checkpoint table of the synchronized Collatz–Dirichlet
runs (5,000 checkpoints, N from 10⁷ to 5×10¹⁰ in steps of 10⁷), both
conventions at every checkpoint (first-stabilization A, B, C and
phase-normalized Aₙ, Bₙ, Cₙ). All arithmetic is exact integer
arithmetic. Script: `residual_analysis.py` (GollatzulatoR repository).

## Method: exact residuals instead of decimal proximity

For an ordered pair of populations (u, v) with ratio r = u/v, the exact
residual replaces the decimal distance |r − φ|:

- φ: R(u, v) = u² − uv − v² (minimal polynomial x² − x − 1; roots φ and
  ψ = −1/φ). |R| = 1 with u, v > 0 holds if and only if (u, v) is a
  consecutive Fibonacci pair (Cassini's identity), so |R| = 1 is the
  exact signature of a Fibonacci-ratio population pair.
- φ²: R(u, v) = u² − 3uv + v² (x² − 3x + 1).
- 1/φ: R(u, v) = u² + uv − v² (u/v ≈ 1/φ iff (u+v)/v ≈ φ).
- √2: R(u, v) = u² − 2v² (x² − 2), included as the established
  comparison; this is the engine's own proximity measure.

## 1. Exact Golden Ratio residuals

- **No unit residual exists anywhere.** Across all 5,000 checkpoints,
  both conventions, and all six ordered pairs, |R| = 1 occurs zero
  times for φ, for φ², for 1/φ, and for √2. No checkpoint's populations
  ever form a consecutive Fibonacci pair, in any ordering.
- **Smallest φ residual:** |R| = 227,839, at N = 100,000,000, pair
  (A, B) = (3015, 1897), first-stabilization. The median per-checkpoint
  minimum |R_φ| is ≈ 2.0×10¹¹; raw residuals grow with population size,
  as they must (R is homogeneous of degree 2).
- **The minimum-residual sequence has exactly two record lows:**
  448,229 at N = 10⁷ and 227,839 at N = 10⁸. After N = 10⁸, no
  checkpoint in the remaining 49.9 billion ever produced a smaller exact
  φ residual. The best raw exact approach to φ in the entire dataset
  was already present at 100 million.
- **Best scale-normalized quality** (|R|/v²): 2.42×10⁻⁴, at
  N = 26,130,000,000, ratio C/A = (−1223948)/(−756492). Its continued
  fraction is [1; 1, 1, 1, 1, 1, 1, 1, 1, 2, 2, 15, 1, 4]: nine leading
  1s, agreeing with φ's all-ones continued fraction for nine terms
  before departing. That is the expected shape of any good rational
  approximant to φ; the earlier null-model study of these checkpoints
  (decimal analysis, GollatzulatoR repository) places this checkpoint's
  φ proximity at the 70th percentile of magnitude-matched random
  triples, so the continued-fraction run is recorded as a fact, not as
  evidence of special structure.
- **One exact structural identity (proven, not observed).** Whenever
  X + Y + Z = 0, the φ residual satisfies R(X, Y) = R(X, Z): replacing
  the denominator by the third population does not change the residual,
  since u² − u(−u−v) − (u+v)² = u² − uv − v² identically. Verified at
  all 5,000 checkpoints. Consequence: each population triple carries
  only three distinct φ residuals (one per numerator), not six. The
  identity is special to the φ form; it fails for the φ² and √2
  residual forms. This is the one place where the algebraic dependency
  A + B + C = 0 produces exact Golden Ratio structure, and it is a
  property of the residual form itself, not of the dynamics.

## 2. Fibonacci and Lucas population relationships

- **No population is a Fibonacci or Lucas number.** Of the 30,000
  component values (5,000 checkpoints × 6), zero are Fibonacci numbers
  and zero are Lucas numbers (values > 1; expected Fibonacci hits by
  density ≈ 0.3, so zero is unremarkable). K(N) is never a Fibonacci
  number at any checkpoint.
- **Exact Fibonacci-ratio populations: one event.** At
  N = 1,460,000,000 the populations stand in exact ratio 3/2
  (B/C first-stabilization; A/B phase-normalized, the same triple in
  the two conventions). 3/2 = F4/F3 is a Fibonacci ratio, so this is a
  genuine exact hit, and it is the only one in the 5,000 checkpoints.
  It is a small-denominator rational event (3/2 is also hit exactly by
  the rational controls of the earlier study), not a φ signature: its
  φ residual is large.
- **Successive differences:** two distinct events, each seen in both
  conventions: a component change of −987 = −F₁₆ at N = 1.39×10⁹, and
  −28657 = −F₂₃ at N = 3.144×10¹⁰. Four recorded hits out of 29,994
  component differences; consistent with chance density.

## 3. Successive checkpoint relationships

- The difference triples satisfy ΔA + ΔB + ΔC = 0 at every one of the
  4,999 steps, in both conventions (asserted exactly).
- gcd(|ΔA|, |ΔB|, |ΔC|): 1 at 6,021 of 9,998 convention-steps, 2 at
  1,580, 3 at 618; the differences are usually coprime as a triple.
- **Fibonacci recurrence in the populations: zero.** X_{i+1} = X_i +
  X_{i−1} never holds, for any component, either convention, or K,
  anywhere in the 5,000 checkpoints. Arithmetic recurrence
  X_{i+1} = 2X_i − X_{i−1} holds 0–1 times per component (chance level).
  K satisfies it 4,957 of 4,998 times, which is an artifact: K is a
  nondecreasing step function, and any three equal consecutive values
  satisfy the arithmetic recurrence trivially. Recorded so it is not
  misread as structure.

## 4. Recurrence in population ratios

The two Möbius maps that fix φ exactly, r → 1 + 1/r and r → 1/(r − 1),
were tested exactly (rational arithmetic) on every successive pair of
checkpoints, every ordered population pair, both conventions:
**zero exact hits.** Successive ratios are never related by the φ
recurrence, exactly, anywhere in the dataset. The best ratio's
continued fraction is reported in §1.

## 5. Recursive structure of the residuals themselves

- The per-checkpoint minimum |R_φ| sequence has exactly two record
  lows (§1) and is never itself a Fibonacci or Lucas number at any
  checkpoint (zero occurrences).
- Successive residuals share a common factor often: gcd(|R_i|,
  |R_{i+1}|) > 1 at ≈ 16% of steps. The counts are identical across
  pairs sharing a numerator (804 = 804, 787 = 787, 826 = 826 in the
  first-stabilization convention). By the identity of §1 this is forced
  algebraically: residuals built from the same triple are not
  independent sequences, so their gcd coincidences are a property of
  the A + B + C = 0 dependency, not of the dynamics. No other recursive
  pattern was found in the residual sequences.

## 6. Fractions constructed from successive residuals

59,988 successive-residual fractions R_{i+1}/R_i were formed (12
pair-conventions × 4,999 steps) and tested exactly:

- None is a Fibonacci or Lucas ratio, and none is the negative of one.
- The φ residual of the successive residual pair (R_{i+1}, R_i) is
  never ±1: the residuals do not themselves form consecutive-Fibonacci
  relationships at the next level up.

## Verification boundary

This round processed the complete checkpoint dataset: all 5,000
checkpoints, exact integer arithmetic throughout; decimal proximity was
used only to label which root (φ or ψ) a ratio sits near, never as the
measure. The headline minimum (227,839 at N = 10⁸) and the collapse
identity were independently recomputed by a second, separate code path
with identical results. Per-integer data beyond the checkpoints was not
used and none was inferred. The earlier decimal-proximity analysis is a
separate, prior result and is not repeated here.

## Classification

- *Proven:* the residual collapse identity R(X, Y) = R(X, Z) under
  X + Y + Z = 0 (§1), pure algebra.
- *Executed computation, positive facts:* the two record lows and their
  locations; the single exact 3/2 event; the two Fibonacci differences;
  the best ratio and its continued fraction.
- *Executed computation, negative results (preserved):* no unit
  residuals for φ, φ², 1/φ, or √2; no Fibonacci or Lucas populations;
  no Fibonacci recurrence in populations; no exact Möbius recurrence
  in ratios; no Fibonacci structure in successive-residual fractions.
- *Not claimed:* any inference from these exact tests to the open
  question whether |C/A| → √2 (equivalently σ_j → 1/2) along K(N).
  The exact residuals neither settle nor materially constrain it.
