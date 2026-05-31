
import json
import os

FILE_NAME = "customers.json"
TASK_FILE = "tasks.json"

def taskjson():
    if os.path.exists(TASK_FILE):
        with open(TASK_FILE, "r") as task:
            return json.load(task)
    return []

def savetask():
    with open(TASK_FILE, "w") as task:
        json.dump(tasks, task)

def customerData():
    if os.path.exists(FILE_NAME):
        with open(FILE_NAME, "r") as file:
            return json.load(file)
    return []

def saveCustomers():
    with open(FILE_NAME, "w") as file:
        json.dump(customers, file)

customers = customerData()
tasks = taskjson()

def generateCustomerId():
    return "23#100" + str(len(customers) + 1)

def generateTaskId(cid):
    count = len([t for t in tasks if t["customer_id"] == cid])
    return f"{cid}-T{count + 1}"

def addCustomer():
    customer = {
        "id": generateCustomerId(),
        "name": input("Enter customer name: "),
        "email": input("Enter email: "),
        "phoneNo": input("Enter phone number: "),
        "company": input("Enter company name: ")
    }
    customers.append(customer)
    saveCustomers()
    print("Customer added successfully!")
    print("Customer ID:", customer["id"])

def checkCustomer():
    cid = input("Enter customer ID: ")
    for customer in customers:
        if customer["id"] == cid:
            print("Customer Found:")
            print(customer)
            choice = input("Do you want to view tasks? (yes/no): ").lower()
            if choice == "yes":
                found = False
                for task in tasks:
                    if task["customer_id"] == cid:
                        print("Task ID:", task["task_id"])
                        found = True
                if not found:
                    print("No tasks available.")
                    return
                tid = input("Enter Task ID to view details: ")
                for task in tasks:
                    if task["task_id"] == tid:
                        print("Task Details")
                        print("Task ID:", task["task_id"])
                        print("Title:", task["title"])
                        print("Date:", task["date"])
                        return
                print("Task not found.")
            return
    print("Customer does not exist")

def deleteCustomer():
    cid = input("Enter customer ID to delete: ")
    for customer in customers:
        if customer["id"] == cid:
            customers.remove(customer)
            saveCustomers()
            global tasks
            tasks = [t for t in tasks if t["customer_id"] != cid]
            savetask()
            print("Customer deleted successfully!")
            return
    print("Customer not found")

def updateCustomer():
    cid = input("Enter customer ID: ")
    for customer in customers:
        if customer["id"] == cid:
            newName = input("New name: ")
            newEmail = input("New email: ")
            newPhone = input("New phone: ")
            newCompany = input("New company: ")
            if newName:
                customer["name"] = newName
            if newEmail:
                customer["email"] = newEmail
            if newPhone:
                customer["phoneNo"] = newPhone
            if newCompany:
                customer["company"] = newCompany
            saveCustomers()
            print("Customer updated successfully!")
            return
    print("Customer does not exist")

def addTask():
    cid = input("Enter customer ID: ")
    for customer in customers:
        if customer["id"] == cid:
            task = {
                "task_id": generateTaskId(cid),
                "customer_id": cid,
                "title": input("Task title (Call/Meeting/etc): "),
                "date": input("Task date: ")
            }
            tasks.append(task)
            savetask()
            print("Task added successfully!")
            print("Task ID:", task["task_id"])
            return
    print("Customer not found")

def viewAllTasks():
    if not tasks:
        print("No tasks available.")
        return
    for task in tasks:
        print("Task ID:", task["task_id"])
        print("Customer ID:", task["customer_id"])
        print("Title:", task["title"])
        print("Date:", task["date"])


def viewTaskByCustomerId():
    cid = input("Enter customer ID: ")
    for task in tasks:
        if task["customer_id"] == cid:
            print("Task ID:", task["task_id"])
            print("Title:", task["title"])
            print("Date:", task["date"])
            return
    print("No tasks found")



while True:
    print("1. Add Customer")
    print("2. Check Customer")
    print("3. Delete Customer")
    print("4. Update Customer")
    print("5. Add Task")
    print("6. View All Tasks")
    print("7. View Task by Customer ID:")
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
     viewTaskByCustomerId()
    elif choice == "8":
        print("Exiting program...")
        break
    else:
        print("Invalid input")