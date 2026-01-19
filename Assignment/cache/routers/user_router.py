from fastapi import APIRouter, Depends, HTTPException
from database import get_db
from core.authentication import get_current_user
from controllers.user_controller import (
    register_user,
    login_user,
    list_users,
    delete_users
)

router = APIRouter(
    prefix="",
    tags=["User"]
)


@router.post("/login")
async def login_api(
    user_id: int,
    role_id: int,
    db=Depends(get_db)
):
    return await login_user(
        db=db,
        user_id=user_id,
        role_id=role_id
    )


@router.post("/register")
async def register_user_api(
    user_id: int,
    name: str,
    role_id: int,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return await register_user(
        db=db,
        current_user=current_user,
        user_id=user_id,
        name=name,
        role_id=role_id
    )

@router.get("/users")
async def get_users_api(
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return await list_users(
        db=db,
        current_user=current_user
    )


@router.delete("/user/{user_id}")
async def delete_user_api(
    user_id: int,
    db=Depends(get_db),
    current_user: dict = Depends(get_current_user)
):
    return await delete_users(
        db=db,
        current_user=current_user,
        user_id=user_id
    )
