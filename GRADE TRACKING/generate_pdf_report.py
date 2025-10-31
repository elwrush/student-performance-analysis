import os
import re
from jinja2 import Environment, FileSystemLoader
from xhtml2pdf import pisa  # Import the pisa converter

# --- Data Extraction Logic (from extract_results_for_report.py) ---
def extract_section(text, start_marker, end_marker=None):
    start_match = re.search(start_marker, text, re.DOTALL)
    if not start_match:
        return "N/A"
    start_index = start_match.end()

    if end_marker:
        end_match = re.search(end_marker, text[start_index:], re.DOTALL)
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

    # --- Executive Summary / Headline Message (manually crafted for now, can be refined) ---
    report_data['headline_message'] = "Our program consistently fosters significant annual student growth, yet recent cohort performance reveals a concerning decline in foundational skills like Listening and Reading, contrasting with Speaking as a program strength. Targeted intervention in Reading is critical."

    # --- Overall Program Performance & Trends (Macro Insights) ---
    # 3.1 Individual Student Growth
    report_data['individual_growth_chart'] = 'mean_cefr_individual_growth_line_chart.png'
    report_data['individual_growth_conclusion_y1'] = extract_section(content, r"Comparing CEFRTotalY1T1 vs CEFRTotalY1T2 (Year 1 Improvement):\n.*?Conclusion: (.*?)", r"\nMean difference")
    report_data['individual_growth_conclusion_y2'] = extract_section(content, r"Comparing CEFRTotalY2T1 vs CEFRTotalY2T2 (Year 2 Improvement):\n.*?Conclusion: (.*?)", r"\nMean difference")
    report_data['individual_growth_conclusion_y3'] = extract_section(content, r"Comparing CEFRTotalY3T1 vs CEFRTotalY3T2 (Year 3 Improvement):\n.*?Conclusion: (.*?)", r"\nMean difference")

    # 3.2 Cohort Performance Comparison
    report_data['cohort_performance_chart'] = 'mean_cefr_by_cohort_bar_chart.png'
    report_data['cohort_headline_stats'] = extract_section(content, r"--- Headline Statistics for Each Year Cohort (OverallAvgCEFRTotal) ---\n.*?\nYear\n(.*?)\nInterpretations:", r"\nInterpretations:")
    report_data['cohort_anova_conclusion'] = extract_section(content, r"--- Testing Statistical Significance of Cohort Mean Differences (ANOVA) ---\n.*?Conclusion: (.*?)", r"\n--- Post-hoc Test")
    report_data['cohort_tukey_hsd'] = extract_section(content, r"--- Post-hoc Test (Tukey's HSD) for Cohort Mean Differences ---\n(.*?)\nInterpretations of Tukey's HSD results:", r"\nInterpretations of Tukey's HSD results:")

    # 3.3 Pandemic Impact Assessment
    report_data['pandemic_impact_conclusion'] = extract_section(content, r"--- Testing Hypothesis 7: Pandemic Impact on Performance ---\n.*?Conclusion: (.*?)", r"\nMean OverallAvgCEFRTotal")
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
        # Adjusted end marker to capture the entire skill section until the next skill or end of file
        next_skill_index = skill_names.index(skill) + 1
        if next_skill_index < len(skill_names):
            skill_analysis_end = f"--- Analysis for {skill_names[next_skill_index]} Skill Across Cohorts for Each Term ---"
        else:
            skill_analysis_end = r"^\s*$" # Match end of file if it's the last skill

        skill_section = extract_section(content, skill_analysis_start, skill_analysis_end)
        if skill_section:
            report_data[f'skill_term_analysis_{skill.lower()}'] = skill_section
        else:
            report_data[f'skill_term_analysis_{skill.lower()}'] = "Analysis not found."

    return report_data

# --- Main Report Generation Logic ---
if __name__ == '__main__':
    # Define paths
    current_dir = r"C:\PROJECTS\STATISTICAL ANALYSIS\GRADE TRACKING"
    results_file = os.path.join(current_dir, 'statistical_analysis_results.txt')
    template_file = os.path.join(current_dir, 'report_template.html')
    output_pdf = os.path.join(current_dir, 'Program_Performance_Report.pdf')

    # 1. Extract data from results file
    report_data = parse_results_file(results_file)

    # 2. Set up Jinja2 environment
    env = Environment(loader=FileSystemLoader(current_dir))
    template = env.get_template(os.path.basename(template_file))

    # 3. Render HTML with data
    html_out = template.render(report_data=report_data)

    # 4. Convert HTML to PDF
    with open(output_pdf, "w+b") as result_file:
        # Convert HTML to PDF, providing base_url for image resolution
        pisa_status = pisa.CreatePDF(
                html_out,                # the HTML to convert
                dest=result_file,       # file handle to receive result
                link_callback=lambda uri, rel: os.path.join(current_dir, uri) # Custom link_callback to resolve image paths
                )       

    if not pisa_status.err:
        print(f"Report successfully generated at: {output_pdf}")
    else:
        print(f"Error generating PDF: {pisa_status.err}")

    # Optional: Save the rendered HTML for debugging
    # with open(os.path.join(current_dir, 'rendered_report.html'), 'w') as f:
    #     f.write(html_out)
    # print(f"Rendered HTML saved to: {os.path.join(current_dir, 'rendered_report.html')}")