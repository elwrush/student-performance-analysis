import pandas as pd
from scipy import stats
from statsmodels.stats.multicomp import pairwise_tukeyhsd

file_path = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\extracted_cambridge_data.csv"
df = pd.read_csv(file_path)

# --- Hypothesis 1: Improvement over an Academic Year ---
print("\n--- Testing Hypothesis 1: Improvement over an Academic Year ---")

# Comparison 1: Year 1 Term 1 vs Year 1 Term 2
print("\nComparing CEFRTotalY1T1 vs CEFRTotalY1T2 (Year 1 Improvement):")
df_y1_improvement = df[['ID', 'CEFRTotalY1T1', 'CEFRTotalY1T2']].copy()
df_y1_improvement.dropna(inplace=True)

print(f"Number of students for comparison (Y1T1 vs Y1T2): {len(df_y1_improvement)}")

if len(df_y1_improvement) > 1:
    t_statistic, p_value = stats.ttest_rel(df_y1_improvement['CEFRTotalY1T2'], df_y1_improvement['CEFRTotalY1T1'], alternative='greater')

    print(f"T-statistic: {t_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant improvement in performance from Y1T1 to Y1T2.")
    else:
        print("Conclusion: There is no statistically significant improvement in performance from Y1T1 to Y1T2.")

    mean_diff = df_y1_improvement['CEFRTotalY1T2'].mean() - df_y1_improvement['CEFRTotalY1T1'].mean()
    print(f"Mean difference (CEFRTotalY1T2 - CEFRTotalY1T1): {mean_diff:.3f}")
else:
    print("Not enough data to perform a paired t-test for Y1T1 vs Y1T2.")

# Comparison 2: Year 2 Term 1 vs Year 2 Term 2
print("\nComparing CEFRTotalY2T1 vs CEFRTotalY2T2 (Year 2 Improvement):")
df_y2_improvement = df[['ID', 'CEFRTotalY2T1', 'CEFRTotalY2T2']].copy()
df_y2_improvement.dropna(inplace=True)

print(f"Number of students for comparison (Y2T1 vs Y2T2): {len(df_y2_improvement)}")

if len(df_y2_improvement) > 1:
    t_statistic, p_value = stats.ttest_rel(df_y2_improvement['CEFRTotalY2T2'], df_y2_improvement['CEFRTotalY2T1'], alternative='greater')

    print(f"T-statistic: {t_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant improvement in performance from Y2T1 to Y2T2.")
    else:
        print("Conclusion: There is no statistically significant improvement in performance from Y2T1 to Y2T2.")

    mean_diff = df_y2_improvement['CEFRTotalY2T2'].mean() - df_y2_improvement['CEFRTotalY2T1'].mean()
    print(f"Mean difference (CEFRTotalY2T2 - CEFRTotalY2T1): {mean_diff:.3f}")
else:
    print("Not enough data to perform a paired t-test for Y2T1 vs Y2T2.")

# Comparison 3: Year 3 Term 1 vs Year 3 Term 2
print("\nComparing CEFRTotalY3T1 vs CEFRTotalY3T2 (Year 3 Improvement):")
df_y3_improvement = df[['ID', 'CEFRTotalY3T1', 'CEFRTotalY3T2']].copy()
df_y3_improvement.dropna(inplace=True)

print(f"Number of students for comparison (Y3T1 vs Y3T2): {len(df_y3_improvement)}")

if len(df_y3_improvement) > 1:
    t_statistic, p_value = stats.ttest_rel(df_y3_improvement['CEFRTotalY3T2'], df_y3_improvement['CEFRTotalY3T1'], alternative='greater')

    print(f"T-statistic: {t_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant improvement in performance from Y3T1 to Y3T2.")
    else:
        print("Conclusion: There is no statistically significant improvement in performance from Y3T1 to Y3T2.")

    mean_diff = df_y3_improvement['CEFRTotalY3T2'].mean() - df_y3_improvement['CEFRTotalY3T1'].mean()
    print(f"Mean difference (CEFRTotalY3T2 - CEFRTotalY3T1): {mean_diff:.3f}")
else:
    print("Not enough data to perform a paired t-test for Y3T1 vs Y3T2.")

# --- Hypothesis 2: Skill-Specific Improvement (Year 1: Listening vs Writing) ---
print("\n--- Testing Hypothesis 2: Skill-Specific Improvement (Year 1: Listening vs Writing) ---")

df_skill_improvement = df[['ID', 'CEFRListeningY1T1', 'CEFRListeningY1T2', 'CEFRWritingY1T1', 'CEFRWritingY1T2']].copy()
df_skill_improvement.dropna(inplace=True)

print(f"Number of students for skill comparison (Y1 Listening vs Writing): {len(df_skill_improvement)}")

if len(df_skill_improvement) > 1:
    df_skill_improvement['Listening_Improvement_Y1'] = df_skill_improvement['CEFRListeningY1T2'] - df_skill_improvement['CEFRListeningY1T1']
    df_skill_improvement['Writing_Improvement_Y1'] = df_skill_improvement['CEFRWritingY1T2'] - df_skill_improvement['CEFRWritingY1T1']

    # Perform paired t-test on the improvement scores
    # We are testing if the mean Listening_Improvement is different from Writing_Improvement
    t_statistic, p_value = stats.ttest_rel(df_skill_improvement['Listening_Improvement_Y1'], df_skill_improvement['Writing_Improvement_Y1'])

    print(f"T-statistic: {t_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant difference in improvement between Listening and Writing skills in Year 1.")
    else:
        print("Conclusion: There is no statistically significant difference in improvement between Listening and Writing skills in Year 1.")

    mean_diff_listening = df_skill_improvement['Listening_Improvement_Y1'].mean()
    mean_diff_writing = df_skill_improvement['Writing_Improvement_Y1'].mean()
    print(f"Mean Listening Improvement (Y1): {mean_diff_listening:.3f}")
    print(f"Mean Writing Improvement (Y1): {mean_diff_writing:.3f}")
else:
    print("Not enough data to perform skill-specific improvement comparison.")

# --- Hypothesis 3: Consistency of Performance (Year 1: Reading vs Speaking) ---
print("\n--- Testing Hypothesis 3: Consistency of Performance (Year 1: Reading vs Speaking) ---")

df_consistency = df[['ID', 'CEFRReadingY1T1', 'CEFRSpeakingY1T1']].copy()
df_consistency.dropna(inplace=True)

print(f"Number of students for consistency comparison (Y1 Reading vs Speaking): {len(df_consistency)}")

if len(df_consistency) > 1:
    correlation = df_consistency['CEFRReadingY1T1'].corr(df_consistency['CEFRSpeakingY1T1'])

    print(f"Pearson Correlation (CEFRReadingY1T1 vs CEFRSpeakingY1T1): {correlation:.3f}")

    if abs(correlation) > 0.5:
        print("Conclusion: There is a strong positive correlation between Reading and Speaking performance in Year 1.")
    elif abs(correlation) > 0.2:
        print("Conclusion: There is a moderate positive correlation between Reading and Speaking performance in Year 1.")
    else:
        print("Conclusion: There is a weak or no correlation between Reading and Speaking performance in Year 1.")
else:
    print("Not enough data to perform consistency comparison.")

# --- Hypothesis 4: Impact of Year on Performance ---
print("\n--- Testing Hypothesis 4: Impact of Year on Performance ---")

# Calculate average total score per student per year
df['AvgCEFRTotal_Y1'] = df[['CEFRTotalY1T1', 'CEFRTotalY1T2']].mean(axis=1)
df['AvgCEFRTotal_Y2'] = df[['CEFRTotalY2T1', 'CEFRTotalY2T2']].mean(axis=1)
df['AvgCEFRTotal_Y3'] = df[['CEFRTotalY3T1', 'CEFRTotalY3T2']].mean(axis=1)

# Prepare data for ANOVA
df_anova = df[['ID', 'AvgCEFRTotal_Y1', 'AvgCEFRTotal_Y2', 'AvgCEFRTotal_Y3']].copy()
df_anova.dropna(inplace=True)

print(f"Number of students for ANOVA comparison (Avg CEFR Total across years): {len(df_anova)}")

if len(df_anova) > 1:
    # Perform one-way ANOVA
    f_statistic, p_value = stats.f_oneway(df_anova['AvgCEFRTotal_Y1'],
                                          df_anova['AvgCEFRTotal_Y2'],
                                          df_anova['AvgCEFRTotal_Y3'])

    print(f"F-statistic: {f_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant difference in average CEFR total performance across the academic years.")
    else:
        print("Conclusion: There is no statistically significant difference in average CEFR total performance across the academic years.")

    print(f"Mean AvgCEFRTotal_Y1: {df_anova['AvgCEFRTotal_Y1'].mean():.3f}")
    print(f"Mean AvgCEFRTotal_Y2: {df_anova['AvgCEFRTotal_Y2'].mean():.3f}")
    print(f"Mean AvgCEFRTotal_Y3: {df_anova['AvgCEFRTotal_Y3'].mean():.3f}")
else:
    print("Not enough data to perform ANOVA for impact of year on performance.")

# --- Hypothesis 5: Predictive Power of Early Scores (CEFRTotalY1T1 vs CEFRTotalY3T2) ---
print("\n--- Testing Hypothesis 5: Predictive Power of Early Scores (CEFRTotalY1T1 vs CEFRTotalY3T2) ---")

df_predictive = df[['ID', 'CEFRTotalY1T1', 'CEFRTotalY3T2']].copy()
df_predictive.dropna(inplace=True)

print(f"Number of students for predictive power comparison: {len(df_predictive)}")

if len(df_predictive) > 1:
    slope, intercept, r_value, p_value, std_err = stats.linregress(df_predictive['CEFRTotalY1T1'], df_predictive['CEFRTotalY3T2'])

    print(f"R-squared: {r_value**2:.3f}")
    print(f"P-value (for slope): {p_value:.3f}")
    print(f"Slope: {slope:.3f}")
    print(f"Intercept: {intercept:.3f}")

    if p_value < 0.05:
        print("Conclusion: Early CEFR scores (Y1T1) are a statistically significant predictor of later performance (Y3T2).")
    else:
        print("Conclusion: Early CEFR scores (Y1T1) are not a statistically significant predictor of later performance (Y3T2).")
else:
    print("Not enough data to perform predictive power comparison.")

# --- Hypothesis 6: Reading as a Fundamental Skill (Correlations with other skills in Y1T1) ---
print("\n--- Testing Hypothesis 6: Reading as a Fundamental Skill (Y1T1) ---")

df_reading_fundamental = df[['ID', 'CEFRReadingY1T1', 'CEFRListeningY1T1', 'CEFRSpeakingY1T1', 'CEFRWritingY1T1']].copy()
df_reading_fundamental.dropna(inplace=True)

print(f"Number of students for reading fundamental skill comparison: {len(df_reading_fundamental)}")

if len(df_reading_fundamental) > 1:
    corr_listening = df_reading_fundamental['CEFRReadingY1T1'].corr(df_reading_fundamental['CEFRListeningY1T1'])
    corr_speaking = df_reading_fundamental['CEFRReadingY1T1'].corr(df_reading_fundamental['CEFRSpeakingY1T1'])
    corr_writing = df_reading_fundamental['CEFRReadingY1T1'].corr(df_reading_fundamental['CEFRWritingY1T1'])

    print(f"Pearson Correlation (CEFRReadingY1T1 vs CEFRListeningY1T1): {corr_listening:.3f}")
    print(f"Pearson Correlation (CEFRReadingY1T1 vs CEFRSpeakingY1T1): {corr_speaking:.3f}")
    print(f"Pearson Correlation (CEFRReadingY1T1 vs CEFRWritingY1T1): {corr_writing:.3f}")

    # Define a threshold for strong correlation (e.g., > 0.5)
    strong_correlations = 0
    if abs(corr_listening) > 0.5: strong_correlations += 1
    if abs(corr_speaking) > 0.5: strong_correlations += 1
    if abs(corr_writing) > 0.5: strong_correlations += 1

    if strong_correlations >= 2: # At least two strong correlations to support the hypothesis
        print("Conclusion: Reading performance shows strong positive correlations with other skills, supporting its role as a fundamental skill.")
    else:
        print("Conclusion: Reading performance does not show consistently strong positive correlations with other skills to strongly support its role as a fundamental skill.")
else:
    print("Not enough data to perform reading fundamental skill comparison.")

# --- Observation: Score Fluctuations and Linear Progression ---
print("\n--- Analyzing Score Fluctuations and Linear Progression ---")

# Calculate mean total CEFR scores for each term
mean_y1t1 = df['CEFRTotalY1T1'].mean()
mean_y1t2 = df['CEFRTotalY1T2'].mean()
mean_y2t1 = df['CEFRTotalY2T1'].mean()
mean_y2t2 = df['CEFRTotalY2T2'].mean()
mean_y3t1 = df['CEFRTotalY3T1'].mean()
mean_y3t2 = df['CEFRTotalY3T2'].mean()

print(f"Mean CEFRTotalY1T1: {mean_y1t1:.3f}")
print(f"Mean CEFRTotalY1T2: {mean_y1t2:.3f}")
print(f"Mean CEFRTotalY2T1: {mean_y2t1:.3f}")
print(f"Mean CEFRTotalY2T2: {mean_y2t2:.3f}")
print(f"Mean CEFRTotalY3T1: {mean_y3t1:.3f}")
print(f"Mean CEFRTotalY3T2: {mean_y3t2:.3f}")

print("\nTo visualize this, you would plot these mean scores chronologically:")
print("Terms: Y1T1, Y1T2, Y2T1, Y2T2, Y3T1, Y3T2")
print("Scores: ", [f"{mean_y1t1:.3f}", f"{mean_y1t2:.3f}", f"{mean_y2t1:.3f}", f"{mean_y2t2:.3f}", f"{mean_y3t1:.3f}", f"{mean_y3t2:.3f}"])

# --- Hypothesis 7: Pandemic Impact on Performance ---
print("\n--- Testing Hypothesis 7: Pandemic Impact on Performance ---")

# Calculate overall average CEFR score per student across all available terms
# Create a list of all CEFRTotal columns
cefr_total_cols = [col for col in df.columns if 'CEFRTotal' in col]
df['OverallAvgCEFRTotal'] = df[cefr_total_cols].mean(axis=1)

# Define Affected and Less Affected Cohorts based on the 'Year' column
# Highly Affected: Year 2021 (entered March 2019), 2022 (entered March 2020), 2023 (entered March 2021)
# Less Affected: Year 2024 (entered March 2022), 2025 (entered March 2023)

affected_cohorts = [2021, 2022, 2023]
less_affected_cohorts = [2024, 2025]

df_pandemic = df[['ID', 'Year', 'OverallAvgCEFRTotal']].copy()
df_pandemic.dropna(inplace=True)

affected_group = df_pandemic[df_pandemic['Year'].isin(affected_cohorts)]['OverallAvgCEFRTotal']
less_affected_group = df_pandemic[df_pandemic['Year'].isin(less_affected_cohorts)]['OverallAvgCEFRTotal']

print(f"Number of students in Affected Group: {len(affected_group)}")
print(f"Number of students in Less Affected Group: {len(less_affected_group)}")

if len(affected_group) > 1 and len(less_affected_group) > 1:
    # Perform independent samples t-test
    # We hypothesize that the affected group has lower scores, so alternative='less'
    t_statistic, p_value = stats.ttest_ind(affected_group, less_affected_group, alternative='less')

    print(f"T-statistic: {t_statistic:.3f}")
    print(f"P-value: {p_value:.3f}")

    if p_value < 0.05:
        print("Conclusion: There is a statistically significant lower overall CEFR performance in cohorts more affected by the pandemic.")
    else:
        print("Conclusion: There is no statistically significant lower overall CEFR performance in cohorts more affected by the pandemic.")

    print(f"Mean OverallAvgCEFRTotal for Affected Group: {affected_group.mean():.3f}")
    print(f"Mean OverallAvgCEFRTotal for Less Affected Group: {less_affected_group.mean():.3f}")
else:
    print("Not enough data in one or both groups to perform independent samples t-test.")

# --- Hypothesis 8: Continual Decline in Performance Since Pandemic ---
print("\n--- Testing Hypothesis 8: Continual Decline in Performance Since Pandemic ---")

print("Based on previous analyses:")
print("  - Hypothesis 4 (Impact of Year on Performance) showed a statistically significant *increase* in average CEFR total performance across academic years (Y1: 122.294, Y2: 127.125, Y3: 134.186).")
print("  - The analysis of Score Fluctuations and Linear Progression also indicated an overall upward trend in mean scores over time.")
print("  - Hypothesis 7 (Pandemic Impact on Performance) found no statistically significant *lower* performance in cohorts more affected by the pandemic; in fact, the mean was slightly higher for the 'affected' group.")
print("\nConclusion: The data from this specific program does not support the hypothesis of a continual decline in student performance since the pandemic. Instead, it shows an overall improvement in average CEFR total performance across academic years.")

# --- Headline Statistics for Each Year Cohort (OverallAvgCEFRTotal) ---
print("\n--- Headline Statistics for Each Year Cohort (OverallAvgCEFRTotal) ---")

# Ensure OverallAvgCEFRTotal is calculated
cefr_total_cols = [col for col in df.columns if 'CEFRTotal' in col]
df['OverallAvgCEFRTotal'] = df[cefr_total_cols].mean(axis=1)

# Group by Year and describe OverallAvgCEFRTotal
cohort_stats = df.groupby('Year')['OverallAvgCEFRTotal'].describe()

print(cohort_stats.to_string())

print("\nInterpretations:")
print("  - The 'count' row shows the number of students in each cohort for whom an overall average CEFR score could be calculated.")
print("  - The 'mean' row indicates the average overall CEFR performance for each cohort. We can observe a general increasing trend in mean scores across cohorts, suggesting overall improvement over time.")
print("  - The 'std' row represents the standard deviation, indicating the spread or variability of scores within each cohort. A higher standard deviation means more diverse performance levels within that cohort.")
print("  - The 'min' and 'max' rows show the lowest and highest overall average CEFR scores within each cohort, respectively.")
print("  - The 25%, 50% (median), and 75% percentiles provide insights into the distribution of scores within each cohort.")
print("\nOverall, these statistics provide a snapshot of each cohort's performance, highlighting trends in average scores and variability.")

# --- Statistical Significance of Cohort Mean Differences (ANOVA) ---
print("\n--- Testing Statistical Significance of Cohort Mean Differences (ANOVA) ---")

# Prepare data for ANOVA
# Filter out rows where OverallAvgCEFRTotal is NaN (students with no valid CEFRTotal scores)
df_anova_cohort = df[['Year', 'OverallAvgCEFRTotal']].dropna().copy()

# Get the OverallAvgCEFRTotal for each year group
year_groups = [df_anova_cohort['OverallAvgCEFRTotal'][df_anova_cohort['Year'] == year].values for year in df_anova_cohort['Year'].unique()]

# Perform one-way ANOVA
f_statistic, p_value = stats.f_oneway(*year_groups)

print(f"F-statistic: {f_statistic:.3f}")
print(f"P-value: {p_value:.3f}")

if p_value < 0.05:
    print("Conclusion: There is a statistically significant difference in the mean overall CEFR performance across the different year cohorts.")
    print("Further post-hoc tests (e.g., Tukey's HSD) would be needed to determine which specific cohort means differ significantly from each other.")
else:
    print("Conclusion: There is no statistically significant difference in the mean overall CEFR performance across the different year cohorts.")

# --- Post-hoc Test (Tukey's HSD) for Cohort Mean Differences ---
print("\n--- Post-hoc Test (Tukey's HSD) for Cohort Mean Differences ---")

# Ensure OverallAvgCEFRTotal is calculated and Year is treated as a categorical variable for Tukey HSD
df_tukey = df[['Year', 'OverallAvgCEFRTotal']].dropna().copy()
df_tukey['Year'] = df_tukey['Year'].astype(str) # Convert Year to string for categorical grouping

# Perform Tukey's HSD post-hoc test
tukey_results = pairwise_tukeyhsd(endog=df_tukey['OverallAvgCEFRTotal'], groups=df_tukey['Year'], alpha=0.05)

print(tukey_results)

print("\nInterpretations of Tukey's HSD results:")
print("  - Each row represents a pairwise comparison between two year cohorts.")
print("  - 'meandiff' is the difference between the means of the two groups.")
print("  - 'p-adj' is the adjusted p-value. If p-adj < 0.05, the difference between the two cohort means is statistically significant.")
print("  - 'lower' and 'upper' are the bounds of the 95% confidence interval for the mean difference.")
print("  - 'reject' indicates whether the null hypothesis (no difference between means) is rejected for that pair.")
print("\nThis table helps pinpoint exactly which year cohorts have significantly different overall average CEFR performances.")

# --- Part 1: Trends for individual skills over the cohorts and their significance ---
print("\n--- Analyzing Trends for Individual Skills Over Cohorts ---")

# 1. Calculate average skill scores per student
skill_cols = {
    'Listening': [col for col in df.columns if 'CEFRListening' in col],
    'Speaking': [col for col in df.columns if 'CEFRSpeaking' in col],
    'Reading': [col for col in df.columns if 'CEFRReading' in col],
    'Writing': [col for col in df.columns if 'CEFRWriting' in col]
}

for skill, cols in skill_cols.items():
    df[f'Avg{skill}'] = df[cols].mean(axis=1)

# 2. Group by Year and calculate mean for each AvgSkill
cohort_skill_means = df.groupby('Year')[[f'Avg{skill}' for skill in skill_cols.keys()]].mean()
print("\nMean Average Skill Scores per Cohort:")
print(cohort_skill_means.to_string())

print("\nVisual Interpretation of Trends:")
print("  - To visualize these trends, you would plot the mean average score for each skill across the different years. This would show how each skill's performance changes from cohort to cohort.")
print("  - For example, a line plot with 'Year' on the x-axis and 'Mean AvgSkill' on the y-axis, with separate lines for each skill, would be insightful.")

# 3. Perform ANOVA for each skill across cohorts
print("\n--- ANOVA for Each Skill Across Cohorts ---")

for skill in skill_cols.keys():
    print(f"\nANOVA for Avg{skill} across Cohorts:")
    df_skill_anova = df[['Year', f'Avg{skill}']].dropna().copy()
    
    # Get the AvgSkill for each year group
    skill_year_groups = [df_skill_anova[f'Avg{skill}'][df_skill_anova['Year'] == year].values for year in df_skill_anova['Year'].unique()]
    
    if len(skill_year_groups) > 1 and all(len(g) > 0 for g in skill_year_groups):
        f_statistic, p_value = stats.f_oneway(*skill_year_groups)

        print(f"F-statistic: {f_statistic:.3f}")
        print(f"P-value: {p_value:.3f}")

        if p_value < 0.05:
            print(f"Conclusion: There is a statistically significant difference in the mean Avg{skill} performance across the different year cohorts.")
            print("  (Post-hoc tests would be needed to identify specific cohort differences for this skill.)")
        else:
            print(f"Conclusion: There is no statistically significant difference in the mean Avg{skill} performance across the different year cohorts.")
    else:
        print(f"Not enough data to perform ANOVA for Avg{skill} across cohorts.")

# --- Part 2: Identify strong and weak skill areas overall ---
print("\n--- Identifying Overall Strong and Weak Skill Areas ---")

# Calculate overall average score for each skill across all students and all terms
overall_skill_averages = {skill: df[f'Avg{skill}'].mean() for skill in skill_cols.keys()}

print("\nOverall Average Score for Each Skill (Across All Students and Terms):")
for skill, avg_score in overall_skill_averages.items():
    print(f"  Avg{skill}: {avg_score:.3f}")

# Sort skills by average score to identify strong/weak areas
sorted_skills = sorted(overall_skill_averages.items(), key=lambda item: item[1], reverse=True)

print("\nInterpretation of Overall Skill Strengths and Weaknesses:")
print("  - By comparing these overall average scores, we can identify which skills generally show higher performance (strong areas) and which show lower performance (areas needing attention).")
print("  - Strongest Skill: ", sorted_skills[0][0], f"(Avg: {sorted_skills[0][1]:.3f})")
print("  - Weakest Skill: ", sorted_skills[-1][0], f"(Avg: {sorted_skills[-1][1]:.3f})")

# --- Post-hoc Tests (Tukey's HSD) for Individual Skills Across Cohorts ---
print("\n--- Post-hoc Tests (Tukey's HSD) for Individual Skills Across Cohorts ---")

for skill in skill_cols.keys():
    print(f"\n--- Tukey's HSD for Avg{skill} Across Cohorts ---")
    df_tukey_skill = df[['Year', f'Avg{skill}']].dropna().copy()
    df_tukey_skill['Year'] = df_tukey_skill['Year'].astype(str)

    if len(df_tukey_skill['Year'].unique()) > 1 and len(df_tukey_skill) > 1:
        tukey_results_skill = pairwise_tukeyhsd(endog=df_tukey_skill[f'Avg{skill}'], groups=df_tukey_skill['Year'], alpha=0.05)
        print(tukey_results_skill)
    else:
        print(f"Not enough data to perform Tukey's HSD for Avg{skill} across cohorts.")

# --- Thorough Analysis of Trends Across Intake Periods for All Skills (Term-by-Term Comparison) ---
print("\n--- Thorough Analysis of Trends Across Intake Periods for All Skills (Term-by-Term Comparison) ---")

skill_term_cols = {
    'Listening': ['CEFRListeningY1T1', 'CEFRListeningY1T2', 'CEFRListeningY2T1', 'CEFRListeningY2T2', 'CEFRListeningY3T1', 'CEFRListeningY3T2'],
    'Speaking': ['CEFRSpeakingY1T1', 'CEFRSpeakingY1T2', 'CEFRSpeakingY2T1', 'CEFRSpeakingY2T2', 'CEFRSpeakingY3T1', 'CEFRSpeakingY3T2'],
    'Reading': ['CEFRReadingY1T1', 'CEFRReadingY1T2', 'CEFRReadingY2T1', 'CEFRReadingY2T2', 'CEFRReadingY3T1', 'CEFRReadingY3T2'],
    'Writing': ['CEFRWritingY1T1', 'CEFRWritingY1T2', 'CEFRWritingY2T1', 'CEFRWritingY2T2', 'CEFRWritingY3T1', 'CEFRWritingY3T2']
}

terms_labels = ['Y1T1', 'Y1T2', 'Y2T1', 'Y2T2', 'Y3T1', 'Y3T2']

for skill, cols in skill_term_cols.items():
    print(f"\n--- Analysis for {skill} Skill Across Cohorts for Each Term ---")
    for term_col, term_label in zip(cols, terms_labels):
        print(f"\n  Term: {term_label} ({skill})")
        df_term_cohort = df[['Year', term_col]].dropna().copy()

        if len(df_term_cohort['Year'].unique()) > 1 and len(df_term_cohort) > 1:
            # Get the skill scores for each year group for this specific term
            term_year_groups = [df_term_cohort[term_col][df_term_cohort['Year'] == year].values for year in df_term_cohort['Year'].unique()]
            
            # Perform one-way ANOVA
            f_statistic, p_value = stats.f_oneway(*term_year_groups)

            print(f"    ANOVA F-statistic: {f_statistic:.3f}")
            print(f"    ANOVA P-value: {p_value:.3f}")

            if p_value < 0.05:
                print(f"    Conclusion: Statistically significant difference in {skill} performance across cohorts for {term_label}.")
                # Perform Tukey's HSD if ANOVA is significant
                df_tukey_term_skill = df_term_cohort.copy()
                df_tukey_term_skill['Year'] = df_tukey_term_skill['Year'].astype(str)
                tukey_results_term_skill = pairwise_tukeyhsd(endog=df_tukey_term_skill[term_col], groups=df_tukey_term_skill['Year'], alpha=0.05)
                print("\n    Tukey's HSD Results:")
                print(tukey_results_term_skill)
            else:
                print(f"    Conclusion: No statistically significant difference in {skill} performance across cohorts for {term_label}.")
        else:
            print(f"    Not enough data to perform ANOVA for {skill} in {term_label} across cohorts.")