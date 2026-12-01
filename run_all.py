"""Run the exported cells together without editing teammates' source."""
from pathlib import Path
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent
(ROOT / 'figures').mkdir(exist_ok=True)
read_csv = pd.read_csv
def project_csv(path, *args, **kwargs):
    # Redirect the notebook's root paths to the packaged CSV files.
    return read_csv(ROOT / 'data' / Path(path).name, *args, **kwargs)
pd.read_csv = project_csv

figure_names = iter(['power_torque', 'load_map', 'torque_lambda'])
def save_figure(*args, **kwargs):
    plt.savefig(ROOT / 'figures' / (next(figure_names) + '.png'), dpi=200, facecolor='white', bbox_inches='tight')
    plt.close()
plt.show = save_figure

namespace = {'__name__': '__main__'}
try:
    for name in ['powerband.py', 'power_torque_plot.py', 'load_map.py', 'average_torque.py', 'lambda_analysis.py']:
        exec(compile((ROOT / name).read_text(encoding='utf-8'), name, 'exec'), namespace)
finally:
    pd.read_csv = read_csv

