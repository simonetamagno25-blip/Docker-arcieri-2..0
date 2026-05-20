import mysql.connector
from flask import Blueprint

db_test = Blueprint("db_test", __name__)

@db_test.get("/test-db")
def test_db():
    try:
        conn = mysql.connector.connect(
            host="db",
            user="root",
            password="root",
            database="arcieri"
        )
        return "DB OK"
    except Exception as e:
        return str(e)
# Per verficare il database -> http://localhost:8000/test-db