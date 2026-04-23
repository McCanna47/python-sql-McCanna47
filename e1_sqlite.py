import sqlite3

# Create a connection to a database called database.db
conn = sqlite3.connect('database.db')

# Create a cursor to perform database operations
cursor = conn.cursor()
# NOTE: Until you complete both insert_row and select_all_data, the tests will fail.

def insert_row(order_number, customer_name, total):
  insert_query = "INSERT INTO orders (order_number, customer_name, total) VALUES (?, ?, ?)"
  cursor.execute(insert_query, (order_number, customer_name, total))
  conn.commit()
def select_all_data():
  select_query = "SELECT * FROM orders"
  cursor.execute(select_query)
  return cursor.fetchall()
def insert_data(data):
  insert_query = "INSERT INTO orders (order_number, customer_name, total) VALUES (?, ?, ?)"
  cursor.executemany(insert_query, data)
  conn.commit()


def update_data(order_number, total):
  update_query = "UPDATE orders SET total = ? WHERE order_number = ?"
  cursor.execute(update_query, (total, order_number))
  conn.commit()

def delete_data(order_number):
  delete_query = "DELETE FROM orders WHERE order_number = ?"
  cursor.execute(delete_query, (order_number,))
  conn.commit()
