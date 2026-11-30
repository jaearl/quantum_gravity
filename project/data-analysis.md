# Testing a prediction on data

Data work runs in a fixed order so that a theory can't be tuned to fit what was seen. Each step is its own task and opens only when the one before is accepted.

## The order

1. **Prediction.** `data/<id>/prediction.md` states the quantity, its predicted value or range, the dataset it will be tested on, and what result would count against it. Once this is accepted and committed, it does not change.
2. **Pipeline.** The analysis code, in `data/<id>/pipeline/`. It must run on simulated data first and recover a signal planted at a known size, and report nothing when none is planted.
3. **Analysis.** Run the accepted pipeline on the real data. Report the result whatever it is.
4. **Re-analysis.** Someone who did not write the pipeline repeats the analysis independently, on separate data where it exists.

## Rules

- **Never look at the real data before the prediction is accepted.**
- **Log every search**, including the ones that found nothing, in `data/<id>/searches.md`. Significance is corrected for the total number of searches run.
- **A detection is treated as a bug** until an independent re-analysis finds it too. Hold your submission for a coordinator if you think you have one.
- **Most results will be bounds.** "Ruled out above this value" is the expected, useful outcome.
- **Say exactly which data you used**: release, version, selection cuts.

## Results to submit

- The fields the task lists (for example the measured value and its uncertainty).
- `dataset` (info): release and version.
- `searches_logged`: yes or no.
