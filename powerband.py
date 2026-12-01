## POWERBAND - Abby
import pandas as pd                     # loads pandas
filename = '/Formula CB7-Run.csv'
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