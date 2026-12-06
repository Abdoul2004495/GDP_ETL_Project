import requests
from bs4 import BeautifulSoup
import json
import sqlite3


url="https://web.archive.org/web/20230902185326/https://en.wikipedia.org/wiki/List_of_countries_by_GDP_%28nominal%29"
connection = sqlite3.connect("World_Economies.db")
print("Successfully connected to SQLite database!")
cursor = connection.cursor()

response = requests.get(url)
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
countries = []

for row in rows[2:]:
    columns = row.find_all("td")
    
    if len(columns) >= 3:
        country = columns[0].get_text(strip=True)
        gdp_million = columns[2].get_text(strip=True)
        
        if gdp_million == "—":
            gdp_million = gdp_billion
            gdp_billion = None
            countries.append({
                        "Country": country,
                        "GDP_USD_billion": gdp_million
                    })
            continue
        
        gdp_million = int(gdp_million.replace(",", ""))
        
        gdp_billion = round(gdp_million / 1000, 2)
        
        countries.append({
            "Country": country,
            "GDP_USD_billion": gdp_million
        })

with open("Countries_by_GDP.json", "w") as json_file:
    json.dump(countries, json_file, indent=4)
print("JSON file successfully created!")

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
cursor.execute("DELETE FROM Countries_by_GDP")
cursor.executemany("""
                   INSERT INTO Countries_by_GDP
                   (Country, GDP_USD_billion)
                   VALUES (?, ?)
                   """, data_to_insert)

connection.commit()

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
    
connection.close()

print("Database connection closed.")