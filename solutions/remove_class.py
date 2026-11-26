# Solution: replace the remove_class stub in server.py with this function.


@mcp.tool()
def remove_class(student_id: int, class_id: int) -> str:
    """Remove a class from a student's schedule."""
    with connect() as conn:
        # 1. Check that the class belongs to the student
        found = conn.execute(
            "SELECT class_name FROM classes WHERE id = %s AND student_id = %s",
            (class_id, student_id),
        ).fetchone()
        if found is None:
            raise ValueError(f"Class {class_id} not found for student {student_id}")

        # 2. Delete the class
        conn.execute("DELETE FROM classes WHERE id = %s", (class_id,))

    # 3. Return the result
    return f"Removed {found['class_name']} (class {class_id}) from student {student_id}"
