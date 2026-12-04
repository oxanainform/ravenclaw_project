# ravenclaw_project
This repository is for IronHack project for Ravenclaw Team 2026. 

## Website

Open `website/index.html` in a browser to view the Sharp Eye website, including the
customer, data analysis, additional research, conclusions and resources pages.
The website's pages, artwork, chart assets and generation scripts are in
`website/`; shared datasets remain in their original folders. When hosting the
site, publish the repository root so its dataset links remain available, and
open the `website/` path relative to the published repository root.

The data page's SVG charts are generated from the original dataset CSVs using
`python3 website/scripts/generate_website_charts.py` (requires pandas, NumPy and
Matplotlib). The notebook's season-label caveat is noted on the page.
Run `python3 website/scripts/generate_event_assets.py` after updating the event or
daily rental CSV to regenerate the event charts and interactive calendar data.
Run `python3 website/scripts/generate_conclusions_chart.py` to regenerate the
conclusions page's historical demand chart. Commands are run from the repository root.
The calendar uses JavaScript and works when opened locally.

The dataset includes two lookup tables: `bike_sharing_dataset/season.csv`
and `bike_sharing_dataset/weathersit.csv`. Join their `digit` columns to
the `season` and `weathersit` columns, respectively, in `day.csv` or
`hour.csv`. Their descriptions follow the dataset's original `Readme.txt`.

## Database files

* [bikes_dump.sql](bikes_dump.sql) is a MySQL dump containing the `bike_sharing`
  database, its daily and hourly rental tables, and the season and weather lookup
  tables with their relationships and data. Importing it drops and recreates
  those tables, so back up any existing data first. The hourly `windspeed` column
  is stored as an integer, losing decimal precision; use the original hourly CSV
  for analyses that need accurate windspeed values.
* [bike_sharing_db_diagram.mwb](bike_sharing_dataset/bike_sharing_db_diagram.mwb)
  is a MySQL Workbench model showing the database tables and their relationships.
  Open it in MySQL Workbench to explore the diagram.
* [sql_data_analysis.sql](Sql/sql_data_analysis.sql) contains MySQL queries and
  findings on hourly demand, customer types, working days, seasons, weather and
  unusual demand. Run it against the imported `bike_sharing` database.

The Sharp Eye agency will investigate bike-sharing usage patterns in order to understanding and predicting bike-sharing demand

# Working title:
Urban Mobility Intelligence: Understanding and Predicting Bike-Sharing Demand

# Project Overview

Urban Mobility Intelligence & Demand Prediction is a data analytics project focused on understanding, analysing, and predicting urban bike-sharing demand.
The project uses historical bike-sharing data from Washington, D.C. (2011–2012), enriched with external datasets such as weather conditions, public holidays, and significant city events.
By combining relational database management, data engineering, exploratory data analysis, statistical methods, and machine learning, the project aims to identify the factors influencing bicycle rental behaviour and develop analytical tools that could support operational and strategic decision-making.
The ultimate goal is to transform historical mobility data into actionable insights for bike-sharing operators and urban mobility planners.

# Business problem:

Bike-sharing operators face several operational challenges:
* Demand fluctuates depending on weather, seasonality, time of day, and human behaviour.
* Unexpected events can significantly affect normal mobility patterns.
* Insufficient demand forecasting can lead to inefficient resource allocation.
* Understanding customer behaviour is essential for improving service availability and planning future operations.

The project addresses these challenges by analysing historical mobility patterns, identifying demand drivers, predicting future rental volumes, and detecting unusual changes in demand.nticipate demand, optimise bicycle availability, identify unusual changes in mobility patterns, and improve operational efficiency.

# Questions:
- Are there identifiable morning and evening commuting peaks?
- Do people use bikes differently on weekdays and weekends?
- Does the behaviour change between seasons?
- Are there specific hours when demand suddenly increases?
- Does bad weather affect commuting and recreational cycling differently?

# Expected Deliverables

The project is expected to produce:
* A structured MySQL database.
* Data ingestion and transformation scripts.
* Documented SQL queries and analytical procedures.
* Exploratory data analysis notebooks.
* Statistical analysis of mobility and environmental factors.
* Predictive demand forecasting models.
* Anomaly detection implementation.
* Interactive analytical dashboard.
* Final report with findings and business recommendations.

# Business Value
The proposed analytical solution aims to demonstrate how historical mobility data can support:
* Better understanding of urban transportation behaviour.
* Improved demand forecasting.
* More informed operational planning.
* Identification of unusual mobility patterns.
* Better understanding of environmental influences on transportation.
* Evidence-based urban mobility planning.

The project is intended as an analytical prototype rather than a production-ready bike-sharing management system.

# Project Limitations

Several limitations will be considered when interpreting the results:
* The primary dataset covers only 2011–2012.
* Rental records are aggregated hourly or daily.
* Station-level availability information is not included in the primary dataset.
* Historical external datasets may have different levels of temporal and geographic granularity.
* Correlations between external factors and rental demand do not necessarily establish causation.
* Predictive models trained on historical data may not generalise to present-day mobility patterns.

# MySQL Database Setup & Data Validation

The `bike_sharing` database has been successfully imported and validated.

**Database structure**
- `day`: 731 daily records
- `hour`: 17,379 hourly records
- `season`: 4 lookup records
- `weathersit`: 4 lookup records

**Validation completed**
- Checked primary keys and duplicate records.
- Checked missing values in selected columns.
- Validated rental counts and consistency between daily and hourly datasets.
- Checked date coverage, years, months, weekdays and hourly distribution.
- Validated season, weather, holiday and working-day categories.
- Checked temperature, humidity and windspeed ranges.

**Important correction**
The hourly `windspeed` column was initially imported as `INT`, causing decimal precision to be lost. It has been corrected to `DOUBLE`, and all 17,379 windspeed values were compared against the original CSV. All 17,379 matched, with zero mismatches.

**Final database status**
The temporary staging table has been removed. The database contains the four intended tables and is ready for the next project stage.

