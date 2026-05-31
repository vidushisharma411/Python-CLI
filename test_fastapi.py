from fastapi import FastAPI
from pydantic import BaseModel
import mysql.connector

app = FastAPI()


conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root123",
    database="cli_project"
)

cursor = conn.cursor()

class Customer(BaseModel):
    name: str
    email: str
    phone: int
    company: str



class Task(BaseModel):
    title: str
    customer_id: int
    date: str    


# def greet():
#     print("hello sir ")
# greet()    
# @app.get("/")
# def greet():
#     return {"message": "hello sir"}




@app.post("/customers")
def add_customer(customer: Customer):

    cursor.execute("""
        INSERT INTO CUSTOMERS
        (name, email, phoneNo, company, deleted)
        VALUES (%s, %s, %s, %s, 0)
    """, (
        customer.name,
        customer.email,
        customer.phone,
        customer.company
    ))

    conn.commit()

    return {
        "message": "Customer added successfully",
        "customer_id": cursor.lastrowid
    }


@app.get("/customers/{cid}")
def get_customer(cid: int):

    cursor.execute(
        "SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0",
        (cid,)
    )

    customer = cursor.fetchone()

    if not customer:
        return {"message": "Customer not found"}

    return {
        "id": customer[0],
        "name": customer[1],
        "email": customer[2],
        "phone": customer[3],
        "company": customer[4]
    }


@app.put("/customers/{cid}")
def update_customer(cid: int, customer: Customer):

    cursor.execute(
        "SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0",
        (cid,)
    )

    existing_customer = cursor.fetchone()

    if not existing_customer:
        return {"message": "Customer not found"}

    cursor.execute("""
        UPDATE CUSTOMERS
        SET name=%s, email=%s, phoneNo=%s, company=%s
        WHERE id=%s
    """, (
        customer.name,
        customer.email,
        customer.phone,
        customer.company,
        cid
    ))

    conn.commit()

    return {"message": "Customer updated successfully"}


@app.delete("/customers/{cid}")
def delete_customer(cid: int):

    cursor.execute(
        "SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0",
        (cid,)
    )

    customer = cursor.fetchone()

    if not customer:
        return {"message": "Customer not found"}

    cursor.execute(
        "UPDATE CUSTOMERS SET deleted=1 WHERE id=%s",
        (cid,)
    )

    conn.commit()

    return {"message": "Customer deleted successfully"}

@app.post("/tasks")
def add_task(task: Task):

    cursor.execute(
        "SELECT * FROM CUSTOMERS WHERE id=%s AND deleted=0",
        (task.customer_id,)
    )

    customer = cursor.fetchone()

    if not customer:
        return {"message": "Customer not found"}

    cursor.execute("""
        INSERT INTO TASKS (title, customer_id, date)
        VALUES (%s, %s, %s)
    """, (
        task.title,
        task.customer_id,
        task.date
    ))
    conn.commit()

    return {
        "message": "Task added successfully",
        "task_id": cursor.lastrowid
    }

@app.get("/tasks")
def get_all_tasks():

    cursor.execute("SELECT * FROM TASKS")

    tasks = cursor.fetchall()

    result = []

    for task in tasks:
        result.append({
            "task_id": task[0],
            "title": task[1],
            "customer_id": task[2],
            "date": task[3]
        })

    return result    


@app.get("/customers/{cid}/tasks")
def get_tasks_by_customer(cid: int):

    cursor.execute(
        "SELECT * FROM TASKS WHERE customer_id=%s",
        (cid,)
    )

    tasks = cursor.fetchall()

    if not tasks:
        return {"message": "No tasks found for this customer"}

    result = []

    for task in tasks:
        result.append({
            "task_id": task[0],
            "title": task[1],
            "customer_id": task[2],
            "date": task[3]
        })

    return result