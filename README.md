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



