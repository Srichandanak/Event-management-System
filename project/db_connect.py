import mysql.connector

# Replace with your actual database details
db_config = {
    'user': 'srichandana',  # Your PythonAnywhere username
    'password': 'your_mysql_password',  # Your MySQL password
    'host': 'srichandana.mysql.pythonanywhere-services.com',  # Your MySQL host
    'database': 'srichandana$default'  # Your database name
}

try:
    # Establish a connection to the database
    connection = mysql.connector.connect(**db_config)

    if connection.is_connected():
        print("Successfully connected to the database")

        # You can now perform queries, for example:
        cursor = connection.cursor()
        cursor.execute("SELECT DATABASE();")
        record = cursor.fetchone()
        print("You're connected to database:", record)

except mysql.connector.Error as err:
    print(f"Error: {err}")
finally:
    if connection.is_connected():
        cursor.close()
        connection.close()
        print("Connection closed")
