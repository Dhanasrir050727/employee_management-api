
from database import get_db

def get_all_employees():
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employee1")
    data = [dict(row) for row in cur.fetchall()]
    conn.close()
    return data

def get_employee(emp_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("SELECT * FROM employee1 WHERE id=%s", (emp_id,))
    row = cur.fetchone()
    conn.close()
    return dict(row) if row else None


def delete_employee(emp_id: int):
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM employee1 WHERE id=%s RETURNING *", (emp_id,))
    row = cur.fetchone()
    conn.commit()
    conn.close()
    return dict(row) if row else None

def add_employee(emp):
    conn = get_db()
    cur = conn.cursor()
    try:
        cur.execute("CALL public.insert_table(%s, %s, %s, %s)", (emp.id, emp.name, emp.email, emp.j_id))
        conn.commit()
        
        cur.execute("SELECT * FROM employee1 WHERE id=%s", (emp.id,))
        row = cur.fetchone()
        return dict(row)
    except Exception as e:
        print(f"Error: {e}")
        return {"error": str(e)}
    finally:
        conn.close()


def update_employees(emp_id:int,emp):
    conn=get_db()
    cur=conn.cursor()
    cur.execute("update employee1 set name=%s,email=%s,job_id=%s where id=%s returning *",(emp.name,emp.email, emp.j_id,emp_id))
    row=cur.fetchone()
    conn.commit()
    conn.close()
    return dict(row)

def update_employee(emp_id: int, emp):
    conn = get_db()
    cur = conn.cursor()

    query = "UPDATE employee1 SET "
    params = []

    if emp.name:
        query += "name=%s, "
        params.append(emp.name)
    if emp.email:
        query += "email=%s, "
        params.append(emp.email)
    if emp.j_id:
        query += "job_id=%s, "
        params.append(emp.j_id)

    query = query.rstrip(", ")
    query += " WHERE id=%s RETURNING *"
    params.append(emp_id)

    cur.execute(query, params)
    row = cur.fetchone()
    conn.commit()
    conn.close()
    return dict(row) if row else None
