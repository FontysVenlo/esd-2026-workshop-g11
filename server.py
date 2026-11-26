import os
from typing import Literal

import psycopg
from psycopg.rows import dict_row
from mcp.server import MCPServer

# Initialize MCPServer
mcp = MCPServer("fontys-mcp")

# Database connection string, set in docker-compose.yml
DATABASE_URL = os.environ["DATABASE_URL"]


def connect():
    # Rows come back as dicts, e.g. {"id": 1, "name": "Jennifer"}
    return psycopg.connect(DATABASE_URL, row_factory=dict_row)


@mcp.tool()
def get_schedule(student_id: int) -> dict:
    """Get the weekly class schedule of a student."""
    with connect() as conn:
        student = conn.execute(
            "SELECT id, name FROM students WHERE id = %s",
            (student_id,),
        ).fetchone()
        if student is None:
            raise ValueError(f"Student {student_id} not found")

        classes = conn.execute(
            """
            SELECT id, class_name, day, to_char(time, 'HH24:MI') AS time
            FROM classes
            WHERE student_id = %s
            ORDER BY array_position(ARRAY['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday'], day), time
            """,
            (student_id,),
        ).fetchall()

    return {"student": student["name"], "classes": classes}


@mcp.tool()
def add_class(
    student_id: int,
    class_name: str,
    day: Literal["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
    time: str,
) -> dict:
    """Add a class to a student's schedule. Time is in HH:MM format, e.g. 09:00."""
    # Changes are saved (committed) when the with block ends
    with connect() as conn:
        student = conn.execute(
            "SELECT id FROM students WHERE id = %s",
            (student_id,),
        ).fetchone()
        if student is None:
            raise ValueError(f"Student {student_id} not found")

        new_class = conn.execute(
            """
            INSERT INTO classes (student_id, class_name, day, time)
            VALUES (%s, %s, %s, %s)
            RETURNING id, class_name, day, to_char(time, 'HH24:MI') AS time
            """,
            (student_id, class_name, day, time),
        ).fetchone()

    return new_class


@mcp.tool()
def remove_class(student_id: int, class_id: int) -> str:
    """Remove a class from a student's schedule."""
    # TODO 1: Check that the class belongs to the student.
    #         Hint: SELECT ... FROM classes WHERE id = %s AND student_id = %s
    #         If nothing is found, raise a ValueError (see get_schedule).
    # TODO 2: Delete the class with a DELETE query.
    # TODO 3: Return a message saying which class was removed.
    return "not implemented yet"


if __name__ == "__main__":
    # Start the server on http://localhost:8000/mcp
    mcp.run(transport="streamable-http", host="0.0.0.0", port=8000)
