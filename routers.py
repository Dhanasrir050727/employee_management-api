from fastapi import APIRouter, HTTPException
from models import PostEmp, PatchEmp, putemp
import controller

router = APIRouter(prefix="/employee", tags=["Employee"])

# GET all employees
@router.get("/")
def get_employees():
    return controller.get_all_employees()

# GET single employee by ID
@router.get("/{emp_id}")
def get_employee(emp_id: int):
    emp = controller.get_employee(emp_id)
    if not emp:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"data": emp}

# POST - add employee using stored procedure
@router.post("/")
def add_employee(emp: PostEmp):
    result = controller.add_employee(emp)
    return {"message": "Employee inserted successfully via SP"}

# DELETE employee by ID
@router.delete("/{emp_id}")
def delete_employee(emp_id: int):
    deleted = controller.delete_employee(emp_id)
    if not deleted:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee deleted successfully", "deleted": deleted}

# PATCH - partial update
@router.patch("/{emp_id}")
def patch_employee(emp_id: int, emp: PatchEmp):
    updated = controller.update_employee(emp_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee updated successfully (PATCH)", "updated": updated}

# PUT - full update
@router.put("/{emp_id}")
def put_employee(emp_id: int, emp: putemp):
    updated = controller.update_employees(emp_id, emp)
    if not updated:
        raise HTTPException(status_code=404, detail="Employee not found")
    return {"message": "Employee updated successfully (PUT)", "updated": updated}
