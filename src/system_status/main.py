import sys

import mysql.connector

from system_status.config import Settings
from system_status.database import get_connection
from system_status.menu import run_menu


def main() -> int:
    try:
        settings = Settings.from_env()
        connection = get_connection(settings)
        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT 1")
                cursor.fetchone()
        finally:
            connection.close()

        print("MySQL connection successful.")
        return run_menu(settings)

    except (ValueError, mysql.connector.Error) as error:
        print(f"MySQL connection failed: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())