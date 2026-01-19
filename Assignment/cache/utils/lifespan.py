from contextlib import asynccontextmanager
from sqlalchemy import text
from database import AsyncSessionLocal
from cache import role_cache, permission_cache

@asynccontextmanager
async def lifespan(app):
    try:
        print("Server starting")

        async with AsyncSessionLocal() as db:
            print("DB session created")

            # Load roles
            roles = await db.execute(
                text("SELECT role_id, role_name FROM role")
            )
            role_cache.clear()
            for role in roles.fetchall():
                role_cache[role.role_id] = role.role_name

            
            permissions = await db.execute(
                text("SELECT role_id, access_role_id FROM permission_access")
            )
            permission_cache.clear()
            for permission in permissions.fetchall():
                permission_cache.setdefault(permission.role_id, []).append(permission.access_role_id)

            print("Role cache loaded:", role_cache)
            print("Permission cache loaded:", permission_cache)

        yield

    except Exception as e:
        print("Startup error:", e)
        yield
