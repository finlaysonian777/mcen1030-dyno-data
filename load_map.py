import numpy as np 
import matplotlib.pyplot as plt
import pandas as pd 

##3D LOAD GRAPH (COLOR)

# Load the dataset from the CSV file; skip the first 3 lines of header/metadata
df = pd.read_csv('Formula CB7-Run.csv', skiprows=3, index_col=False)

# Filter the data to keep only rows where engine 'Power' is greater than 0 (removing coasting/errors)
plot_df = df[df['Power'] > 0]

# Extract the 'RPM' column as a simple list of numbers (NumPy array)
rpm = plot_df['RPM'].values

# Extract the 'Power' column as a list of horsepower values
hp = plot_df['Power'].values

# Find the single highest horsepower value in our dataset
outHPmax = hp.max()

# Calculate engine load by dividing power by max power, keeping the results strictly between 0 and 1
load = np.clip(hp / outHPmax, 0, 1)

# Create a grid of points (mesh) between the lowest and highest RPM, and between 0 and 1 load for the background map
R, L = np.meshgrid(np.linspace(rpm.min(), rpm.max(), 100), np.linspace(0, 1, 100))

# Filter the rows where horsepower is within the top 90% powerband of maximum power
power_rows = plot_df[plot_df['Power'] >= 0.90 * outHPmax]

# Find the RPM value where the highest torque was measured
peak_torque_rpm = plot_df.loc[plot_df['Torque'].idxmax(), 'RPM']

# Determine the width/spread of the powerband to help shape our background shading
spread = max((power_rows['RPM'].max() - power_rows['RPM'].min()) / 2, 1)

# Generate a mathematical bell curve (Gaussian distribution) to create an illustrative load intensity background
Z = L * np.exp(-((R - peak_torque_rpm) / spread)**2)

# Set the physical size of the figure (8 inches wide by 5 inches tall)
plt.figure(figsize=(8, 5))

# Draw the smooth, colored contour background based on our grid and intensity values using 'plasma' colors
contour = plt.contourf(R, L, Z, levels=20, cmap='plasma')

# Add a color bar scale on the right side of the graph to show what the background colors represent
plt.colorbar(contour, label='Illustrative Load Intensity')

# Plot the actual data points as cyan circles with black outlines over the background
plt.scatter(rpm, load, color='cyan', edgecolor='black', s=30, label='Actual Run Points')

plt.title('Engine Operating Map: Load vs. RPM (Formula CB7)', fontsize=12)

# Label the horizontal axis (X-axis) as RPM
plt.xlabel('RPM', fontsize=10)

# Label the vertical axis (Y-axis) as engine load proportion
plt.ylabel('Load (Actual Power / Max Power)', fontsize=10)

# Turn on gridlines using dashed lines with 50% transparency for better readability
plt.grid(True, linestyle='--', alpha=0.5)

plt.legend()

# Automatically adjust padding so labels and titles fit neatly inside the window
plt.tight_layout()

plt.show()
