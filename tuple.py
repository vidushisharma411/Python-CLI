import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="cli_project"
)

cursor = conn.cursor()

def addCustomer():
    try:
        name = input("Enter customer name: ")
        email = input("Enter email: ")
        phone = input("Enter phone number: ")
        company = input("Enter company name: ")

        cursor.execute("""
            INSERT INTO CUSTOMERS (name, email, phoneNo, company)
            VALUES (%s, %s, %s, %s)
        """, (name, email, phone, company))
        conn.commit()
        print("Customer added successfully!")
        print("Customer ID:", cursor.lastrowid)
    except mysql.connector.Error as e:
        print("Error adding customer:", e)

def checkCustomer():
    try:
        cid = input("Enter customer ID: ")
        cursor.execute("SELECT id, name, email, phoneNo, company FROM CUSTOMERS WHERE id=%s", (cid,))
        customer = cursor.fetchone()
        if customer:
            print("Customer Found:", {
                "id": customer[0],
                "name": customer[1],
                "email": customer[2],
                "phoneNo": customer[3],
                "company": customer[4]
            })
            choice = input("Do you want to view tasks? (yes/no): ").lower()
            if choice == "yes":
                cursor.execute("SELECT task_id, title, date FROM TASKS WHERE customer_id=%s", (cid,))
                tasks = cursor.fetchall()
                if tasks:
                    for t in tasks:
                        print("Task ID:", t[0])
                    tid = input("Enter Task ID to view details: ")
                    for t in tasks:
                        if str(t[0]) == tid:
                            print("Task Details:")
                            print("Task ID:", t[0])
                            print("Title:", t[1])
                            print("Date:", t[2])
                            return
                    print("Task not found.")
                else:
                    print("No tasks available.")
        else:
            print("Customer does not exist")
    except mysql.connector.Error as e:
        print("Error fetching customer:", e)

def updateCustomer():
    try:
        cid = input("Enter customer ID: ")
        cursor.execute("SELECT id FROM CUSTOMERS WHERE id=%s", (cid,))
        if cursor.fetchone():
            newName = input("New name: ")
            newEmail = input("New email: ")
            newPhone = input("New phone: ")
            newCompany = input("New company: ")

            cursor.execute("""
                UPDATE CUSTOMERS SET 
                name = COALESCE(NULLIF(%s,''), name),
                email = COALESCE(NULLIF(%s,''), email),
                phoneNo = COALESCE(NULLIF(%s,''), phoneNo),
                company = COALESCE(NULLIF(%s,''), company)
                WHERE id=%s
            """, (newName, newEmail, newPhone, newCompany, cid))
            conn.commit()
            print("Customer updated successfully!")
        else:
            print("Customer does not exist")
    except mysql.connector.Error as e:
        print("Error updating customer:", e)

def deleteCustomer():
    try:
        cid = input("Enter customer ID to delete: ")
        cursor.execute("SELECT id FROM CUSTOMERS WHERE id=%s", (cid,))
        if cursor.fetchone():
            cursor.execute("DELETE FROM CUSTOMERS WHERE id=%s", (cid,))
            conn.commit()
            print("Customer deleted successfully!")
        else:
            print("Customer not found")
    except mysql.connector.Error as e:
        print("Error deleting customer:", e)

def addTask():
    try:
        cid = input("Enter customer ID: ")
        cursor.execute("SELECT id FROM CUSTOMERS WHERE id=%s", (cid,))
        if cursor.fetchone():
            title = input("Task title (Call/Meeting/etc): ")
            date = input("Task date: ")
            cursor.execute("""
                INSERT INTO TASKS (title, customer_id, date)
                VALUES (%s, %s, %s)
            """, (title, cid, date))
            conn.commit()
            print("Task added successfully!")
            print("Task ID:", cursor.lastrowid)
        else:
            print("Customer not found")
    except mysql.connector.Error as e:
        print("Error adding task:", e)

def viewAllTasks():
    try:
        cursor.execute("SELECT task_id, customer_id, title, date FROM TASKS")
        tasks = cursor.fetchall()
        if tasks:
            for t in tasks:
                print("Task ID:", t[0])
                print("Customer ID:", t[1])
                print("Title:", t[2])
                print("Date:", t[3])
        else:
            print("No tasks available.")
    except mysql.connector.Error as e:
        print("Error fetching tasks:", e)

def viewTasksByCustomer():
    try:
        cid = input("Enter customer ID: ")
        cursor.execute("SELECT task_id, title, date FROM TASKS WHERE customer_id=%s", (cid,))
        tasks = cursor.fetchall()
        if tasks:
            for t in tasks:
                print("Task ID:", t[0])
                print("Title:", t[1])
                print("Date:", t[2])
        else:
            print("No tasks found for this customer.")
    except mysql.connector.Error as e:
        print("Error fetching tasks:", e)

# -------------------------------
# Main CLI Loop
# -------------------------------

while True:
    print("\n1. Add Customer")
    print("2. Check Customer")
    print("3. Delete Customer")
    print("4. Update Customer")
    print("5. Add Task")
    print("6. View All Tasks")
    print("7. View Tasks By Customer")
    print("8. Exit")

    try:
        choice = input("Enter your choice: ")
    except KeyboardInterrupt:
        print("\nExiting...")
        break

    if choice == "1":
        addCustomer()
    elif choice == "2":
        checkCustomer()
    elif choice == "3":
        deleteCustomer()
    elif choice == "4":
        updateCustomer()
    elif choice == "5":
        addTask()
    elif choice == "6":
        viewAllTasks()
    elif choice == "7":
        viewTasksByCustomer()
    elif choice == "8":
        print("Exiting program...")
        break
    else:
        print("Invalid input")

# -------------------------------
# Cleanup
# -------------------------------
cursor.close()
conn.close()