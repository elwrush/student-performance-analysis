import re

def extract_section(text, start_marker, end_marker=None):
    start_match = re.search(start_marker, text)
    if not start_match:
        return None
    start_index = start_match.end()

    if end_marker:
        end_match = re.search(end_marker, text[start_index:])
        if end_match:
            end_index = start_index + end_match.start()
            return text[start_index:end_index].strip()
        else:
            return text[start_index:].strip() # If end marker not found, take till end
    else:
        return text[start_index:].strip()


def parse_results_file(file_path):
    with open(file_path, 'r') as f:
        content = f.read()

    report_data = {}

    # --- Executive Summary / Headline Message (derived from overall conclusions) ---
    # This will be manually crafted based on the overall findings, but we can extract key conclusions

    # --- Overall Program Performance & Trends (Macro Insights) ---
    # 3.1 Individual Student Growth
    report_data['individual_growth_chart'] = 'mean_cefr_individual_growth_line_chart.png'
    report_data['individual_growth_conclusion_y1'] = extract_section(content, r"Comparing CEFRTotalY1T1 vs CEFRTotalY1T2 (Year 1 Improvement):\n.*?Conclusion: (.*?)\nMean difference", r"\nComparing CEFRTotalY2T1")
    report_data['individual_growth_conclusion_y2'] = extract_section(content, r"Comparing CEFRTotalY2T1 vs CEFRTotalY2T2 (Year 2 Improvement):\n.*?Conclusion: (.*?)\nMean difference", r"\nComparing CEFRTotalY3T1")
    report_data['individual_growth_conclusion_y3'] = extract_section(content, r"Comparing CEFRTotalY3T1 vs CEFRTotalY3T2 (Year 3 Improvement):\n.*?Conclusion: (.*?)\nMean difference")

    # 3.2 Cohort Performance Comparison
    report_data['cohort_performance_chart'] = 'mean_cefr_by_cohort_bar_chart.png'
    report_data['cohort_headline_stats'] = extract_section(content, r"--- Headline Statistics for Each Year Cohort (OverallAvgCEFRTotal) ---\n.*?\nYear\n(.*?)\nInterpretations:", r"\nInterpretations:")
    report_data['cohort_anova_conclusion'] = extract_section(content, r"--- Testing Statistical Significance of Cohort Mean Differences (ANOVA) ---\n.*?Conclusion: (.*?)\nFurther post-hoc", r"\nFurther post-hoc")
    report_data['cohort_tukey_hsd'] = extract_section(content, r"--- Post-hoc Test (Tukey's HSD) for Cohort Mean Differences ---\n(.*?)\nInterpretations of Tukey's HSD results:", r"\nInterpretations of Tukey's HSD results:")

    # 3.3 Pandemic Impact Assessment
    report_data['pandemic_impact_conclusion'] = extract_section(content, r"--- Testing Hypothesis 7: Pandemic Impact on Performance ---\n.*?Conclusion: (.*?)\nMean OverallAvgCEFRTotal", r"\nMean OverallAvgCEFRTotal")
    report_data['continual_decline_conclusion'] = extract_section(content, r"--- Testing Hypothesis 8: Continual Decline in Performance Since Pandemic ---\n.*?Conclusion: (.*?)", r"\n--- Headline Statistics")

    # --- Skill-Specific Performance & Trends (Micro Insights) ---
    # 4.1 Overall Skill Strengths and Weaknesses
    report_data['overall_skills_chart'] = 'overall_skill_strengths_bar_chart.png'
    report_data['strongest_skill'] = extract_section(content, r"Strongest Skill:  (.*?)", r"\n  - Weakest Skill:")
    report_data['weakest_skill'] = extract_section(content, r"Weakest Skill:  (.*?)", r"\n--- Post-hoc Tests (Tukey's HSD) for Individual Skills Across Cohorts ---")

    # 4.2 Detailed Skill Trends Across Cohorts and Terms
    skill_names = ['Listening', 'Speaking', 'Reading', 'Writing']
    for skill in skill_names:
        report_data[f'skill_trend_chart_{skill.lower()}'] = f'mean_{skill.lower()}_trends_by_cohort_line_chart.png'
        
        # Extract term-by-term analysis for each skill
        skill_analysis_start = f"--- Analysis for {skill} Skill Across Cohorts for Each Term ---"
        skill_analysis_end = f"--- Analysis for {skill_names[(skill_names.index(skill) + 1) % len(skill_names)]} Skill Across Cohorts for Each Term ---" if skill != skill_names[-1] else r"^\s*$"
        
        skill_section = extract_section(content, skill_analysis_start, skill_analysis_end)
        if skill_section:
            report_data[f'skill_term_analysis_{skill.lower()}'] = skill_section

    return report_data

if __name__ == '__main__':
    results_file = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING\statistical_analysis_results.txt"
    data = parse_results_file(results_file)
    # For debugging, print some extracted data
    # for key, value in data.items():
    #     print(f"{key}:\n{value[:200]}...\n") # Print first 200 chars of each value
    print("Data extraction complete. Ready for HTML templating.")
