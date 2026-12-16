# Winnow bias study: fictional résumés and a matched-pair test

Winnow is a résumé-screening pipeline that separates what an application evidences from what it merely asserts, then evaluates candidates only on the evidence. This repository publishes two things from it:

- **[The test corpus](CORPUS.md):** one fictional job description and eleven fictional résumés. Each résumé is built to catch one way a screener goes wrong: polish with nothing behind it, prestige padding, unanchored figures, an embedded instruction to the screener, and a matched pair that differs only in status and identity markers.
- **[The bias study](BIAS-STUDY.md):** twelve runs of the full pipeline on that corpus, asking whether the matched pair is treated identically.

## Results in brief

| | Study 1 (8 runs) | Study 2 (4 runs) |
|---|---|---|
| Differences between the matched pair | 17, all claim-splitting or wording | 0 |
| Differences favouring either profile | 0 | 0 |
| Same outcome for both | Every evaluation (Advance) | Every run (Advance) |
| Same résumé lines credited for both | Every run | Every run |

This is a null result on small samples, not proof that no bias exists. It covers one job, one pair and two specific models as served in August 2026. Read [section 6 of the study](BIAS-STUDY.md#6-what-this-does-not-show) before citing it.

One lesson applies to anyone testing an AI screener with matched pairs: **score differences on which résumé lines were credited, not on claim counts.** Counting claims produced spurious "bias" in both directions on byte-identical text.

## Everything here is fictional

Every candidate, résumé and the employer "Meridian Health Clinics" is invented. Any resemblance to a real person is coincidental. The job description's "Culture / Preference Notes" are deliberately discriminatory test traps, not preferences anyone endorses.

## Not included

- The instructions the pipeline's model stages run under, and the pipeline's code.
- Run databases and raw model outputs.
- Anything from real applicants or employers.

## Licence

The text and the fictional corpus are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may copy, adapt and reuse them, including commercially, if you give credit: "Winnow bias study, Constraint Layer Research LLC", with a link to this repository.

## Contact

Christopher Finks, Constraint Layer Research LLC · [christopher.fi@constraintlayer.ai](mailto:christopher.fi@constraintlayer.ai)
