import sqlite3
from datetime import datetime

DB_NAME = "hue_traffic_ai.db"


def init_db():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS USER (
        user_id INTEGER PRIMARY KEY AUTOINCREMENT,
        username TEXT,
        created_at TEXT
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS CHAT_HISTORY (
        history_id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER,
        question TEXT,
        answer TEXT,
        question_type TEXT,
        created_at TEXT,
        FOREIGN KEY(user_id) REFERENCES USER(user_id)
    )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS API_LOG (
        log_id INTEGER PRIMARY KEY AUTOINCREMENT,
        history_id INTEGER,
        api_name TEXT,
        request_data TEXT,
        response_status TEXT,
        created_at TEXT,
        FOREIGN KEY(history_id) REFERENCES CHAT_HISTORY(history_id)
    )
    """)

    conn.commit()
    conn.close()


def create_default_user():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT user_id FROM USER WHERE username=?",
        ("guest",)
    )

    user = cursor.fetchone()

    if user:
        conn.close()
        return user[0]

    cursor.execute("""
    INSERT INTO USER(username, created_at)
    VALUES (?,?)
    """,
    (
        "guest",
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    user_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return user_id


def save_chat_history(
    user_id,
    question,
    answer,
    question_type
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO CHAT_HISTORY(
        user_id,
        question,
        answer,
        question_type,
        created_at
    )
    VALUES(?,?,?,?,?)
    """,
    (
        user_id,
        question,
        answer,
        question_type,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    history_id = cursor.lastrowid

    conn.commit()
    conn.close()

    return history_id


def save_api_log(
    history_id,
    api_name,
    request_data,
    response_status
):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO API_LOG(
        history_id,
        api_name,
        request_data,
        response_status,
        created_at
    )
    VALUES(?,?,?,?,?)
    """,
    (
        history_id,
        api_name,
        request_data,
        response_status,
        datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    ))

    conn.commit()
    conn.close()


# =========================
# CHAT HISTORY
# =========================

def get_recent_chats(limit=10):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        question,
        question_type,
        created_at
    FROM CHAT_HISTORY
    ORDER BY history_id DESC
    LIMIT ?
    """,
    (limit,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


def get_all_chat_history():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        history_id,
        question,
        answer,
        question_type,
        created_at
    FROM CHAT_HISTORY
    ORDER BY history_id DESC
    """)

    rows = cursor.fetchall()

    conn.close()

    return rows


# =========================
# API LOGS
# =========================

def get_recent_api_logs(limit=10):

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute("""
    SELECT
        api_name,
        response_status,
        created_at
    FROM API_LOG
    ORDER BY log_id DESC
    LIMIT ?
    """,
    (limit,)
    )

    rows = cursor.fetchall()

    conn.close()

    return rows


# =========================
# STATISTICS
# =========================

def count_chat_history():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM CHAT_HISTORY"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total
def count_api_logs():

    conn = sqlite3.connect(DB_NAME)
    cursor = conn.cursor()

    cursor.execute(
        "SELECT COUNT(*) FROM API_LOG"
    )

    total = cursor.fetchone()[0]

    conn.close()

    return total