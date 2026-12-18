# Inspector Cloud examples

[Inspector Cloud](https://oyzer0.com/) is a browser-based JSON checker from [OYZER0, LLC](https://oyzer0.com/about#company). [Junyuan Huang](https://oyzer0.com/team#founder) leads its development.

These four synthetic responses exercise [two rule sets](https://oyzer0.com/docs#rules). Each pair changes a single field. The reports are exports from the browser checker. No model was called.

| Open the checker | Input JSON | Exported report | Result |
| --- | --- | --- | --- |
| [Invoice with a quoted total](https://oyzer0.com/demo?example=quoted-total) | [String](inputs/quoted-total.json) | [6/7](reports/quoted-total.json) | `total` must be a number |
| [Corrected invoice](https://oyzer0.com/demo?example=numeric-total) | [Number](inputs/numeric-total.json) | [7/7](reports/numeric-total.json) | All checks pass |
| [Ticket with a percentage](https://oyzer0.com/demo?example=percent-confidence) | [92](inputs/percent-confidence.json) | [6/7](reports/percent-confidence.json) | `confidence` must be between 0 and 1 |
| [Corrected ticket](https://oyzer0.com/demo?example=fraction-confidence) | [0.92](inputs/fraction-confidence.json) | [7/7](reports/fraction-confidence.json) | All checks pass |

## Reproduce a result

Open a case above. Select **Download JSON report** and compare its `checks` array with the saved report. Then change the value in the editor and select **Run checks**. The evaluation time changes on every run.

To compare two exports locally, run the included Python 3 script from this directory. It uses only the standard library.

```sh
python3 compare.py reports/quoted-total.json reports/numeric-total.json
```

```text
invoice    6/7 -> 7/7
total      FAIL -> PASS
```

The script compares rule outcomes. A passing report means the response satisfies the field rules. It cannot tell whether the amount matches the original invoice or whether a ticket went to the right team.

[Product documentation](https://oyzer0.com/docs) · [Recorded streaming tests](https://oyzer0.com/examples/invoice) · [Contact](mailto:admin@oyzer0.com)
