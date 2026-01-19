from sqlalchemy import text


async def get_user(db, user_id):
    try:
        result = await db.execute(
            text("SELECT user_id, name, role_id FROM user WHERE user_id = :uid"),
            {"uid": user_id}
        )
        return result.fetchone()
    except Exception:
        return None



async def create_user(db, user_id, name, role_id):
    try:
        await db.execute(
            text("""
                INSERT INTO user (user_id, name, role_id)
                VALUES (:uid, :name, :rid)
            """),
            {
                "uid": user_id,
                "name": name,
                "rid": role_id
            }
        )
        await db.commit()
    except Exception as e:
        raise Exception(str(e))


async def get_users_by_roles(db, roles):
    try:
        if not roles:
            return []

        query = text("""
            SELECT user_id, name, role_id
            FROM user
            WHERE role_id IN :roles
        """)

        result = await db.execute(
            query,
            {"roles": tuple(roles)}
        )
        return result.fetchall()

    except Exception:
        return []


async def delete_user(db, user_id):
    try:
        await db.execute(
            text("DELETE FROM user WHERE user_id = :uid"),
            {"uid": user_id}
        )
        await db.commit()
    except Exception as e:
        raise Exception(str(e))

