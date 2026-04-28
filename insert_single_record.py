# Import libraries
import mysql.connector as mydbconnection
from mysql.connector import Error

def connect(id, name, price, purchase_date):
    conn = None

    try:
        # Establish Connection
        conn = mydbconnection.connect(

            database='usersdb',
            user='root',
            password='anditBay13!'
        )
        print('Connection to SQL DB')

        # Perform SQL Action
        cursor = conn.cursor()

        # Create query
        mySql_insert_query = """INSERT INTO Laptop (Id, Name, Price, Purchase_date)VALUES (%s, %s, %s, %s,)"""

        # Execute query
        cursor.execute(mySql_insert_query)
        
        #Commit changes to DB
        conn.commit()
        print(cursor.rowcount, "Record inserted successfully into Laptop Table")

        cursor.close()

    except Error as e:
        print(f'Error: {e}')

    finally:
        # Close Connection
        if conn is not None and conn.is_connected():
            conn.close()
            print('Db connection closed')

if __name__ == '__main__':
    connect()