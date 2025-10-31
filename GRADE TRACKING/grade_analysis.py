import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
from scipy.stats import linregress

def analyze_grades(file_path):
    df = pd.read_csv(file_path)

    # Data Cleaning and Preparation
    df['cohort'] = df['Unnamed: 6'].astype(str).str.replace('.0', '', regex=False)
    df = df.dropna(subset=['cohort'])

    cefr_cols = ['CEFRTotalY1T1', 'CEFRTotalY1T2', 'CEFRTotalY2T1', 'CEFRTotalY2T2', 'CEFRTotalY3T1', 'CEFRTotalY3T2']
    for col in cefr_cols:
        df[col] = pd.to_numeric(df[col], errors='coerce')

    # Research Question 1
    success_cols = ['CEFRTotalY1T2', 'CEFRTotalY2T2', 'CEFRTotalY3T2']
    cohort_success = df.groupby('cohort')[success_cols].mean()
    cohort_success['Average Cambridge Score'] = cohort_success.mean(axis=1)
    most_successful_cohort = cohort_success['Average Cambridge Score'].idxmax()

    # Research Question 2
    improvement_df = df.groupby('cohort')[['CEFRTotalY1T1', 'CEFRTotalY3T2']].mean()
    improvement_df['Improvement'] = improvement_df['CEFRTotalY3T2'] - improvement_df['CEFRTotalY1T1']
    greatest_improvement_cohort = improvement_df['Improvement'].idxmax()

    # Research Question 3
    linearity_results = {}
    for cohort, group in df.groupby('cohort'):
        time_points = np.array([1, 2, 3, 4, 5, 6])
        avg_scores = group[cefr_cols].mean().values
        
        valid_indices = ~np.isnan(avg_scores)
        if np.sum(valid_indices) > 1:
            slope, intercept, r_value, p_value, std_err = linregress(time_points[valid_indices], avg_scores[valid_indices])
            linearity_results[cohort] = {'r_squared': r_value**2, 'slope': slope, 'intercept': intercept, 'time_points': time_points[valid_indices], 'avg_scores': avg_scores[valid_indices]}

    # Fluctuation Analysis
    fluctuation_std = df.groupby('cohort')[cefr_cols].std()
    
    fluctuation_change_df = pd.DataFrame()
    for i in range(len(cefr_cols) - 1):
        col1 = cefr_cols[i]
        col2 = cefr_cols[i+1]
        change_col_name = f"{col1.replace('CEFRTotal', '')}_to_{col2.replace('CEFRTotal', '')}"
        fluctuation_change_df[change_col_name] = df.groupby('cohort')[col2].mean() - df.groupby('cohort')[col1].mean()

    # Generate Report
    with open("statistical_report_extended.md", "w") as f:
        f.write("# Statistical Report: Student Grade Analysis (Extended)\n\n")
        f.write("## 1. Linearity of Grade Improvement\n\n")
        f.write("Linearity in this context refers to how well the improvement in grades over time can be represented by a straight line. A high R-squared value (close to 1) indicates a strong linear relationship, meaning the improvement is consistent and predictable. A low R-squared value suggests that the improvement is not linear and has more fluctuations.\n\n")
        f.write("Based on the analysis, the R-squared values for each cohort are:\n\n")
        for cohort, data in linearity_results.items():
            f.write(f"- **{cohort}**: R-squared = {data['r_squared']:.4f}\n")
        f.write("\n![Linearity of Improvement](linearity.png)\n")
        f.write("\n## 2. Grade Fluctuation Analysis\n\n")
        f.write("This section analyzes the fluctuation of grades between assessment periods. The standard deviation shows the spread of scores within a cohort at each assessment point, while the average change reflects the mean increase or decrease in scores between consecutive periods.\n\n")
        f.write("### Standard Deviation of Scores\n\n")
        f.write(fluctuation_std.to_markdown())
        f.write("\n\n### Average Change in Scores Between Periods\n\n")
        f.write(fluctuation_change_df.to_markdown())
        f.write("\n\n### Interpretation and Connection to Research\n\n")
        f.write("""Standardized tests like the Cambridge exams are designed to have high test-retest reliability, meaning a student's score should be relatively stable over short periods. Research indicates that reliability coefficients for these exams are typically above 0.90, which is considered very high.\n\nHowever, some fluctuation in scores is expected due to factors like:\n\n- **Individual student variation:** Motivation, health, and emotional state can affect performance.\n- **Instructional effectiveness:** The quality of teaching and the curriculum can lead to real changes in knowledge and skills.\n- **Measurement error:** No test is perfectly reliable, and some score variation is always expected.\n\nThe analysis of grade fluctuations in this dataset can be viewed in light of this research. The observed standard deviations and average changes can help identify cohorts with more or less stable performance, which could be a starting point for further investigation into the factors driving these fluctuations.\n""")

    # Generate Plots (from previous analysis)

if __name__ == "__main__":
    analyze_grades('2021-CURRENT BELL STUDENT PROGRESS TRACKER - NEW DATABASE.csv')
