# Statistical Report: Student Grade Analysis (Extended)

## 1. Linearity of Grade Improvement

Linearity in this context refers to how well the improvement in grades over time can be represented by a straight line. A high R-squared value (close to 1) indicates a strong linear relationship, meaning the improvement is consistent and predictable. A low R-squared value suggests that the improvement is not linear and has more fluctuations.

Based on the analysis, the R-squared values for each cohort are:

- **2021**: R-squared = 0.3587
- **2022**: R-squared = 0.0636
- **2023**: R-squared = 0.0009
- **2024**: R-squared = 0.7740
- **2025**: R-squared = 0.3938
- **2026**: R-squared = 0.7301
- **2027**: R-squared = 0.9806

![Linearity of Improvement](linearity.png)

## 2. Grade Fluctuation Analysis

This section analyzes the fluctuation of grades between assessment periods. The standard deviation shows the spread of scores within a cohort at each assessment point, while the average change reflects the mean increase or decrease in scores between consecutive periods.

### Standard Deviation of Scores

|   cohort |   CEFRTotalY1T1 |   CEFRTotalY1T2 |   CEFRTotalY2T1 |   CEFRTotalY2T2 |   CEFRTotalY3T1 |   CEFRTotalY3T2 |
|---------:|----------------:|----------------:|----------------:|----------------:|----------------:|----------------:|
|     2021 |         10.498  |         8.49854 |         13.1844 |         11.8574 |         17.7006 |         16.0749 |
|     2022 |         11.5157 |         9.4667  |         13.8212 |         10.6933 |         18.4695 |         28.2158 |
|     2023 |         13.4977 |        10.7475  |         21.6032 |         28.2835 |         21.0707 |         18.5742 |
|     2024 |         20.5875 |        32.1757  |         16.8796 |         14.7157 |         16.4091 |         15.0893 |
|     2025 |         12.3639 |        11.7486  |         20.9708 |         15.7928 |         16.8903 |         19.3367 |
|     2026 |         14.8757 |        13.6211  |         15.9006 |         16.7589 |         19.1444 |        nan      |
|     2027 |         15.7442 |        17.1885  |         17.6188 |        nan      |        nan      |        nan      |
|     2028 |         15.8712 |       nan       |        nan      |        nan      |        nan      |        nan      |
|      nan |        nan      |       nan       |        nan      |        nan      |        nan      |        nan      |

### Average Change in Scores Between Periods

|   cohort |   Y1T1_to_Y1T2 |   Y1T2_to_Y2T1 |   Y2T1_to_Y2T2 |   Y2T2_to_Y3T1 |   Y3T1_to_Y3T2 |
|---------:|---------------:|---------------:|---------------:|---------------:|---------------:|
|     2021 |        7.73333 |       -8.23117 |        1.50214 |       4.63423  |       6.92857  |
|     2022 |        5.79381 |       -7.85202 |        8.19048 |      -1.18797  |      -2.89586  |
|     2023 |       10.3084  |      -13.262   |       -7.78562 |      14.0448   |       3.27949  |
|     2024 |       -8.65708 |       14.9861  |        5.73103 |       4.04828  |       0.924717 |
|     2025 |        6.31868 |       -7.39358 |        8.76453 |      -0.790381 |       0.247788 |
|     2026 |        5.85561 |       -3.16228 |        4.62554 |       1.892    |     nan        |
|     2027 |        1.65132 |        2.71479 |      nan       |     nan        |     nan        |
|     2028 |      nan       |      nan       |      nan       |     nan        |     nan        |
|      nan |      nan       |      nan       |      nan       |     nan        |     nan        |

### Interpretation and Connection to Research

Standardized tests like the Cambridge exams are designed to have high test-retest reliability, meaning a student's score should be relatively stable over short periods. Research indicates that reliability coefficients for these exams are typically above 0.90, which is considered very high.

However, some fluctuation in scores is expected due to factors like:

- **Individual student variation:** Motivation, health, and emotional state can affect performance.
- **Instructional effectiveness:** The quality of teaching and the curriculum can lead to real changes in knowledge and skills.
- **Measurement error:** No test is perfectly reliable, and some score variation is always expected.

The analysis of grade fluctuations in this dataset can be viewed in light of this research. The observed standard deviations and average changes can help identify cohorts with more or less stable performance, which could be a starting point for further investigation into the factors driving these fluctuations.
