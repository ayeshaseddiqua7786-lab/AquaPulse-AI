"""Lightweight SQLite persistence for the challenge demonstration."""

import sqlite3
from pathlib import Path
from typing import Dict, Iterable, List, Optional


DB_PATH = Path(__file__).resolve().parents[1] / "aquapulse.db"


def get_connection() -> sqlite3.Connection:
    connection = sqlite3.connect(DB_PATH)
    connection.row_factory = sqlite3.Row
    return connection


def initialize_database() -> None:
    with get_connection() as connection:
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS community_reports (
                id TEXT PRIMARY KEY,
                report_type TEXT NOT NULL,
                location TEXT NOT NULL,
                description TEXT NOT NULL,
                attachment_name TEXT,
                status TEXT NOT NULL,
                created_at TEXT NOT NULL,
                reporter TEXT NOT NULL
            )
            """
        )
        connection.execute(
            """
            CREATE TABLE IF NOT EXISTS future_simulations (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                inputs_json TEXT NOT NULL,
                result_json TEXT NOT NULL,
                created_at TEXT NOT NULL
            )
            """
        )
        connection.commit()


def insert_report(report: Dict[str, object]) -> None:
    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO community_reports
            (id, report_type, location, description, attachment_name, status, created_at, reporter)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (
                report["id"],
                report["type"],
                report["location"],
                report["description"],
                report.get("attachment_name"),
                report["status"],
                report["created_at"],
                report["reporter"],
            ),
        )
        connection.commit()


def list_reports() -> List[Dict[str, object]]:
    with get_connection() as connection:
        rows = connection.execute(
            "SELECT * FROM community_reports ORDER BY rowid DESC"
        ).fetchall()
    return [
        {
            "id": row["id"],
            "type": row["report_type"],
            "location": row["location"],
            "description": row["description"],
            "attachment_name": row["attachment_name"],
            "status": row["status"],
            "created_at": row["created_at"],
            "reporter": row["reporter"],
        }
        for row in rows
    ]


def insert_future_simulation(inputs: Dict[str, object], result: Dict[str, object]) -> None:
    import json
    from datetime import datetime, timezone

    with get_connection() as connection:
        connection.execute(
            """
            INSERT INTO future_simulations
            (inputs_json, result_json, created_at)
            VALUES (?, ?, ?)
            """,
            (
                json.dumps(inputs),
                json.dumps(result),
                datetime.now(timezone.utc).isoformat(),
            ),
        )
        connection.commit()


def list_future_simulations(limit: int = 3) -> List[Dict[str, object]]:
    import json

    with get_connection() as connection:
        rows = connection.execute(
            """
            SELECT id, inputs_json, result_json, created_at
            FROM future_simulations
            ORDER BY id DESC
            LIMIT ?
            """,
            (limit,),
        ).fetchall()
    items: List[Dict[str, object]] = []
    for row in rows:
        try:
            inputs = json.loads(row["inputs_json"])
            result = json.loads(row["result_json"])
        except (TypeError, json.JSONDecodeError):
            continue
        items.append({
            "id": row["id"],
            "created_at": row["created_at"],
            "inputs": inputs,
            "horizon": result.get("horizon"),
            "formula_notice": result.get("formula_notice"),
            "scenarios": result.get("scenarios"),
            "comparison": result.get("comparison"),
        })
    return items


def update_report_status(report_id: str, status: str) -> Optional[Dict[str, object]]:
    with get_connection() as connection:
        cursor = connection.execute(
            "UPDATE community_reports SET status = ? WHERE id = ?",
            (status, report_id),
        )
        connection.commit()
        if cursor.rowcount == 0:
            return None
    return next((report for report in list_reports() if report["id"] == report_id), None)
