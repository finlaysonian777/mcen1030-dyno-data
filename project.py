# -*- coding: utf-8 -*-
"""Project

Original file is located at
    https://colab.research.google.com/drive/1pJpDwulZKoXzO1sahReJM-OAyjHauDNS

# Dyno Data
Ian Finlayson, Abby Kowalski, Hugh Stewart

11/30/2026 · [GitHub repository](https://github.com/finlaysonian777/mcen1030-dyno-data)
"""

import numpy as np # Imports the NumPy library for numerical operations (like math arrays)
import matplotlib.pyplot as plt # Imports PyPlot for creating charts and graphs
import pandas as pd # Imports Pandas for reading and working with table-like data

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

# Add a clear title to the top of the plot
plt.title('Engine Operating Map: Load vs. RPM (Formula CB7)', fontsize=12)

# Label the horizontal axis (X-axis) as RPM
plt.xlabel('RPM', fontsize=10)

# Label the vertical axis (Y-axis) as engine load proportion
plt.ylabel('Load (Actual Power / Max Power)', fontsize=10)

# Turn on gridlines using dashed lines with 50% transparency for better readability
plt.grid(True, linestyle='--', alpha=0.5)

# Display the legend (box showing what the cyan dots mean)
plt.legend()

# Automatically adjust padding so labels and titles fit neatly inside the window
plt.tight_layout()

# Render and show the final plot on the screen
plt.show()

## POWERBAND - Abby
import pandas as pd                     # loads pandas
filename = 'Formula CB7-Run.csv'
df = pd.read_csv(filename, skiprows=3, index_col=False)  # opens the file, skips the first three rows cause in my table the first three arent actual values, tells pandas to use first clolumn as data, not as a label even though each row in the file ends with an extra comma
cutoff = 0.90                           # 0.90 is chosen by us to mean that power within 90% of the max power is considered to be close to best

power_cutoff = cutoff * df['Power'].max()          # multiplies cutoff value by maximum power found in file
power_rows = df[df['Power'] >= power_cutoff]       # goes through all rows and keeps only the ones where the power is greater than or equal to the power_cutoff
pb_min= power_rows['RPM'].min()      # lowest RPM value that was within the acceptable power_rows
pb_max= power_rows['RPM'].max()         #highest RPM value that was within the acceptable power_rows
power_band=pb_max - pb_min            #calculates range of RPMS
print('Peak power:', round(df['Power'].max(), 2))               # prints the highest power but rounds it to 2 decimal places because in the file its a large number
print('Lowest Accepted RPM for power:',pb_min)
print('Highest Accepted RPM for power:',pb_max)
print('Power Band: ', power_band)
print('----------------------------------------')
torque_cutoff = cutoff * df['Torque'].max()
torque_rows = df[df['Torque'] >= torque_cutoff]
tb_min=torque_rows['RPM'].min()
tb_max=torque_rows['RPM'].max()
torque_band=tb_max - tb_min
print('Peak torque:', round(df['Torque'].max(), 2))
print('Lowest Accepted RPM for torque:', tb_min)
print('Highest Accepted RPM for torque:', tb_max)
print('Torque Band: ', torque_band)

#GRAPH OF POWER & TORQUE VS. RPM - Abby
import matplotlib.pyplot as plt                       # loads the graphing tool

plot_df = df[df['Power'] > 0]                         # only looks at where power and torque are greater than zero, therefore ignoring last few rows in the data where the values were negative so as not to scew our data
plot_df = df[df['Torque'] > 0]

fig, ax1 = plt.subplots(figsize=(10, 6))              # makes an empty graph, 10 wide by 6 tall

ax1.plot(plot_df['RPM'], plot_df['Power'], color='red', linewidth=2, label='Power (hp)')   # draws the power line
ax1.set_xlabel('Engine speed (RPM)')                  # label under the graph
ax1.set_ylabel('Power (hp)', color='red')             # label on the left side

ax2 = ax1.twinx()                                     # adds a second scale on the right side
ax2.plot(plot_df['RPM'], plot_df['Torque'], color='blue', linewidth=2, label='Torque (lb-ft)')  # draws the torque line
ax2.set_ylabel('Torque (lb-ft)', color='blue')        # label on the right side

ax1.axvspan(pb_min, pb_max, color='red', alpha=0.15, label='Power band (90%)')     # shades the power band using your pb_min and pb_max
ax2.axvspan(tb_min, tb_max, color='blue', alpha=0.10, label='Torque band (90%)')   # shades the torque band using your tb_min and tb_max

ax1.set_title('Dyno Run #28: Power and Torque vs RPM')   # title at the top
ax1.grid(True, alpha=0.3)                                # light grid lines

h1, l1 = ax1.get_legend_handles_labels()              # collects the legend items from the left scale
h2, l2 = ax2.get_legend_handles_labels()              # collects the legend items from the right scale
ax1.legend(h1 + h2, l1 + l2, loc='lower center')      # shows one combined legend

plt.show()                                            # displays the graph

## AVG TORQUE - Ian

# Define a custom function that calculates the average torque within a specific RPM range
def avgT(rpmMin, rpmMax, torque):
  # 1. df['RPM'] >= rpmMin: Checks if the RPM is greater than or equal to the minimum limit
  # 2. df['RPM'] <= rpmMax: Checks if the RPM is less than or equal to the maximum limit
  # 3. df['Power'] > 0: Ensures we only look at active runs (where power is positive)
  # 4. We use the '&' symbol to make sure all three conditions are true simultaneously
  # 5. Finally, .mean() calculates the mathematical average of the torque values that matched those filters
  return torque[(df['RPM'] >= rpmMin) & (df['RPM'] <= rpmMax) & (df['Power'] > 0)].mean()

# Call our function using the absolute minimum and maximum RPM in the data, then round the final answer to 2 decimal places
print('Average torque (lb-ft):', round(avgT(df['RPM'].min(), df['RPM'].max(), df['Torque']), 2))

## LAMBDA TO TORQUE
import pandas as pd
import numpy as np

def lamVal(lam): # functions sees if lamba value is above or below those values. prints whatever string it is
    if lam > 1.02:
        return 'lean'
    elif lam < 0.98:
        return 'rich'
    else:
        return 'near stoichiometric'

# ---- Torque: the dyno file ----
dyno = pd.read_csv('Formula CB7-Run.csv', skiprows=3, index_col=False)  #reads csv
dyno = dyno[dyno['Power'] > 0]                          # removes the coast-down rows at the end

# ---- Lambda: the engine computer file ----
ecu = pd.read_csv('Dyno_Runs.csv', encoding='utf-8-sig')            # opens the engine computer log   ********************************google
pulls = ecu[ecu['Throttle Position(%)'] >= 95]                      # keeps only the two full-throttle pulls
pulls = pulls[['RPM(RPM)', 'Internal Wideband 1 Lambda(λ)']].copy() # keeps just RPM and lambda with correct λ character, decided rpm is read ans rpm and lamba value is read as λ (word form)
pulls.columns = ['RPM', 'Lambda']                                   # gives them simple names
pulls = pulls[pulls['Lambda'] > 0]                                  # removes empty lambda readings
pulls['RPM bin'] = (pulls['RPM'] // 250) * 250                      # groups RPM into 250-wide buckets *******************************google
lam_by_rpm = pulls.groupby('RPM bin')['Lambda'].mean()              # average lambda in each bucket

# ---- Combine them by RPM ----   all of these three lines index it so that the rpm and torque line up WRT, essentially combining both files
table = dyno[['RPM', 'Torque']].copy()                              # starts with the dyno's RPM and torque
table['Lambda'] = np.interp(table['RPM'], lam_by_rpm.index + 125, lam_by_rpm.values)  # estimates lambda at each dyno RPM    ****************go thru and simplify!!!
table['Mixture'] = table['Lambda'].apply(lamVal)                    # labels every row rich / lean / near stoichiometric

# ---- Peak torque and its lambda ----
peak = table.loc[table['Torque'].idxmax()]                          # the row with the highest torque
print('Peak torque:', round(peak['Torque'], 1), 'at', peak['RPM'], 'RPM')
print('Lambda at peak torque:', round(peak['Lambda'], 3), '-', peak['Mixture'])
print('Lambda range during the pull:', round(table['Lambda'].min(), 3), 'to', round(table['Lambda'].max(), 3))
print(table['Mixture'].value_counts())                              # counts rows in each category

#---- Graph Section ----
import matplotlib.pyplot as plt
fig, ax1 = plt.subplots(figsize=(10, 6))  # creates an empty graph of the size 10 by 6
ax1.plot(table['RPM'], table['Torque'], color='blue', linewidth=2, label='Torque (lb-ft)') # draws torque line, top curve labels it in the key
ax1.set_xlabel('Engine speed (RPM)') # labels x-axis
ax1.set_ylabel('Torque (lb-ft)', color='blue') # labels left axis
ax2 = ax1.twinx()                              # adds a second axis on the right
ax2.plot(table['RPM'], table['Lambda'], color='green', linewidth=2, label='Lambda') # draws lambda line, bottom line labels in key
ax2.axhline(1.0, color='gray', linestyle='--', label='Lambda = 1 (stoichiometric)')   # draws dashed line for perfect balance
ax2.set_ylabel('Lambda', color='green') # label on the right
ax2.set_ylim(0.6, 1.1) # sets vertical limits for lambda, aka the scale
ax1.scatter(peak['RPM'], peak['Torque'], color='black', zorder=5, label='Peak torque') # puts a dot on peak torque
ax1.set_title('Torque and Lambda vs RPM') # graph title
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc='lower right') # puts legend in bottom right
plt.show() # displays the final graph
