import sqlite3
import json
from datetime import datetime, timedelta
from config import DATABASE_URL
from typing import List, Optional

def init_db():
    conn = sqlite3.connect(DATABASE_URL)
    with open('schema.sql', 'r') as f:
        conn.executescript(f.read())
    conn.close()

def get_db_connection():
    return sqlite3.connect(DATABASE_URL)

def check_availability(start_time: str) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    end_time = (datetime.fromisoformat(start_time) + timedelta(hours=1)).isoformat()
    cursor.execute("""
        SELECT COUNT(*) FROM bookings
        WHERE status = 'active' AND start_time < ? AND ? < (datetime(start_time, '+1 hour'))
    """, (end_time, start_time))
    count = cursor.fetchone()[0]
    conn.close()
    return count == 0

def create_booking(user_id: str, start_time: str) -> bool:
    if not check_availability(start_time):
        return False
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("INSERT INTO bookings (user_id, start_time) VALUES (?, ?)", (user_id, start_time))
    conn.commit()
    conn.close()
    return True

def get_user_bookings(user_id: str) -> List[dict]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT id, start_time FROM bookings WHERE user_id = ? AND status = 'active'", (user_id,))
    rows = cursor.fetchall()
    conn.close()
    return [{"id": row[0], "start_time": row[1]} for row in rows]

def cancel_booking(user_id: str, booking_id: int) -> bool:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("UPDATE bookings SET status = 'cancelled' WHERE id = ? AND user_id = ?", (booking_id, user_id))
    conn.commit()
    success = cursor.rowcount > 0
    conn.close()
    return success

def get_conversation_state(user_id: str) -> Optional[dict]:
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT state, context_json FROM conversation_state WHERE user_id = ?", (user_id,))
    row = cursor.fetchone()
    conn.close()
    if row:
        return {"state": row[0], "context": json.loads(row[1]) if row[1] else {}}
    return None

def set_conversation_state(user_id: str, state: str, context: dict = None):
    conn = get_db_connection()
    cursor = conn.cursor()
    context_json = json.dumps(context) if context else None
    cursor.execute("""
        INSERT OR REPLACE INTO conversation_state (user_id, state, context_json)
        VALUES (?, ?, ?)
    """, (user_id, state, context_json))
    conn.commit()
    conn.close()

def clear_conversation_state(user_id: str):
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM conversation_state WHERE user_id = ?", (user_id,))
    conn.commit()
    conn.close()