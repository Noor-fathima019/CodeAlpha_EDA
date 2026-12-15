# CodeAlpha - Exploratory Data Analysis (EDA)

## Project Overview
This project performs Exploratory Data Analysis (EDA) on a country population dataset using Python.

The objective is to understand population patterns, identify trends, detect data quality issues, and perform statistical analysis.

## Technologies Used
- Python
- Pandas
- Matplotlib
- Seaborn
- SciPy

## Dataset
Country Population Dataset containing:
- Country
- Population
- World Share
- Date

## Analysis Performed
- Dataset overview and structure
- Missing value and duplicate detection
- Statistical analysis
- Highest and lowest population identification
- Above-average and below-average population analysis
- Shapiro-Wilk normality hypothesis test
- Population distribution analysis
- Top 10 and bottom 10 country comparisons

## Visualizations
Three graphs were generated:
1. Top 10 Most Populated Countries
2. Population Distribution
3. Top 10 vs Bottom 10 Countries Comparison

## Project Structure
- `eda.py` – Main Python analysis script
- `country_population_data.csv` – Dataset
- `analysis_output/` – Generated graphs and analysis report
- `README.md` – Project documentation

## How to Run
Install the required libraries:

`py -m pip install pandas matplotlib seaborn scipy`

Run the project:

`py eda.py`

## Conclusion
The analysis identifies significant differences in population across countries and shows that population values are not normally distributed.