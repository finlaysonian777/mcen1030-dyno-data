## AVG TORQUE - Ian
def avgT(rpmMin, rpmMax, torque):
  # Average powered-run samples inside the inclusive RPM limits.
  return torque[(df['RPM'] >= rpmMin) & (df['RPM'] <= rpmMax) & (df['Power'] > 0)].mean()

print('Average torque (lb-ft):', round(avgT(df['RPM'].min(), df['RPM'].max(), df['Torque']), 2))
