# JSON RDBMS parser

___

## **Project description**
This project is loading raw JSON  file in Ruby-hash-like format, cleans it, saves into SQLite and generates summary table showing average price in USD per year.
___

## *Project Structure*
```
json_rdbms/
|
├── analysis/
|   └── inspect_json.py          # Inspecting errors in JSON file
├── data/
|   └── urls.py                  # Raw data file
├── output/
|   ├── clean.json               # Fixed JSON file
|   └── database.db              # Database generated of JSON file
├── src/
|   ├── build_summary.py         # Script for building summary table
|   ├── clean_json.py            # Script for fixing JSON file. Uses parser.py
|   ├── imgest.py                # Script for ingesting whole JSON file into database
|   └── parser.py                # Sript used in fixing JSON file
```
___

## *Tables in RDBMS*
1. books - Covers full data from ingested JSON file.
2. books_summary - Covers _publication_year_, _book_count_, _average_price_

___

## *Additional comments*
1. Currency: €1 = $1.2
2. Missing data handling
3. Pipeline in Python and SQLite