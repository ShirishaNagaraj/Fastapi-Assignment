from services.user_service import (
    create_user,
    get_user,
    get_users_by_roles,
    delete_user
)

from core.authentication import create_token
from cache import role_cache, permission_cache

from schemas.response import ApiResponse

ADMIN_ROLE_ID = 4


# REGISTER USER

async def register_user(db, current_user, user_id, name, role_id):
    try:
        # Authentication required
        if not current_user:
            return ApiResponse(
                status=False,
                message="Authentication required"
            )

        
        if current_user.get("role_id") != ADMIN_ROLE_ID:
            return ApiResponse(
                status=False,
                message="Only admin can register users"
            )

        await create_user(db, user_id, name, role_id)

        return ApiResponse(
            status=True,
            message="User registered successfully"
        )

    except Exception as e:
        return ApiResponse(
            status=False,
            message=str(e)
        )


# LOGIN USER

async def login_user(db, user_id, role_id):
    try:
        user = await get_user(db, user_id)

        if not user or user.role_id != role_id:
            return ApiResponse(
                status=False,
                message="Invalid user_id or role_id"
            )

        token = create_token(user.user_id, user.role_id)

        return ApiResponse(
            status=True,
            message="Login successful",
            data={
                "token": token,
                "role": role_cache.get(user.role_id)
            }
        )

    except Exception as e:
        return ApiResponse(
            status=False,
            message=str(e)
        )



# LIST USERS (ROLE-BASED ACCESS)

async def list_users(db, current_user):
    try:
        if not current_user:
            return ApiResponse(
                status=False,
                message="Authentication required"
            )

        role_id = current_user["role_id"]
        allowed_roles = permission_cache.get(role_id, [])

        users = await get_users_by_roles(db, allowed_roles)

        return ApiResponse(
            status=True,
            message="Users fetched successfully",
            data=[
                {
                    "user_id": user.user_id,
                    "name": user.name,
                    "role": role_cache.get(user.role_id)
                }
                for user in users
            ]
        )

    except Exception as e:
        return ApiResponse(
            status=False,
            message=str(e)
        )

# DELETE USER (ADMIN ONLY)

async def delete_users(db, current_user, user_id):
    try:
        if not current_user or current_user.get("role_id") != ADMIN_ROLE_ID:
            return ApiResponse(
                status=False,
                message="Only admin can delete users"
            )

        await delete_user(db, user_id)

        return ApiResponse(
            status=True,
            message="User deleted successfully"
        )

    except Exception as e:
        return ApiResponse(
            status=False,
            message=str(e)
        )
