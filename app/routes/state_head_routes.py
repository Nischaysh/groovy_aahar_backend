from fastapi import APIRouter, Body
from app.database.mongodb import employee_collection, designation_collection

router = APIRouter(prefix="/state-head", tags=["State Heads"])


@router.post("/get")
async def get_state_head(payload: dict = Body(...)):

    state = payload.get("state")

    if not state:
        return {"success": False, "message": "State is required"}

    # Step 1: Fetch STATE_HEAD designation ID
    designation = await designation_collection.find_one({
        "code": "STATE_HEAD",
        "isActive": True
    })

    if not designation:
        return {"success": False, "message": "State Head designation not found"}

    designation_id = designation["_id"]

    # Step 2: Find employees with that designation and state
    query = {
        "workingStates": {"$in": [state]},
        "appdesignationId": designation_id,
        "isDeleted": False
    }

    data = []

    async for emp in employee_collection.find(query):

        data.append({
            "state": state,
            "name": emp.get("fullName"),
            "phone": emp.get("phone"),
            "email": emp.get("email")
        })

    return {
        "success": True,
        "count": len(data),
        "data": data
    }