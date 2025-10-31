# Project Plan: Student Test Results Statistical Analysis

## Project Goal
To automate the process of analyzing student test results, generating key statistical insights, and producing comprehensive reports, executed quarterly.

## Phase 1: Setup and Data Ingestion

### 1.1 Repository Initialization
*   Create a new GitHub repository for this project.
*   Add `Project_Plan.md` and `reference.txt` to the repository.
*   Create a `.gitignore` file to exclude sensitive data, large output files, and environment-specific configurations.

### 1.2 Data Input (LLM Parsing)
*   **Input:** Raw student test papers as strings of 0s and 1s (or the output from the LLM parsing).
*   **Task:** Develop a script (e.g., Python) to:
    *   Read the LLM's output (strings of 0s and 1s for each student).
    *   Convert these strings into a structured format suitable for statistical analysis (e.g., a Pandas DataFrame, CSV, or database table). Each row represents a student, and each column represents a question.
    *   Handle any potential errors or inconsistencies from the LLM output.
*   **Tools:** Python (Pandas), potentially a library for interacting with the LLM API if not already done.

## Phase 2: Statistical Analysis

### 2.1 Core Statistical Metrics (from `reference.txt`)
*   **Task:** Implement functions/scripts to calculate:
    *   Facility Value (Difficulty) for each question.
    *   Discrimination Index (Point-Biserial Correlation) for each question.
    *   Cronbach's Alpha (Overall test reliability and "Alpha if Item Deleted").
    *   Standard Deviation (overall and per question).
    *   Average (Mean) score (overall and per question).
    *   Max score.
    *   Min score.

### 2.2 Additional Statistical Metrics (Recommended)
*   **Task:** Implement functions/scripts to calculate:
    *   **Median** score (overall and per question).
    *   **Mode** score (overall and per question).
    *   **Range** of scores (overall and per question).
    *   **Interquartile Range (IQR)** of scores (overall and per question).
    *   **Skewness** of score distribution.
    *   **Kurtosis** of score distribution.
    *   **Percentiles/Quartiles** for overall scores.
    *   **T-tests or ANOVA** for comparing specific student groups (e.g., by class, gender, or teaching method - *requires additional student metadata*).

### 2.3 Data Storage for Analysis Results
*   **Task:** Store the calculated statistics in a structured format (e.g., CSV, JSON, or a simple database) for easy access by the reporting phase.

## Phase 3: Report Generation

### 3.1 Visualizations
*   **Task:** Create scripts to generate relevant visualizations based on the statistical analysis.
    *   Histograms of overall scores.
    *   Bar charts for question difficulty.
    *   Scatter plots for discrimination index vs. difficulty.
    *   Box plots for score distribution by group (if group comparisons are made).
    *   Reliability plots (e.g., showing Cronbach's Alpha).
*   **Tools:** Python (Matplotlib, Seaborn, Plotly) or R (ggplot2).

### 3.2 Textual Summaries
*   **Task:** Develop templates and scripts to generate textual summaries of the findings.
    *   Overall test performance summary.
    *   Insights from item analysis (easy/difficult questions, highly discriminating questions).
    *   Reliability interpretation.
    *   Group comparison findings (if applicable).

### 3.3 Report Assembly
*   **Task:** Combine visualizations and textual summaries into a cohesive report format.
    *   **Format:** PDF, HTML, or a dynamic dashboard.
*   **Tools:** Python (ReportLab, FPDF, Jinja2 for HTML templates, Dash/Streamlit for dashboards) or R (R Markdown, Shiny).

## Phase 4: Automation and Deployment (GitHub Actions)

### 4.1 Script Orchestration
*   **Task:** Create a main script or workflow that orchestrates the execution of Phase 1, 2, and 3 scripts in sequence.

### 4.2 GitHub Actions Workflow
*   **Task:** Set up a GitHub Actions workflow to:
    *   Trigger the analysis and report generation on a schedule (e.g., quarterly).
    *   Potentially trigger on manual dispatch.
    *   Handle dependencies (e.g., install Python/R packages).
    *   Store generated reports as artifacts.
    *   (Optional) Notify stakeholders upon completion.

## Phase 5: Review and Refinement

### 5.1 Code Review
*   **Task:** Regularly review code for clarity, efficiency, and correctness.

### 5.2 Statistical Validation
*   **Task:** Ensure statistical methods are applied correctly and interpretations are sound.

### 5.3 Report Feedback
*   **Task:** Gather feedback on report clarity, usefulness, and presentation from stakeholders.

## Tools and Technologies
*   **Version Control:** Git, GitHub
*   **Programming Language:** Python (recommended for its versatility in data science and LLM integration) or R.
*   **Data Manipulation:** Pandas (Python)
*   **Statistical Libraries:** SciPy, StatsModels (Python) or base R, psych package (R).
*   **Visualization Libraries:** Matplotlib, Seaborn, Plotly (Python) or ggplot2 (R).
*   **Report Generation:** Jupyter Notebooks, R Markdown, custom Python/R scripts, Dash/Streamlit.
*   **Automation:** GitHub Actions.

## Next Steps
1.  Initialize the GitHub repository.
2.  Create the `.gitignore` file.
3.  Start developing the data ingestion script (Phase 1.2).
