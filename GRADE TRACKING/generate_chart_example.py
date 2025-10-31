import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

# Calculate OverallAvgCEFRTotal for each student
cefr_total_cols = [col for col in df.columns if 'CEFRTotal' in col]
df['OverallAvgCEFRTotal'] = df[cefr_total_cols].mean(axis=1)

# Calculate the mean OverallAvgCEFRTotal for each Year cohort
cohort_means = df.groupby('Year')['OverallAvgCEFRTotal'].mean().reset_index()

# Set up the plot style
sns.set_theme(style="whitegrid")

# Create the bar chart
plt.figure(figsize=(10, 6))
sns.barplot(x='Year', y='OverallAvgCEFRTotal', data=cohort_means, palette="viridis")

# Add titles and labels
plt.title('Mean Overall CEFR Performance by Cohort', fontsize=16)
plt.xlabel('Cohort Year', fontsize=12)
plt.ylabel('Mean Overall CEFR Score', fontsize=12)
plt.xticks(rotation=45) # Rotate x-axis labels for better readability

# Add value labels on top of the bars
for index, row in cohort_means.iterrows():
    plt.text(index, row['OverallAvgCEFRTotal'], round(row['OverallAvgCEFRTotal'], 2), color='black', ha="center", va="bottom")

# Save the chart as a PNG file
chart_output_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\mean_cefr_by_cohort_bar_chart.png"
plt.tight_layout() # Adjust layout to prevent labels from overlapping
plt.savefig(chart_output_path)

print(f"Bar chart saved to: {chart_output_path}")
