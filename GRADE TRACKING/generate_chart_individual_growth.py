import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

# Calculate mean CEFR Total scores for each term
mean_y1t1 = df['CEFRTotalY1T1'].mean()
mean_y1t2 = df['CEFRTotalY1T2'].mean()
mean_y2t1 = df['CEFRTotalY2T1'].mean()
mean_y2t2 = df['CEFRTotalY2T2'].mean()
mean_y3t1 = df['CEFRTotalY3T1'].mean()
mean_y3t2 = df['CEFRTotalY3T2'].mean()

# Create a DataFrame for plotting
plot_data = pd.DataFrame({
    'Term': ['Y1T1', 'Y1T2', 'Y2T1', 'Y2T2', 'Y3T1', 'Y3T2'],
    'Mean CEFR Total Score': [mean_y1t1, mean_y1t2, mean_y2t1, mean_y2t2, mean_y3t1, mean_y3t2]
})

# Set up the plot style
sns.set_theme(style="whitegrid")

# Create the line chart
plt.figure(figsize=(12, 7))
sns.lineplot(x='Term', y='Mean CEFR Total Score', data=plot_data, marker='o', color='blue', linewidth=2)

# Add titles and labels
plt.title('Mean Overall CEFR Performance Across Terms (Individual Student Growth)', fontsize=16)
plt.xlabel('Term', fontsize=12)
plt.ylabel('Mean CEFR Total Score', fontsize=12)

# Add value labels to points
for index, row in plot_data.iterrows():
    plt.text(row['Term'], row['Mean CEFR Total Score'], round(row['Mean CEFR Total Score'], 2), color='black', ha="center", va="bottom")

# Save the chart as a PNG file
chart_output_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\mean_cefr_individual_growth_line_chart.png"
plt.tight_layout()
plt.savefig(chart_output_path)

print(f"Line chart saved to: {chart_output_path}")
