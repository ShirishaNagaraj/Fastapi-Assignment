from fastapi import HTTPException
from cache import permission_cache

def check_permission(current_role, target_role):
    try:
        if target_role not in permission_cache.get(current_role, []):
            raise HTTPException(status_code=403, detail="Access denied")
    except Exception as e:
        raise HTTPException(status_code=403, detail=str(e))
