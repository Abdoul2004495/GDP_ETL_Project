
# 🌍 World GDP Data ETL Pipeline

## 📌 Project Overview

This project implements an end-to-end **ETL (Extract, Transform, Load) pipeline** using Python.

The pipeline extracts GDP data from an archived Wikipedia page, cleans and transforms the data, and loads the results into two storage formats: a JSON file and a SQLite database.

The project focuses on IMF GDP estimates, converting values from USD millions to USD billions.

## 🎯 Project Objectives

- Extract country GDP data using Python, Requests, and BeautifulSoup.
- Clean and transform the extracted data.
- Convert GDP values from USD millions to USD billions.
- Handle missing GDP values.
- Export transformed data to a JSON file.
- Load data into a SQLite database.
- Execute SQL queries to identify countries with GDP greater than 100 billion USD.
- Implement logging and error handling to monitor the pipeline.

## 🏗️ ETL Architecture

```text
                DATA SOURCE
       Archived Wikipedia GDP Data
                      |
                      v
                  EXTRACT
             Requests + BeautifulSoup
                      |
                      v
                 TRANSFORM
          Data Cleaning and Conversion
                      |
                      v
                    LOAD
                 /        \
                v          v
             JSON       SQLite
              File      Database
                           |
                           v
                     SQL Analysis

          Monitoring: Python Logging
```

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| Requests | Retrieve webpage content |
| BeautifulSoup | Extract data from HTML |
| Pandas | Data manipulation, where applicable |
| JSON | Store transformed data |
| SQLite3 | Relational database |
| SQL | Query and analyze stored data |
| Logging | Monitor pipeline execution |
| Git & GitHub | Version control and project management |

## 📂 Project Structure

```text
GDP_ETL_Project/
│
├── etl_project_gdp.py
├── Countries_by_GDP.json
├── World_Economies.db
├── etl_project_log.txt
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Data Processing

The pipeline extracts the country name and IMF GDP estimate from the source table.

### Transformation

The original GDP values are expressed in USD millions. They are converted into USD billions and rounded to two decimal places.

**Example:**

```text
Original GDP: 26,854,599 USD million

Converted GDP: 26,854.60 USD billion
```

Missing GDP values are excluded from the transformed dataset.

### Output Fields

| Column | Description | Data Type |
|---|---|---|
| Country | Country or economy name | TEXT |
| GDP_USD_billion | GDP in billions of USD | REAL |

## 💾 Data Storage

The transformed data is stored in two formats:

**1. JSON File**

`Countries_by_GDP.json`

Stores the transformed GDP records as JSON objects.

**2. SQLite Database**

`World_Economies.db`

Contains the table:

`Countries_by_GDP`

Table schema:

```sql
CREATE TABLE Countries_by_GDP (
    Country TEXT,
    GDP_USD_billion REAL
);
```

## 🔍 SQL Analysis

The project includes an SQL query to identify economies with GDP greater than 100 billion USD.

```sql
SELECT
    Country,
    GDP_USD_billion
FROM Countries_by_GDP
WHERE GDP_USD_billion > 100
ORDER BY GDP_USD_billion DESC;
```

## 📊 Logging and Error Handling

Python's logging module is used to monitor pipeline execution.

The log file, `etl_project_log.txt`, records:

- Pipeline execution start.
- Data extraction progress and errors.
- Data transformation progress.
- JSON export status.
- SQLite database loading status.
- Records inserted into the database.
- Errors and diagnostic tracebacks.


## 📦 Dependencies

The external Python libraries used in this project are listed in `requirements.txt`.

```text
requests
beautifulsoup4
```

Other modules, including `json`, `sqlite3`, and `logging`, are part of Python's standard library.

## 📚 Data Source

The GDP data was extracted from an archived version of Wikipedia:

[List of countries by GDP (nominal)](https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29)

The project uses the IMF estimates available in the archived table.

## 🔮 Future Improvements

- Implement more robust data validation.
- Organize the pipeline into reusable Python functions and modules.
- Add automated unit tests.
- Schedule periodic pipeline execution.
- Integrate additional economic and development datasets.
- Build dashboards to visualize economic indicators.

## 👨‍💻 Author

**Abdoul Haki KOUDEKOUTO**

Aspiring Data Engineer | Python | SQL | Agricultural Data

---

*This project is part of my journey toward building practical Data Engineering skills through hands-on projects.*
