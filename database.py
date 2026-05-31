import mysql.connector
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123"
)

if conn.is_connected():
    print("MySQL is successfully connected" )

cursor = conn.cursor()

# Database banao
cursor.execute("CREATE DATABASE IF NOT EXISTS cli_project")
cursor.execute("USE cli_project")

cursor.execute("""
CREATE TABLE IF NOT EXISTS CUSTOMERS(
               id INT AUTO_INCREMENT PRIMARY KEY,
               name VARCHAR(100),
               email VARCHAR(100),
               phoneNo VARCHAR(15),
               company VARCHAR(50)
               )
               """)


cursor.execute("""
CREATE TABLE IF NOT EXISTS TASKS(
               task_id INT AUTO_INCREMENT PRIMARY KEY,
               title VARCHAR(100),
               customer_id INT,
               date VARCHAR(20),
               FOREIGN KEY (customer_id) REFERENCES CUSTOMERS(id)
               )

               """)
print("Table has been created")


conn.commit()
cursor.close()
conn.close()
             

