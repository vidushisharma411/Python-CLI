import mysql.connector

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

        cursor.execute("INSERT INTO CUSTOMERS (name, email, phoneNo, company, deleted) VALUES (%s, %s, %s, %s, 0)",
                       (name, email, phone, company))
        conn.commit()

        print("Customer added successfully!")
        print("Customer ID:", cursor.lastrowid)

    except Exception as e:
        print("Error:", e)


def checkCustomer():
    try:
        cid = input("Enter customer ID: ")

        cursor.execute("SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0", (cid,))
        customer = cursor.fetchone()

        if customer:
            print("Customer Found:")
            print("ID:", customer[0])
            print("Name:", customer[1])
            print("Email:", customer[2])
            print("Phone:", customer[3])
            print("Company:", customer[4])

            choice = input("Do you want to view tasks? (yes/no): ").lower()

            if choice == "yes":
                cursor.execute("SELECT * FROM TASKS WHERE customer_id=%s", (cid,))
                tasks = cursor.fetchall()

                if tasks:
                    for t in tasks:
                        print("Task ID:", t[0])

                    tid = input("Enter Task ID: ")

                    for t in tasks:
                        if str(t[0]) == tid:
                            print("Task Details")
                            print("Task ID:", t[0])
                            print("Title:", t[1])
                            print("Date:", t[3])
                            return

                    print("Task not found")
                else:
                    print("No tasks available")
        else:
            print("Customer not found")

    except Exception as e:
        print("Error:", e)


def updateCustomer():
    try:
        cid = input("Enter customer ID: ")

        cursor.execute("SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0", (cid,))
        if cursor.fetchone():
            newName = input("New name: ")
            newEmail = input("New email: ")
            newPhone = input("New phone: ")
            newCompany = input("New company: ")

            cursor.execute("UPDATE CUSTOMERS SET name=%s, email=%s, phoneNo=%s, company=%s WHERE id=%s",
                           (newName, newEmail, newPhone, newCompany, cid))
            conn.commit()

            print("Customer updated successfully!")
        else:
            print("Customer not found")

    except Exception as e:
        print("Error:", e)


def deleteCustomer():
    try:
        cid = input("Enter customer ID: ")

        cursor.execute("SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0", (cid,))
        if cursor.fetchone():
            cursor.execute("UPDATE CUSTOMERS SET deleted=1 WHERE id=%s", (cid,))
            conn.commit()
            print("Customer deleted successfully!")
        else:
            print("Customer not found")

    except Exception as e:
        print("Error:", e)


def addTask():
    try:
        cid = input("Enter customer ID: ")

        cursor.execute("SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0", (cid,))
        if cursor.fetchone():
            title = input("Task title: ")
            date = input("Task date: ")

            cursor.execute("INSERT INTO TASKS (title, customer_id, date) VALUES (%s, %s, %s)",
                           (title, cid, date))
            conn.commit()

            print("Task added successfully!")
            print("Task ID:", cursor.lastrowid)
        else:
            print("Customer not found")

    except Exception as e:
        print("Error:", e)


def viewAllTasks():
    try:
        cursor.execute("SELECT * FROM TASKS")
        tasks = cursor.fetchall()

        if tasks:
            for t in tasks:
                print("Task ID:", t[0])
                print("Customer ID:", t[2])
                print("Title:", t[1])
                print("Date:", t[3])
        else:
            print("No tasks available")

    except Exception as e:
        print("Error:", e)


def viewTasksByCustomer():
    try:
        cid = input("Enter customer ID: ")

        cursor.execute("SELECT * FROM TASKS WHERE customer_id=%s", (cid,))
        tasks = cursor.fetchall()

        if tasks:
            for t in tasks:
                print("Task ID:", t[0])
                print("Title:", t[1])
                print("Date:", t[3])
        else:
            print("No tasks found")

    except Exception as e:
        print("Error:", e)


while True:
    print("1. Add Customer")
    print("2. Check Customer")
    print("3. Delete Customer")
    print("4. Update Customer")
    print("5. Add Task")
    print("6. View All Tasks")
    print("7. View Tasks By Customer")
    print("8. Exit")

    choice = input("Enter your choice: ")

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
        print("Exiting...")
        break
    else:
        print("Invalid input")

cursor.close()
conn.close()