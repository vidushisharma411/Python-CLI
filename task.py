import uuid
customers = []

name = input("Enter name: ")
contact = input("Enter contact: ")
company = input("Enter company: ")
Email = input("Enter email ")

customer = {
    "id": str(uuid.uuid4()),
    "name": name,
    "contact": contact,
    "Email": Email,
    "company": company
}

customers.append(customer)

print(customers)
 