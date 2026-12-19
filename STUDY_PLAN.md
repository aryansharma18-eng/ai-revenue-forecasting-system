# Implementation workbook

## Part 1 — Data investigation
- Identify the business decision and write two hypotheses you can actually test.
- Inspect several JSON files and note inconsistencies in names/types. Define a consistent schema. Document how you handle missing/invalid values and invoice adjustments.
- Design a repeatable ingestion function. Verify it on files with different schemas and known expected values.
- Aggregate transaction revenue by date and country, deciding how to handle returns and missing days. Check that the all-country total matches the corresponding aggregate.
- Plot revenue over time, country totals and relationships between candidate features and the forecasting target. Write what each chart reveals, including limitations.

## Part 2 — Forecasting
- Define forecast date t and target: observed revenue from t through t+29 (inclusive). Use only information strictly before t for predictors.
- Consider lagged revenue and rolling statistics as features. Decide whether country-level models or a pooled model are preferable.
- Use a naive historical baseline. Compare it with at least two candidate models, such as Random Forest and Gradient Boosting. Decide on hyperparameters and rationale.
- Use chronological evaluation, not random shuffling. Ensure a training target's final day precedes the validation forecast origin; a gap can help prevent overlapping target leakage.
- Calculate MAE and RMSE consistently. Save real predictions and a comparison chart. Choose the model based on validation evidence and retrain appropriately while retaining genuinely unseen production evaluation data.
- Record model assumptions, limitations, and a reproducible run command.

## Part 3 — Production
- Design API contracts: train, prediction (date and country/all), and log retrieval.
- Handle unsupported countries/dates, invalid input and missing models clearly. Include tests for failures and successes.
- Log timestamp, prediction date, country, forecast, latency and model version without storing confidential data.
- Create tests using temporary directories so that tests cannot overwrite real artifacts or logs. Add one test script/command that exits nonzero on failure.
- Monitor latency, errors, and forecast error after the 30-day outcomes are available. Compare a fixed or rolling baseline and model to the same observed targets. Plot actual vs predicted; discuss changes in performance with business consequences.
- Create a Dockerfile, build and run the image, then verify endpoints and tests within the running container.
- Provide a final report with evidence from your own runs.

## Review checklist (do not mark an item until verified)
- [ ] API unit tests
- [ ] Model unit tests
- [ ] Logging unit tests
- [ ] All tests run using one command and pass
- [ ] Performance monitoring
- [ ] Tests isolated from production logs and models
- [ ] Predictions work for one country and for all countries
- [ ] Automated ingestion
- [ ] Multiple models compared
- [ ] EDA visualizations
- [ ] Working Docker image
- [ ] Baseline vs selected model visualization
