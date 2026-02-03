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
