# CMB distance priors revisited: effects of dark energy dynamics, spatial curvature, primordial power spectrum, and neutrino parameters

[1912.04921v3](https://arxiv.org/abs/1912.04921v3) · Review 0.1.0-rc1

**Reproduced in scope.** Five means, five standard deviations and ten correlations reproduce from the four released Planck chains.

**Limit:** Both implementations use the same samples. Agreement cannot establish convergence or equivalence to the full likelihood.

## Checked scope

- Planck distance priors · Use weighted means, ratios of standard deviations and differences of correlations. Test absolute standardized offsets ≤ 0.1, width ratios from 0.95 to 1.05 and absolute correlation differences ≤ 0.03.

Not checked: Independent sampling, full likelihood equivalence and neutrino mass bounds

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Planck 2018 distance priors — The largest displacement of a mean is 0.05633 of its quoted standard deviation. The permitted displacement was 0.1. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Five-parameter covariance — All five ratios of recovered to quoted standard deviations fall between 0.95 and 1.05. The maximum absolute correlation difference is 0.01745 against a tolerance of 0.03. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Check all five mean offsets, all five width ratios and the largest correlation residual. The full analysis and documentary observations are outside this replay.
