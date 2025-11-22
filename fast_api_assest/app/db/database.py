import mysql.connector
from mysql.connector import pooling

db_config = {
    "host": "localhost",
    "user": "root",
    "password": "password",
    "database": "asset_db"
}

connection_pool = pooling.MySQLConnectionPool(
    pool_name="asset_pool",
    pool_size=5,
    **db_config
)

def get_db():
    conn = connection_pool.get_connection()
    cursor = conn.cursor(dictionary=True)
    try:
        yield cursor, conn
    finally:
        cursor.close()
        conn.close()
