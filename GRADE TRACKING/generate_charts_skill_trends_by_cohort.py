import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load the data
file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

# Define skill columns and terms
skill_term_cols = {
    'Listening': ['CEFRListeningY1T1', 'CEFRListeningY1T2', 'CEFRListeningY2T1', 'CEFRListeningY2T2', 'CEFRListeningY3T1', 'CEFRListeningY3T2'],
    'Speaking': ['CEFRSpeakingY1T1', 'CEFRSpeakingY1T2', 'CEFRSpeakingY2T1', 'CEFRSpeakingY2T2', 'CEFRSpeakingY3T1', 'CEFRSpeakingY3T2'],
    'Reading': ['CEFRReadingY1T1', 'CEFRReadingY1T2', 'CEFRReadingY2T1', 'CEFRReadingY2T2', 'CEFRReadingY3T1', 'CEFRReadingY3T2'],
    'Writing': ['CEFRWritingY1T1', 'CEFRWritingY1T2', 'CEFRWritingY2T1', 'CEFRWritingY2T2', 'CEFRWritingY3T1', 'CEFRWritingY3T2']
}
terms_labels = ['Y1T1', 'Y1T2', 'Y2T1', 'Y2T2', 'Y3T1', 'Y3T2']

# Set up the plot style
sns.set_theme(style="whitegrid")

for skill, cols in skill_term_cols.items():
    # Prepare data for plotting: melt the DataFrame to long format
    # Select only the relevant columns (ID, Year, and current skill's term columns)
    df_skill_plot = df[['ID', 'Year'] + cols].copy()
    df_skill_plot_melted = df_skill_plot.melt(id_vars=['ID', 'Year'], var_name='Term', value_name='Score')

    # Map the full column names to shorter term labels for better x-axis readability
    term_mapping = {full_col: short_label for full_col, short_label in zip(cols, terms_labels)}
    df_skill_plot_melted['Term'] = df_skill_plot_melted['Term'].map(term_mapping)

    # Calculate mean scores for each term and year
    mean_scores_by_cohort_term = df_skill_plot_melted.groupby(['Year', 'Term'])['Score'].mean().reset_index()

    # Ensure terms are ordered correctly for plotting
    mean_scores_by_cohort_term['Term'] = pd.Categorical(mean_scores_by_cohort_term['Term'], categories=terms_labels, ordered=True)
    mean_scores_by_cohort_term = mean_scores_by_cohort_term.sort_values(by=['Year', 'Term'])

    plt.figure(figsize=(12, 7))
    sns.lineplot(x='Term', y='Score', hue='Year', data=mean_scores_by_cohort_term, marker='o', palette="tab10", linewidth=2)

    plt.title(f'Mean {skill} Performance Across Terms by Cohort', fontsize=16)
    plt.xlabel('Term', fontsize=12)
    plt.ylabel(f'Mean {skill} Score', fontsize=12)
    plt.legend(title='Cohort Year')
    plt.grid(True)

    # Save the chart as a PNG file
    chart_output_path = f"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\mean_{skill.lower()}_trends_by_cohort_line_chart.png"
    plt.tight_layout()
    plt.savefig(chart_output_path)

    print(f"Line chart for {skill} saved to: {chart_output_path}")
