from database import get_db

# Your procedure SQL here
procedure_sql = """
CREATE OR REPLACE PROCEDURE public.insert_table(
    IN P_id INTEGER,
    IN P_name TEXT,
    IN P_email TEXT,
    IN P_j_id INTEGER
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO employee1 (id, name, email, job_id)
    VALUES (P_id, P_name, P_email, P_j_id);

    INSERT INTO employees (emp_id, emp_name, email, job_id)
    VALUES (P_id, P_name, P_email, P_j_id);
END;
$$;
"""

conn = get_db()
cur = conn.cursor()
cur.execute(procedure_sql)
conn.commit()
conn.close()
print("Procedure created!")