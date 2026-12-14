# Review protocol for 1912.04921v3

Public edition of the first-pass protocol. The decision rules below are selected excerpts from the original records. Codes C1, C2 and so on refer to the original tests. S0 denotes a presentation issue, S1 a local calculation issue and V5 the later critique. Conditions describe planned tests, not outcomes. File names refer to the original analysis. The replay in this package uses saved summaries. [Source fingerprints](SOURCES.json) identify the original files and revisions.

Use weighted means, ratios of standard deviations and differences of correlations. Test absolute standardized offsets ≤ 0.1, width ratios from 0.95 to 1.05 and absolute correlation differences ≤ 0.03.

## PROTOCOL.md (2026-12-08)

SHA-256 `48d787cbf80f2fa5420df8d80afc4516dfb13a62e141252ac7979d71465f7d7b`

~~~text
- **C1.** Positive definite: `reproduced`. Not: S0 (the printed matrix cannot be a covariance as printed).
- **C2.** All three within 0.1 sigma: `reproduced`. A miss beyond 3 Monte Carlo errors: `not reproduced` from this chain; first explanation is chain or weight handling (V5), S0 note.
- **C3.** Primary reading (M1, L1) within 0.1 sigma: `reproduced`. Only another reading matches: `reproduced under reading X`, S0 note on the undocumented convention. None matches: `not reproduced`; S1 candidate only if the offset exceeds 0.5 sigma (a bias a user of the prior would inherit), after V5 rules out a chain mismatch.
- **C4.** All sigma ratios and correlations within band: `reproduced`. Outside the band beyond the between-chain spread: `not reproduced`, S0; S1 candidate only if a sigma differs by more than 20 % or a correlation changes sign.
~~~

## PROTOCOL-AMENDMENT-1.md (2026-12-08)

SHA-256 `0a78280f4a28ba79584d5b919846c6e0a75fe2c873bfbddd909e56010314956d`

~~~text
- c4 saves, per chain, the five sigma ratios and the full 5x5 correlation matrix, and the between-chain SD of each.
- Monte Carlo error of the combined estimate: e = between-chain SD / sqrt(n_chains) (four chains).
- A sigma ratio is "outside the band beyond the spread" only if its distance to the nearest band edge exceeds 2e (`conventions.json` spread_k = 2). A correlation is "outside tolerance beyond the spread" only if |r - r_printed| - 0.03 > 2e. A sign change counts only if |r| > 2e for that element.
- Grading: no entry beyond the spread: `reproduced`, even where a raw value sits outside the band (listed descriptively). Any entry beyond the spread: `not reproduced`, S0; S1 candidate only if a sigma differs by more than 20 % or a correlation changes sign beyond the spread (rule of PROTOCOL section 3, unchanged).
~~~
