# Payment and Procurement Drift Monitor

The monitor compares a recent period of payment transactions with a reference period and reports where they differ: payment amounts, payment frequency, vendor activity, the mix of values in categorical fields, and a model's alert rate. Each finding is a plain sentence with the figures behind it, followed by what a reviewer can do next.

> **Important limitation.** A change in transaction patterns does not by itself prove that fraud has increased or that a model has become inaccurate. Confirming a change in model performance requires suitable outcome labels.

## Project status

| | |
|---|---|
| Current release | 0.1.0 |
| Maturity | Alpha. Interfaces may change. |
| Data used so far | Synthetic data only. No real payment or claims data. |
| Institutional use | None. It has not been piloted, adopted or endorsed by any institution. |

## Relationship to the toolkit

This repository is a standalone packaging of one component of the [Public Payment Integrity Toolkit](https://github.com/mostafizurlamar-boop/public-payment-integrity-toolkit), taken from toolkit release 0.3.0. The code is the same; only the package and command names differ. Install the toolkit instead if you want all five components together:

| Component | Standalone repository |
|---|---|
| Temporal Fraud Detection Benchmark | [temporal-fraud-detection-benchmark](https://github.com/mostafizurlamar-boop/temporal-fraud-detection-benchmark) |
| Payment and Procurement Drift Monitor | [payment-procurement-drift-monitor](https://github.com/mostafizurlamar-boop/payment-procurement-drift-monitor) |
| Procurement Anomaly and Relationship Explorer | [procurement-anomaly-relationship-explorer](https://github.com/mostafizurlamar-boop/procurement-anomaly-relationship-explorer) |
| Synthetic Healthcare Claims Test Generator | [synthetic-healthcare-claims-generator](https://github.com/mostafizurlamar-boop/synthetic-healthcare-claims-generator) |
| Pilot Evaluation and Reviewer Report Kit | [pilot-evaluation-report-kit](https://github.com/mostafizurlamar-boop/pilot-evaluation-report-kit) |

## What it checks

| Area | Measure |
|---|---|
| Payment amounts | Distribution of amounts, by Population Stability Index (PSI). A Kolmogorov-Smirnov test is shown for information. |
| Payment frequency | Payments per week, and payments per active vendor per month |
| Vendor activity | Share of recent payments to vendors not seen in the reference period, and the share of value paid to the ten largest vendors |
| Categories | Mix of values in each named column, for example payment method or department |
| Model alert rate | Share of transactions a model alerted on |

Each check is given one of three levels: similar to the reference, moderate difference, or material difference. Levels are based on the size of a difference, not on statistical significance, and the cut-offs are printed in every report.

[Example report](examples/drift_report/drift_report.md)

## Install

Python 3.10 or later.

```
git clone https://github.com/mostafizurlamar-boop/payment-procurement-drift-monitor.git
cd payment-procurement-drift-monitor
python -m pip install -e .
```

## Quick start

```
ppdrift make-data --out out/data
ppdrift run --data out/data/synthetic_payments.csv --out out/drift --reference-end 2024-01-01 --recent-start 2024-10-01 --categorical payment_method,department_id
```

This writes `drift_report.md`, `drift_checks.csv`, `drift_by_period.csv`, `drift.json` and a chart to `out/drift`.

To include a model's alert rate, add `--scores FILE --alert-col COLUMN`, where the file holds the transaction ID and a 0/1 alert column from any screening model. The example report in this repository uses [examples/data/example_alerts.csv](examples/data/example_alerts.csv), which was produced by the [Temporal Fraud Detection Benchmark](https://github.com/mostafizurlamar-boop/temporal-fraud-detection-benchmark).

## Documentation

- [How the monitor works and how to read the report](docs/drift_monitor.md)
- [Data format](docs/data_format.md)
- [How this relates to River and Alibi Detect](docs/related_tools.md)
- [The synthetic dataset](docs/synthetic_data.md)

Streaming detection of changes in an alert rate is available through the optional [River](https://github.com/online-ml/river) library: `python -m pip install -e ".[streaming]"`.

## Limits

- The monitor reports that the data has changed. It cannot say why, and it cannot say whether a model's accuracy has changed.
- Ordinary events such as a new contract, a fiscal year end or a system migration change these measures without any wrongdoing.
- Results in this repository come from synthetic data in which the changes were designed in.

## Development

```
python -m pip install -e ".[dev]"
python -m pytest
```

See [CONTRIBUTING.md](CONTRIBUTING.md). Never include real payment, vendor, provider, patient or claims records in an issue, pull request, test or example.

## License

[MIT](LICENSE)
