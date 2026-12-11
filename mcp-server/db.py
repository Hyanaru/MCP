"""MySQL helper. Query parameters stay outside the SQL string."""

from datetime import date, datetime
from decimal import Decimal

import mysql.connector
from mysql.connector import Error

from config import DB_HOST, DB_NAME, DB_PASSWORD, DB_PORT, DB_USER


def _plain(value):
    if isinstance(value, (datetime, date)):
        return value.isoformat()
    if isinstance(value, Decimal):
        return int(value) if value == int(value) else float(value)
    return value


def run_query(sql, params=None):
    params = params or []
    connection = mysql.connector.connect(
        host=DB_HOST,
        port=DB_PORT,
        database=DB_NAME,
        user=DB_USER,
        password=DB_PASSWORD,
    )
    try:
        cursor = connection.cursor(dictionary=True)
        cursor.execute(sql, params)
        if not cursor.description:
            connection.commit()
            return []
        return [{key: _plain(value) for key, value in row.items()} for row in cursor.fetchall()]
    except Error:
        connection.rollback()
        raise
    finally:
        connection.close()
