from exception import system_failure
from fastapi import HTTPException

async def operations_controller(a: int, b: int, age: int, balance: int, withdraw: int):

    try:
        division_result = a / b
    except Exception as exc:
            raise_error(500, 'Unexpected error occurred', exc)

    # try:
    #     if age < 18:
    #         raise
    # except Exception as exc:
    #     return 
 
    # try:
    #     if withdraw > balance:
    #         raise
    # except Exception as exc:
    #     return 
    
    try:
        if a != b:
            raise system_failure
    except Exception:
        raise

    return {
        "status": "SUCCESS",
         "division": division_result
        
    }
