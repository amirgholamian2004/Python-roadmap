import sqlite3
import pandas as pd
from pathlib import Path

FOLDER = Path(__file__).parent
XLSX = FOLDER / "excel_practice_northwind_RAW.xlsx"
DB = FOLDER / "northwind.db"

SHEETS = ["OrderDetails", "Orders", "Products", "Customers", "Categories"]

conn = sqlite3.connect(DB)
for sheet in SHEETS:
    df = pd.read_excel(XLSX, sheet_name=sheet)
    df.to_sql(sheet, conn, if_exists="replace", index=False)
    print(sheet, len(df))
conn.close()