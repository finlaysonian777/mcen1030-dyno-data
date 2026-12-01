# Dyno Data

Ian Finlayson, Abby Kowalski, Hugh Stewart — MCEN 1030

Repository: https://github.com/finlaysonian777/mcen1030-dyno-data

## Run

Use Python 3.10 or newer. From this folder:

```sh
python -m pip install -r requirements.txt
python run_all.py
```

The two supplied CSVs go in `data/`. The runner prints powerband, torqueband, average torque, and lambda summaries and saves three 200 dpi figures in `figures/`. No Drive mount is required. `run_all.py` supplies the shared notebook variables and redirects the original root-level CSV paths to `data/`, so the exported analysis source is preserved.

## File map

| File | Inputs | Outputs | Lead or source |
| --- | --- | --- | --- |
| `powerband.py` | Dyno CSV; 90% cutoff | Peak power/torque and RPM limits | Abby |
| `power_torque_plot.py` | Dyno data and band limits | Power and torque figure | Abby |
| `load_map.py` | Dyno CSV | Normalized power map | Ian section in supplied draft |
| `average_torque.py` | Shared `df`; RPM limits; aligned torque Series | Mean torque in lb-ft | Original cell labeled Abby; completion assisted by Codex at Ian's request |
| `lambda_analysis.py` | Dyno CSV and ECU CSV | Binned/interpolated lambda; mixture labels; peak torque and figure | Team; confirm individual lead |
| `run_all.py` | Exported scripts | Runs analyses together and saves figures | Integration assisted by Codex |
| `data/Formula CB7-Run.csv` | Supplied dyno export | Input measurements | Source file copied without content changes |
| `data/Dyno_Runs.csv` | Supplied ECU export | Input measurements | Source file copied without content changes |
| `Project.ipynb` | Original notebook | Notebook with only average-torque source changed | Team |
| `archive/Project-original.ipynb` | Downloaded notebook | Unchanged original snapshot | Team |
| `archive/lambda_draft.py` | Original cell 6 | Unfinished draft, excluded from runner | Team |

The notebook retains the unfinished lambda draft. Do not use Run all on the notebook without addressing that original cell; use `run_all.py` for the integrated version. `archive/lambda_draft.py` deliberately retains its original syntax error.

## Data and interpretation

The dyno CSV was copied from `Formula CB7-Run(in).csv` downloaded locally; only its packaged filename changed. Its metadata identifies Run 28 and a run date of September 18, 2026. The ECU CSV was supplied as `Dyno_Runs.csv`. The files were packaged November 30, 2026. The original acquisition source, ECU run date, sensor calibration, and whether both logs describe the same pull still need team confirmation.

Average torque means the arithmetic mean of rows with positive power inside the inclusive RPM limits. It is sample weighted, not a time average or integral. Empty selections return NaN. The supplied run yields 53.77 lb-ft across 135 powered rows; the export's summary metadata uses a different average and is not the same calculation.

The load-map background is an illustrative Gaussian, not measured engine efficiency. Lambda alignment combines full-throttle samples by RPM; it does not establish causality or rule out fueling as the cause of a dip. The preserved lambda script does not implement a partial-correlation test.

## Report and history

`Ian_sections.txt` contains suggested File Map and File Info text to review and insert into the team report. It does not replace Abby's or Hugh's sections. A final team PDF is still required by the assignment. The dated note in `spec_history/` documents this session only; it is not a reconstruction of the team's earlier history.
