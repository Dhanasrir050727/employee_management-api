CREATE OR REPLACE PROCEDURE public.insert_table(
    emp_id INTEGER,
    emp_name VARCHAR,
    emp_email VARCHAR,
    emp_job_id INTEGER
)
LANGUAGE plpgsql
AS $$
BEGIN
    INSERT INTO employee1 (id, name, email, job_id) 
    VALUES (emp_id, emp_name, emp_email, emp_job_id);
    INSERT INTO employees (emp_id, emp_name, email, job_id) 
    VALUES (emp_id, emp_name, emp_email, emp_job_id);
END;
$$;
