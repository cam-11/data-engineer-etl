import psycopg2
from dotenv import load_dotenv
import os
from datetime import datetime

# Load environment variables from .env
load_dotenv()

# Fetch variables
USER = os.getenv("user")
PASSWORD = os.getenv("password")
HOST = os.getenv("host")
PORT = os.getenv("port")
DBNAME = os.getenv("dbname")

# Connect to the database
#rewrite the above code in a form of a function called connect_db() that returns the connection
def connect_db():
    try:
        connection = psycopg2.connect( 
            user=USER,
            password=PASSWORD,
            host=HOST,
            port=PORT,
            dbname=DBNAME
        ) 
        print("Connection successful!") 
        return connection 
    except Exception as e: 
        print(f"Failed to connect: {e}") 
        return None

#goal : Create a function called extract_orders() 
# step 1 : query the orders table and fetch orders from the last 30 days 
# step 2 : join to customers and products table 
# step 3 : result columns : o.order_id, c.name as customer_name, p.product_name, o.quantity,o.order_date, o.status
# step 4 : Returns data as a list of dictionaries 

def extract_orders(connection):
    try:
        cursor = connection.cursor()
        query = """
            SELECT 
                o.order_id, 
                c.name AS customer_name, 
                p.product_name, 
                o.quantity, 
                o.order_date, 
                o.status
            FROM orders o
            JOIN customers c ON o.customer_id = c.customer_id
            JOIN products p ON o.product_id = p.product_id
            WHERE o.order_date >= CURRENT_DATE - INTERVAL '30 days';
        """
        cursor.execute(query)
        rows = cursor.fetchall()
        
        # Convert to list of dictionaries
        orders = []
        for row in rows:
            orders.append({
                "order_id": row[0],
                "customer_name": row[1],
                "product_name": row[2],
                "quantity": row[3],
                "order_date": row[4],
                "status": row[5]
            })
        
        return orders
    except Exception as e:
        print(f"Failed to extract orders: {e}")
        return []  

# write a small test code to test the above extract function return 2 rows of data
if __name__ == "__main__":
    conn = connect_db()
    if conn:
        orders = extract_orders(conn)
        print(orders[:2])  # Print the first 2 rows of data
        conn.close()


#goal : Create a function called transform_to_daily_summary(data)
# step 1 : take extracted data as input
# step 2 : group orders by date
# step 3 : calcuate daily metrics
# step 4 : metrics : total_orders : count of orders per day , total_revenue : sum of quanity * product price per day , unqiue_customers : count of distinct customers per day 
# step 5 : return transformed data
def transform_to_daily_summary(data):
    daily_summary = {}
    
    for order in data:
        order_date = order['order_date'].date()  # Get the date part only
        if order_date not in daily_summary:
            daily_summary[order_date] = {
                "total_orders": 0,
                "total_revenue": 0.0,
                "unique_customers": set()
            }
        
        daily_summary[order_date]["total_orders"] += 1
        daily_summary[order_date]["total_revenue"] += order['quantity'] * order['price']
        daily_summary[order_date]["unique_customers"].add(order['customer_id'])
    
    # Convert unique customers set to count
    for date in daily_summary:
        daily_summary[date]["unique_customers"] = len(daily_summary[date]["unique_customers"])
    
    return daily_summary

#write a smal test code to test the above transform function with sample data include datetime objects , define datetime

if __name__ == "__main__":
    sample_data = [
        {"order_id": 1, "customer_id": 101, "customer_name": "Alice", "product_name": "Widget A", "quantity": 2, "order_date": datetime(2024, 6, 1), "status": "completed", "price": 10.0},
        {"order_id": 2, "customer_id": 102, "customer_name": "Bob", "product_name": "Widget B", "quantity": 1, "order_date": datetime(2024, 6, 1), "status": "completed", "price": 20.0},
        {"order_id": 3, "customer_id": 101, "customer_name": "Alice", "product_name": "Widget A", "quantity": 3, "order_date": datetime(2024, 6, 2), "status": "completed", "price": 10.0},
    ]
    
    summary = transform_to_daily_summary(sample_data)
    print(summary)

#goal : Create a function called load_daily_summary(summary_data)
# step 1 : Insert the transformed data into the daily_sales_summary table
# step 2 : handle duplicate dates using use UPSERT
# step 3 : Logs the number of records inserted/updated 
def load_daily_summary(connection, summary_data):
    try:
        cursor = connection.cursor()
        for date, metrics in summary_data.items():
            query = """
                INSERT INTO daily_sales_summary (summary_date, total_orders, total_revenue, unique_customers)
                VALUES (%s, %s, %s, %s)
                ON CONFLICT (summary_date) DO UPDATE 
                SET total_orders = EXCLUDED.total_orders,
                    total_revenue = EXCLUDED.total_revenue,
                    unique_customers = EXCLUDED.unique_customers;
            """
            cursor.execute(query, (date, metrics["total_orders"], metrics["total_revenue"], metrics["unique_customers"]))
        
        connection.commit()
        print(f"Inserted/Updated {len(summary_data)} records into daily_sales_summary.")
    except Exception as e:
        print(f"Failed to load daily summary: {e}")
        connection.rollback()

# write a small test code to test the above load function with sample summary data
if __name__ == "__main__":
    conn = connect_db()
    if conn:
        sample_summary = {
            datetime(2024, 6, 1).date(): {"total_orders": 2, "total_revenue": 40.0, "unique_customers": 2},
            datetime(2024, 6, 2).date(): {"total_orders": 1, "total_revenue": 30.0, "unique_customers": 1},
        }
        load_daily_summary(conn, sample_summary)
        conn.close()

    #goal :   create the main() function that Orchestrates the ETL process    
    # step 1 : Includes basic logging 
    # step 2 : Handles exceptions 
def main():
    try:
        print("Starting ETL process...")
        conn = connect_db()
        if not conn:
            return
        
        print("Extracting orders...")
        orders = extract_orders(conn)
        
        print("Transforming data to daily summary...")
        daily_summary = transform_to_daily_summary(orders)
        
        print("Loading daily summary into database...")
        load_daily_summary(conn, daily_summary)
        
        print("ETL process completed successfully!")
    except Exception as e:
        print(f"ETL process failed: {e}")
    finally:
        if conn:
            conn.close()

# test main function 
if __name__ == "__main__":
    main()  