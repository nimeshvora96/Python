import pymysql.cursors
import os
from dotenv import load_dotenv
from fastapi import HTTPException

load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")
DB_NAME = os.getenv("DB_NAME")

def get_db_connection():
    try:
        conn = pymysql.connect(
            host=DB_HOST,
            user=DB_USER,
            password=DB_PASSWORD,
            database=DB_NAME,
            cursorclass=pymysql.cursors.DictCursor
        )
        print("Connected to DB")  
        return conn
    except Exception as e:
        print("DB connection failed:", e)
        raise HTTPException(status_code=500, detail="Database connection failed.")

