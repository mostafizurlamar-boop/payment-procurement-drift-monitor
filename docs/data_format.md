# Data format

The tool reads transaction data from a CSV file with one row per payment.

## Required columns

| Default name | Content | Notes |
|---|---|---|
| `transaction_id` | Unique identifier for the payment | Read as text. Must be unique and not blank. |
| `date` | Payment date | Any format pandas can parse; `YYYY-MM-DD` is safest. |
| `amount` | Payment amount | Numeric. One currency throughout the file. |
| `vendor_id` | Identifier of the vendor, supplier or payee organisation | Read as text. |

## Optional inputs

| Input | Use |
|---|---|
| Categorical columns named with `--categorical` | The mix of values in each column is compared between the two periods, for example `payment_method` or `department_id`. |
| A 0/1 alert column named with `--alert-col` | The share of transactions a model alerted on is compared between the two periods. |
| A separate scores file given with `--scores` | A CSV holding the transaction ID and the alert column, joined to the data by ID. |

A `label` column is not needed and is ignored. Other columns are ignored too.

## Different column names

If your file uses other headers, name them on the command line:

```
ppdrift run --data payments.csv --out out/run \
  --id-col PaymentRef --date-col PaidOn --amount-col GrossAmount --vendor-col SupplierNo
```

## Checks made when a file is loaded

The loader stops with an explanatory message if a required column is missing, a date or amount cannot be read, or an ID is blank or repeated. Rows are then sorted by date.

## Before using real data

- Work inside your institution's approved environment.
- Remove or pseudonymise fields the analysis does not need. The vendor ID is used only to group payments, so a consistent pseudonym works as well as the real identifier.
- Do not commit the file, or any output that quotes it, to a public repository. Output files contain transaction IDs.
