import mysql.connector

from system_status.config import Settings


def get_connection(settings: Settings) -> mysql.connector.MySQLConnection:
    return mysql.connector.connect(
        host=settings.mysql_host,
        port=settings.mysql_port,
        user=settings.mysql_user,
        password=settings.mysql_password,
        database=settings.mysql_database,
        connection_timeout=5,
    )