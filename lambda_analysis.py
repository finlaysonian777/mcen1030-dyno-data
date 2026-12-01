## LAMBDA TO TORQUE
import pandas as pd
import numpy as np

def lamVal(lam):
    if lam > 1.02:
        return 'lean'
    elif lam < 0.98:
        return 'rich'
    else:
        return 'near stoichiometric'

# ---- Torque: the dyno file ----
dyno = pd.read_csv('/Formula CB7-Run.csv', skiprows=3, index_col=False)
dyno = dyno[dyno['Power'] > 0]                          # removes the coast-down rows at the end

# ---- Lambda: the engine computer file ----
ecu = pd.read_csv('/Dyno_Runs.csv', encoding='utf-8-sig')            # opens the engine computer log
pulls = ecu[ecu['Throttle Position(%)'] >= 95]                      # keeps only the two full-throttle pulls
pulls = pulls[['RPM(RPM)', 'Internal Wideband 1 Lambda(λ)']].copy() # keeps just RPM and lambda with correct λ character
pulls.columns = ['RPM', 'Lambda']                                   # gives them simple names
pulls = pulls[pulls['Lambda'] > 0]                                  # removes empty lambda readings
pulls['RPM bin'] = (pulls['RPM'] // 250) * 250                      # groups RPM into 250-wide buckets
lam_by_rpm = pulls.groupby('RPM bin')['Lambda'].mean()              # average lambda in each bucket

# ---- Combine them by RPM ----
table = dyno[['RPM', 'Torque']].copy()                              # starts with the dyno's RPM and torque
table['Lambda'] = np.interp(table['RPM'], lam_by_rpm.index + 125, lam_by_rpm.values)  # estimates lambda at each dyno RPM
table['Mixture'] = table['Lambda'].apply(lamVal)                    # labels every row rich / lean / near stoichiometric

# ---- Peak torque and its lambda ----
peak = table.loc[table['Torque'].idxmax()]                          # the row with the highest torque
print('Peak torque:', round(peak['Torque'], 1), 'at', peak['RPM'], 'RPM')
print('Lambda at peak torque:', round(peak['Lambda'], 3), '-', peak['Mixture'])
print('Lambda range during the pull:', round(table['Lambda'].min(), 3), 'to', round(table['Lambda'].max(), 3))
print(table['Mixture'].value_counts())                              # counts rows in each category

# ---- Graph ----
import matplotlib.pyplot as plt
fig, ax1 = plt.subplots(figsize=(10, 6))
ax1.plot(table['RPM'], table['Torque'], color='blue', linewidth=2, label='Torque (lb-ft)')
ax1.set_xlabel('Engine speed (RPM)')
ax1.set_ylabel('Torque (lb-ft)', color='blue')
ax2 = ax1.twinx()                                                   # second scale on the right
ax2.plot(table['RPM'], table['Lambda'], color='green', linewidth=2, label='Lambda')
ax2.axhline(1.0, color='gray', linestyle='--', label='Lambda = 1 (stoichiometric)')   # the "perfect" line
ax2.set_ylabel('Lambda', color='green')
ax2.set_ylim(0.6, 1.1)
ax1.scatter(peak['RPM'], peak['Torque'], color='black', zorder=5, label='Peak torque')
ax1.set_title('Torque and Lambda vs RPM')
h1, l1 = ax1.get_legend_handles_labels()
h2, l2 = ax2.get_legend_handles_labels()
ax1.legend(h1 + h2, l1 + l2, loc='lower right')
plt.show()