import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

# Calculate average skill scores per student across all terms
skill_cols = {
    'Listening': [col for col in df.columns if 'CEFRListening' in col],
    'Speaking': [col for col in df.columns if 'CEFRSpeaking' in col],
    'Reading': [col for col in df.columns if 'CEFRReading' in col],
    'Writing': [col for col in df.columns if 'CEFRWriting' in col]
}

for skill, cols in skill_cols.items():
    df[f'Avg{skill}'] = df[cols].mean(axis=1)

# Calculate overall average score for each skill across all students and all terms
overall_skill_averages = {skill: df[f'Avg{skill}'].mean() for skill in skill_cols.keys()}

# Create a DataFrame for plotting
plot_data = pd.DataFrame(list(overall_skill_averages.items()), columns=['Skill', 'Mean Score'])

# Sort for better visualization (strongest to weakest)
plot_data = plot_data.sort_values(by='Mean Score', ascending=False)

# Set up the plot style
sns.set_theme(style="whitegrid")

# Create the bar chart
plt.figure(figsize=(10, 6))
sns.barplot(x='Skill', y='Mean Score', data=plot_data, palette="coolwarm")

# Add titles and labels
plt.title('Overall Average CEFR Score by Skill (Across All Students and Terms)', fontsize=16)
plt.xlabel('Skill', fontsize=12)
plt.ylabel('Mean CEFR Score', fontsize=12)

# Add value labels on top of the bars
for index, row in plot_data.iterrows():
    plt.text(index, row['Mean Score'], round(row['Mean Score'], 2), color='black', ha="center", va="bottom")

# Save the chart as a PNG file
chart_output_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\overall_skill_strengths_bar_chart.png"
plt.tight_layout()
plt.savefig(chart_output_path)

print(f"Bar chart saved to: {chart_output_path}")
