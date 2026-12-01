## AVG TORQUE - Ian

# Define a custom function that calculates the average torque within a specific RPM range
def avgT(rpmMin, rpmMax, torque):
  return torque[(df['RPM'] >= rpmMin) & (df['RPM'] <= rpmMax) & (df['Power'] > 0)].mean()

# Call our function using the absolute minimum and maximum RPM in the data, then round the final answer to 2 decimal places
print('Average torque (lb-ft):', round(avgT(df['RPM'].min(), df['RPM'].max(), df['Torque']), 2))
