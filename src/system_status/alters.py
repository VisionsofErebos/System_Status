from typing import Any

from system_status.config import Settings
from system_status.database import get_connection


def add_alter(
    settings: Settings,
    name: str,
    pronouns: str,
    info: str,
    fronting: bool,
) -> int:
    """Insert an Alter and return its generated ID."""
    connection = get_connection(settings)
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                INSERT INTO Alters (Name, Pronouns, Info, Fronting)
                VALUES (%s, %s, %s, %s)
                """,
                (name, pronouns, info, fronting),
            )
            alter_id = int(cursor.lastrowid)

        connection.commit()
        return alter_id
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def get_alter(settings: Settings, alter_id: int) -> dict[str, Any] | None:
    """Fetch one Alter by ID."""
    connection = get_connection(settings)
    try:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(
                "SELECT ID, Name, Pronouns, Info, Fronting FROM Alters WHERE ID = %s",
                (alter_id,),
            )
            return cursor.fetchone()
    finally:
        connection.close()


def list_alters(settings: Settings) -> list[dict[str, Any]]:
    """Fetch all Alters, ordered by ID."""
    connection = get_connection(settings)
    try:
        with connection.cursor(dictionary=True) as cursor:
            cursor.execute(
                "SELECT ID, Name, Pronouns, Info, Fronting FROM Alters ORDER BY ID"
            )
            return cursor.fetchall()
    finally:
        connection.close()



def update_alter(
    settings: Settings,
    alter_id: int,
    name: str,
    pronouns: str,
    info: str,
    fronting: bool,
) -> bool:
    """Update an Alter; returns True if the row changed."""
    connection = get_connection(settings)
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                UPDATE Alters
                SET Name = %s, Pronouns = %s, Info = %s, Fronting = %s
                WHERE ID = %s
                """,
                (name, pronouns, info, fronting, alter_id),
            )
            changed = cursor.rowcount > 0

        connection.commit()
        return changed
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def set_fronting_status(
    settings: Settings,
    alter_id: int,
    fronting: bool,
) -> bool:
    """Set an Alter's fronting status; return whether the row changed."""
    connection = get_connection(settings)
    try:
        with connection.cursor() as cursor:
            cursor.execute(
                "UPDATE Alters SET Fronting = %s WHERE ID = %s",
                (fronting, alter_id),
            )
            changed = cursor.rowcount > 0

        connection.commit()
        return changed
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()


def delete_alter(settings: Settings, alter_id: int) -> bool:
    """Delete an Alter; returns True if a row was deleted."""
    connection = get_connection(settings)
    try:
        with connection.cursor() as cursor:
            cursor.execute("DELETE FROM Alters WHERE ID = %s", (alter_id,))
            deleted = cursor.rowcount > 0

        connection.commit()
        return deleted
    except Exception:
        connection.rollback()
        raise
    finally:
        connection.close()