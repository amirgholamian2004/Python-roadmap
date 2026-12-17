import sqlite3
from pathlib import Path
import pandas as pd

DB = Path(__file__).parent / "northwind.db"
conn = sqlite3.connect(DB)

query = """SELECT Customers.customerID,Customers.companyName, ROUND(SUM(OrderDetails.unitPrice * OrderDetails.quantity * (1 - OrderDetails.discount)), 2) AS total
FROM OrderDetails
JOIN Orders ON OrderDetails.orderID = Orders.orderID
JOIN Customers ON Orders.customerID = Customers.customerID
GROUP BY Customers.customerID, Customers.companyName
ORDER BY total DESC
LIMIT 3"""
print(pd.read_sql(query, conn))
conn.close()