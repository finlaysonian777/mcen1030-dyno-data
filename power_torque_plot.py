#GRAPH OF POWER & TORQUE VS. RPM - Abby
import matplotlib.pyplot as plt                       # loads the graphing tool

plot_df = df[df['Power'] > 0]                         # only looks at where power and torque are greater than zero, therefore ignoring last few rows in the data where the values were negative so as not to scew our data
plot_df = df[df['Torque'] > 0]

#ABBY START HERE FOR GRAPH ANNOTATIONS AND UNDERSTADNING!!:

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