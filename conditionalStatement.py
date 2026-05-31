customers = []

def generate_id():
    number = len(customers) + 1
    customer_id = "23#" + str(number)
    return customer_id

def add_customer():
    name = input("Enter customer name: ")
    email = input("Enter customer email: ")
    company = input("Enter company name: ")
    cid = generate_id()
    customer = {
        "id": generate_id(),
        "name": name,
        "email": email,
        "company": company
    }

    customers.append(customer)
    print("Customer added successfully!")
    print("Generated ID:", cid)

def view_customers():
    if len(customers) == 0:
        print("No customers available.")
        return

    print("\nCustomer List:")
    for customer in customers:
        print(
            "ID:", customer["id"],
            "| Name:", customer["name"],
            "| Email:", customer["email"],
            "| Company:", customer["company"]
        )

def check_customer():
    cid = input("Enter customer ID: ")

    for customer in customers:
        if customer["id"] == cid:
            print("\nCustomer found:")
            print("Name:", customer["name"])
            print("Email:", customer["email"])
            print("Company:", customer["company"])
            return

    print("Customer not found.")

while True:
    print("\n----- MENU -----")
    print("1. Add Customer")
    print("2. View Customers")
    print("3. Check Customer")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_customer()
    elif choice == "2":
        view_customers()
    elif choice == "3":
        check_customer()
    elif choice == "4":
        print("Program closed.")
        break
    else:
        print("Invalid choice, try again.")