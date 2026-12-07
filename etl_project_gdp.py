import requests
from bs4 import BeautifulSoup
import json
import sqlite3
import logging


logging.basicConfig(
    filename = "etl_project_log.txt",
    level = logging.INFO,
    format = "%(asctime)s - %(levelname)s - %(message)s",
    datefmt = "%Y-%m-%d %H:%M:%S"
)

logging.info("GDP ETL pipeline started.")

url="https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"


logging.info("Starting data extraction.")

try:
    response = requests.get(url, timeout = 30)
    response.raise_for_status()

    logging.info("Data extraction successful.")
except requests.exceptions.RequestException:
    logging.exception("Data extraction failed.")
    raise
#print(response.status_code)

soup = BeautifulSoup(response.text, "html.parser")
#print(soup.title)

tables = soup.find_all("table")
#print(len(tables))

# for index, table in enumerate(tables):
#     print(f"Table {index}")
#     print(table.get_text()[:300])
#     print("-"*50)


gdp_table = tables[2]

#headers = gdp_table.find_all("th")
# for header in headers:
#    print(header.get_text(strip=True))


#print(rows[2].get_text(" | ", strip=True))
#columns = first_data_row.find_all("td")
#for index, column in enumerate(columns):
#    print(index, column.get_text(strip=True))
#country = columns[0].get_text(strip=True)
#gdp_million = columns[2].get_text(strip=True)

#print("Country:", country)
#print("GDP (USD million):", gdp_million)

rows = gdp_table.find_all("tr")

logging.info("Starting data transformation.")
try:
    countries = []

    for row in rows[2:]:
        columns = row.find_all("td")
    
        if len(columns) >= 3:
            country = columns[0].get_text(strip=True)
            gdp_million = columns[2].get_text(strip=True)

            if gdp_million == "—":
                continue
            
            gdp_million = int(gdp_million.replace(",", ""))
        
            gdp_billion = round(gdp_million / 1000, 2)
        
        
        
            countries.append({
                "Country": country,
                "GDP_USD_billion": gdp_million
            })
        
        logging.info(
                    "Data transformation completed. Total records: %s",
                    len(countries)
                )
except (ValueError, typeError):
    logging.exception("Data transformation failed.")
    raise


logging.info("Starting JSON export.")

try:
    
    with open("Countries_by_GDP.json", "w") as json_file:
        json.dump(countries, json_file, indent=4)
    print("JSON file successfully created!")

    logging.info("JSON file successfully created.")
except (OSError, TypeError, ValueError):
    logging.exception("JSON export failed")
    raise

connection = sqlite3.connect("World_Economies.db")
print("Successfully connected to SQLite database!")


try:
    
        cursor = connection.cursor()

        cursor.execute("""
                       CREATE TABLE IF NOT EXISTS Countries_by_GDP (
                           Country TEXT,
                           GDP_USD_billion REAL
                       )
                       """)

        print("Table created successfully!")



        data_to_insert = [
            (item["Country"], item["GDP_USD_billion"])
            for item in countries
        ]

        logging.info("Starting SQLite data loading.")


        cursor.execute("DELETE FROM Countries_by_GDP")
        cursor.executemany("""
                           INSERT INTO Countries_by_GDP
                           (Country, GDP_USD_billion)
                           VALUES (?, ?)
                           """, data_to_insert)

        connection.commit()
        logging.info(
            "SQLite database successfully updated. Records inserted: %s",
            len(data_to_insert)
        )
        print("Data inserted successfully!")
        cursor.execute("""
                SELECT Country, GDP_USD_billion
                FROM Countries_by_GDP
                WHERE GDP_USD_billion > 100
                ORDER BY GDP_USD_billion DESC
            """)
        
        results = cursor.fetchall()
        
        for result in results:
            print(result)
except sqlite3.Error:
    connection.rollback()
    logging.exception("SQLite data loading failed.")
    raise

finally:
    connection.close()
    logging.info("SQLite database connection closed.")
    print("Database connection closed.")
