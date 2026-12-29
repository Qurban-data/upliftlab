# UpliftLab

Causal machine learning on a real randomised email test with 64,000 customers.

**Live dashboard:** https://qurban-data.github.io/upliftlab/

[![Test results](og-1.png)](https://qurban-data.github.io/upliftlab/)

| [![Customers](og-2.png)](https://qurban-data.github.io/upliftlab/customers.html) | [![Campaign planner](og-3.png)](https://qurban-data.github.io/upliftlab/planner.html) |
|---|---|
| Customers | Campaign planner |

## Question

A shop sent a men's email, a women's email or nothing, at random. Is it worth building a model that picks the best email for each customer?

## Answer

**No, not on this evidence.** Personalisation adds 1.4 visits per 1,000 customers over sending the men's email to everyone, with a 95% interval from -1.2 to +4.0.

| Rule | Customers who visit |
|---|---|
| Nobody gets an email | 10.6% |
| Women's email to all | 15.2% |
| Men's email to all | 18.2% |
| Best email per customer (model) | 18.4% |

Two findings are still useful:

- The women's email barely moves men's-only buyers (+1.1 visits per 100, against +7.4 for women's-only buyers). Skipping them cuts 45% of the emails and keeps 89% of the extra visits.
- With budget for 30% of customers, ranking by likelihood to visit beats ranking by predicted uplift (27 against 21 extra visits per 1,000).

## Method

- **AIPW (doubly robust) scores** for each customer and arm, using the known random assignment
- **DR-learner** for individual effects, gradient boosting with strong regularisation
- **Nested cross-fitting**, repeated 10 times, so nobody is scored by a model that saw them
- **Paired policy comparison** and 1,000 bootstrap samples for the gain curves
- **Randomisation check** before any modelling

## Tests

`tests/test_uplift.py` runs the pipeline on synthetic customers where the truth is known. It finds a planted 4-point personal gain, reports no gain when there is none, and stays unbiased with a deliberately wrong outcome model.

## Run

```bash
pip install -r requirements.txt
./get_data.sh
python src/run.py        # about 2 minutes on 2 CPU cores
python src/export.py && python build_page.py
python -m pytest tests
```

## Limits

The outcome is a site visit within two weeks, not profit, and the data has no email cost.

Data: Kevin Hillstrom, MineThatData E-Mail Analytics Challenge (2008).
