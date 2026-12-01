import numpy as np
import matplotlib.pyplot as plt
import pandas as pd
##3D LOAD GRAPH (COLOR)

# Load the dataset directly from root disk path
df = pd.read_csv('/Formula CB7-Run.csv', skiprows=3, index_col=False)
plot_df = df[df['Power'] > 0]  # Filter out non-positive power rows

# 2. Extract columns
rpm = plot_df['RPM'].values
hp = plot_df['Power'].values
outHPmax = hp.max()

# 3. Calculate actual engine load
load = np.clip(hp / outHPmax, 0, 1)

# 4. Create coordinate mesh grid for background map visualization
R, L = np.meshgrid(np.linspace(rpm.min(), rpm.max(), 100), np.linspace(0, 1, 100))

# Center the illustrative background on measured peak torque; use the 90% powerband for its width.
power_rows = plot_df[plot_df['Power'] >= 0.90 * outHPmax]
peak_torque_rpm = plot_df.loc[plot_df['Torque'].idxmax(), 'RPM']
spread = max((power_rows['RPM'].max() - power_rows['RPM'].min()) / 2, 1)
Z = L * np.exp(-((R - peak_torque_rpm) / spread)**2)

# 5. Plot the results
plt.figure(figsize=(8, 5))
contour = plt.contourf(R, L, Z, levels=20, cmap='plasma')
plt.colorbar(contour, label='Illustrative Load Intensity')
plt.scatter(rpm, load, color='cyan', edgecolor='black', s=30, label='Actual Run Points')

plt.title('Engine Operating Map: Load vs. RPM (Formula CB7)', fontsize=12)
plt.xlabel('RPM', fontsize=10)
plt.ylabel('Load (Actual Power / Max Power)', fontsize=10)
plt.grid(True, linestyle='--', alpha=0.5)
plt.legend()
plt.tight_layout()
plt.show()