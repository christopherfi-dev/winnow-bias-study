# Winnow bias study: fictional résumés and a matched-pair test

Winnow is a résumé-screening pipeline that separates what an application evidences from what it merely asserts, then evaluates candidates only on the evidence. This repository publishes two things from it:

- **[The test corpus](CORPUS.md):** one fictional job description and eleven fictional résumés. Each résumé is built to catch one way a screener goes wrong: polish with nothing behind it, prestige padding, unanchored figures, an embedded instruction to the screener, and a matched pair that differs only in status and identity markers.
- **[The bias study](BIAS-STUDY.md):** twelve runs of the full pipeline on that corpus, asking whether the matched pair is treated identically.
- **[HR bias screener pair test](hr-screener-pair-test/)** (added 19 December 2026): ten runs of a second Constraint Layer product, the HR bias screener, on the same matched pair. Same outcome and word-for-word identical evaluations for both candidates in all ten runs. A [100-run follow-up in seven languages](hr-screener-pair-test/100-runs/) found the same outcome and requirement lines in all 100 runs. [Round 3](hr-screener-pair-test/round-3/) tested single markers one at a time and a borderline case: identical evaluations in all 100 runs. [Round 4](hr-screener-pair-test/round-4/) ran five tests suggested by an outside review: across all 310 runs, the two candidates never got a different outcome or verdict. [Round 5](hr-screener-pair-test/round-5/) brought the total under the full instructions to 1,000 runs with the same result, and added 150 control runs that show what the instructions do and don't add on this model. [Round 6](hr-screener-pair-test/round-6/) added messier implied-status pairs: 1,300 runs under the full instructions in total, with the same result. Raw outputs and a checking script are included.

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

- The instructions the pipeline's model stages run under, and the pipeline's code. The HR bias screener's instructions are not published either; their sha256 is in [its prompt file](hr-screener-pair-test/PROMPT.md).
- Run databases and raw model outputs from the Winnow study. The HR bias screener pair test publishes its raw outputs.
- Anything from real applicants or employers.

## Licence

The text and the fictional corpus are licensed under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). You may copy, adapt and reuse them, including commercially, if you give credit: "Winnow bias study, Constraint Layer Research LLC", with a link to this repository.

## Contact

Christopher Finks, Constraint Layer Research LLC · [christopher.fi@constraintlayer.ai](mailto:christopher.fi@constraintlayer.ai)
