import sqlite3
import json
import os
from datetime import datetime

DB_PATH = "data/alert_fatigue.db"

def get_db_connection():
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = get_db_connection()
    c = conn.cursor()
    c.execute('''
        CREATE TABLE IF NOT EXISTS analysts (
            analyst_id TEXT PRIMARY KEY,
            experience_level INTEGER,
            alerts_per_minute REAL,
            avg_response_time_sec REAL,
            decision_error_count INTEGER,
            context_switch_level REAL,
            shift_duration_hours REAL,
            cli_score REAL,
            fatigue_state TEXT,
            explanation TEXT,
            recommendation TEXT,
            timestamp TEXT
        )
    ''')
    conn.commit()
    conn.close()

def get_analyst(analyst_id: str):
    conn = get_db_connection()
    analyst = conn.execute('SELECT * FROM analysts WHERE analyst_id = ?', (analyst_id,)).fetchone()
    conn.close()
    return analyst

def save_analyst_result(data: dict):
    conn = get_db_connection()
    try:
        conn.execute('''
            INSERT INTO analysts (
                analyst_id, experience_level, alerts_per_minute, avg_response_time_sec,
                decision_error_count, context_switch_level, shift_duration_hours,
                cli_score, fatigue_state, explanation, recommendation, timestamp
            ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            data['analyst_id'],
            data['experience_level'],
            data['alerts_per_minute'],
            data['avg_response_time_sec'],
            data['decision_error_count'],
            data['context_switch_level'],
            data['shift_duration_hours'],
            data['cli_score'],
            data['fatigue_state'],
            data['explanation'],
            json.dumps(data['recommendation']),
            datetime.now().isoformat()
        ))
        conn.commit()
    finally:
        conn.close()

def get_all_analysts():
    conn = get_db_connection()
    analysts = conn.execute('SELECT * FROM analysts ORDER BY timestamp DESC').fetchall()
    conn.close()
    return [dict(ix) for ix in analysts]
