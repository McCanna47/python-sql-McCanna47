import sqlite3
import pandas as pd

# Create a connection to a database called database.db
conn = sqlite3.connect('database.db')

# NOTE: Until you complete insert_data from e1, the tests will fail.


def read_sql():
  query = "SELECT * FROM orders"
  # use pandas to read the query results into a dataframe
  df = pd.read_sql_query(query, conn)
  return df