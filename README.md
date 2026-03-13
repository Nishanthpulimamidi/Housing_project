# UK House Price & Affordability Analysis (2022–2025)

## Project Overview

This project analyses housing affordability trends in England by comparing property transaction prices with regional income levels between **2022 and 2025**.

The analysis focuses on how rising property prices affect affordability for buyers in **Reading and London**.

The project uses official UK government datasets including property transaction data from **HM Land Registry** and income statistics from the **Office for National Statistics (ONS)**.

---

## Objectives

The project aims to answer the following questions:

1. How have average house prices changed between **2022 and 2025**?
2. How do property price trends compare between **Reading and London**?
3. How has housing affordability changed over time?
4. What is the **house price to income ratio** in each location?

---

## Data Sources

### Property Price Data

Source: HM Land Registry – Price Paid Data

This dataset contains property sales transactions in England and Wales.

Files used in this project:

* land_registry_2022.csv
* land_registry_2023.csv
* land_registry_2024.csv
* land_registry_2025.csv

Dataset download page:
https://www.gov.uk/government/statistical-data-sets/price-paid-data-downloads

---

### Income Data

Source: Office for National Statistics (ONS)

Dataset: Annual Survey of Hours and Earnings (ASHE)

This dataset provides median earnings by region.

Example structure used in the project:

town,year,median_income
LONDON,2022,39000
LONDON,2023,41000
LONDON,2024,42000
LONDON,2025,43000
READING,2022,35000
READING,2023,36000
READING,2024,37000
READING,2025,38000

---

## Technologies Used

* Python
* Pandas
* NumPy
* Matplotlib
* Seaborn
* Scikit-learn

---

## Data Processing Steps

### 1. Data Collection

Property transaction datasets for **2022–2025** were downloaded from the HM Land Registry open data portal.

### 2. Data Cleaning

The cleaning script performs the following steps:

* Loads multiple yearly datasets
* Combines them into a single dataset
* Converts transaction dates to datetime format
* Extracts the transaction year
* Removes invalid or missing prices

### 3. Data Aggregation

Average house prices are calculated by:

* Town
* Year

### 4. Affordability Calculation

Housing affordability is measured using the following formula:

Affordability Ratio = Average House Price / Median Income

Higher values indicate lower affordability.

---

## Key Analysis

The project compares property price trends between:

* London
* Reading

The analysis includes:

* Average property price trends
* Income growth comparison
* Housing affordability trends

---

## Visualisations

Two visualisations are generated:

### 1. House Price Trend

Shows how average house prices changed between 2022 and 2025 in Reading and London.

File:
outputs/reading_vs_london.png

### 2. Housing Affordability Ratio

Shows how the price-to-income ratio evolved over time.

File:
outputs/affordability_trend.png

---

## How to Run the Project

### 1. Install dependencies

```
pip install -r requirements.txt
```

### 2. Clean and combine datasets

```
python src/data_cleaning.py
```

### 3. Run affordability analysis

```
python src/affordability_analysis.py
```

### 4. Generate visualisations

```
python src/visualization.py
```

Charts will be saved in the **outputs** folder.

---

## Example Insights

Example insights from the analysis may include:

* London house prices remain significantly higher than Reading.
* Property price growth has outpaced income growth.
* The affordability ratio increased between 2022 and 2025.
* Rising house prices create greater financial pressure for first-time buyers.

---

## Skills Demonstrated

This project demonstrates the following data analysis skills:

* Data cleaning and transformation
* Working with large real-world datasets
* Data aggregation and feature engineering
* Exploratory data analysis
* Data visualisation
* Business insight generation

---

## Future Improvements

Possible extensions to the project include:

* Adding more UK regions for comparison
* Building an interactive dashboard using Power BI
* Forecasting future house prices using machine learning models
* Creating geographic maps of housing affordability

---