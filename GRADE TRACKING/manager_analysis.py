
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import ttest_1samp

def analyze_manager_hypotheses(file_path):
    df = pd.read_csv(file_path)

    # Data Cleaning and Preparation
    df['cohort'] = df['Unnamed: 6'].astype(str).str.replace('.0', '', regex=False)
    df = df[df['cohort'].isin(['2021', '2022', '2023', '2024', '2025'])]

    cefr_cols = ['CEFRTotalY1T1', 'CEFRTotalY1T2', 'CEFRTotalY2T1', 'CEFRTotalY2T2', 'CEFRTotalY3T1', 'CEFRTotalY3T2']
    for col in cefr_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Hypothesis 1: Score drop at the start of a new academic year
    df['drop_y2'] = df['CEFRTotalY2T1'] - df['CEFRTotalY1T2']
    df['drop_y3'] = df['CEFRTotalY3T1'] - df['CEFRTotalY2T2']

    avg_drops = df.groupby('cohort')[['drop_y2', 'drop_y3']].mean()

    ttest_y2 = {}
    ttest_y3 = {}
    for cohort in avg_drops.index:
        drop_y2_data = df[df['cohort'] == cohort]['drop_y2'].dropna()
        if not drop_y2_data.empty:
            ttest_y2[cohort] = ttest_1samp(drop_y2_data, 0)
        else:
            ttest_y2[cohort] = (np.nan, np.nan) # Assign NaN for statistic and pvalue if no data

        drop_y3_data = df[df['cohort'] == cohort]['drop_y3'].dropna()
        if not drop_y3_data.empty:
            ttest_y3[cohort] = ttest_1samp(drop_y3_data, 0)
        else:
            ttest_y3[cohort] = (np.nan, np.nan) # Assign NaN for statistic and pvalue if no data

    # Hypothesis 2: Poor improvement
    df['total_improvement'] = df['CEFRTotalY3T2'] - df['CEFRTotalY1T1']
    poor_improvement = df.groupby('cohort')[['total_improvement']].mean()

    # Generate Report
    with open("manager_report.md", "w") as f:
        f.write("# Manager's Hypothesis Analysis\n\n")
        f.write("## Hypothesis 1: Score drop at the start of a new academic year\n\n")
        f.write("This analysis tests the hypothesis that students' Cambridge scores tend to drop at the beginning of a new academic year.\n\n")
        f.write("### Average Score Change at the Start of a New Academic Year\n\n")
        f.write(avg_drops.to_markdown())
        f.write("\n\n![Score Drops](score_drops.png)\n\n")
        f.write("### Statistical Significance (t-test p-values)\n\n")
        f.write("| Cohort | p-value (Y1T2 to Y2T1) | p-value (Y2T2 to Y3T1) |\\n")
        f.write("|---|---|---|\\n")
        for cohort in avg_drops.index:
            f.write(f"| {cohort} | {ttest_y2[cohort].pvalue:.4f} | {ttest_y3[cohort].pvalue:.4f} |\n")

        f.write("\n## Hypothesis 2: Poor improvement over six data points\n\n")
        f.write("This analysis quantifies the overall improvement of students from Year 1, Term 1 to Year 3, Term 2.\n\n")
        f.write("### Average Total Improvement\n\n")
        f.write(poor_improvement.to_markdown())
        f.write("\n\n![Total Improvement](total_improvement.png)\n")

    # Generate Plots
    avg_drops.plot(kind='bar', figsize=(10, 6))
    plt.title('Average Score Change at the Start of a New Academic Year')
    plt.xlabel('Cohort')
    plt.ylabel('Average Score Change')
    plt.savefig('score_drops.png')
    plt.close()

    poor_improvement.plot(kind='bar', color='purple', figsize=(10, 6))
    plt.title('Average Total Improvement (Y1T1 to Y3T2)')
    plt.xlabel('Cohort')
    plt.ylabel('Average Improvement')
    plt.savefig('total_improvement.png')
    plt.close()

if __name__ == "__main__":
    analyze_manager_hypotheses('2021-CURRENT BELL STUDENT PROGRESS TRACKER - NEW DATABASE.csv')
