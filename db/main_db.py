import sqlite3
from config import path_db
from db import queries


def init_db():
    conn = sqlite3.connect(path_db)
    cursor = conn.cursor()
    cursor.execute(queries.create_task)
    conn.commit()
    conn.close()

    def add_tasks(task):
        conn = sqlite3.connect(path_db)
        cursor = conn.cursor()
        cursor.execute(queries.insert_task, (task, ))
        conn = commit()
        task_id = cursor.lastrowid
        return task_id
    
    def get_task():
        conn = sqlite3.connect(path_db)