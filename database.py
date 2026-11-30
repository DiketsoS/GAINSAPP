import os
import sqlite3

from contextlib import contextmanager

DATABASE_PATH = "data/riverside.db"


def connect_db():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DATABASE_PATH)


@contextmanager
def database_connection():
    connection = connect_db()
    try:
        with connection:
            yield connection
    finally:
        connection.close()


def create_database():
    with database_connection() as connection:
        connection.execute("""
            CREATE TABLE IF NOT EXISTS members (
                member_id TEXT PRIMARY KEY,
                name TEXT NOT NULL,
                plan TEXT NOT NULL,
                join_date TEXT NOT NULL,
                visits INTEGER NOT NULL CHECK(visits >= 0)
            )
        """)

    print("Database is ready.")


def load_initial_members(members):
    with database_connection() as connection:
        count = connection.execute(
            "SELECT COUNT(*) FROM members"
        ).fetchone()[0]

        # Seed only an empty table. This avoids restoring deleted records
        # every time the application starts.
        if count > 0:
            print("Database already contains members.")
            return

        for member in members:
            connection.execute("""
                INSERT INTO members (member_id, name, plan, join_date, visits)
                VALUES (?, ?, ?, ?, ?)
            """, (
                member["member_id"],
                member["name"],
                member["plan"],
                member["join_date"].isoformat(),
                member["visits"],
            ))

    print("Initial members loaded.")


def list_members():
    with database_connection() as connection:
        cursor = connection.execute("""
            SELECT member_id, name, plan, join_date, visits
            FROM members
            ORDER BY member_id
        """)
        return cursor.fetchall()


def add_member(member):
    try:
        with database_connection() as connection:
            connection.execute("""
                INSERT INTO members
                (member_id, name, plan, join_date, visits)
                VALUES (?, ?, ?, ?, ?)
            """, (
                member["member_id"],
                member["name"],
                member["plan"],
                member["join_date"].isoformat(),
                member["visits"],
            ))
        return True, "Member added successfully."
    except sqlite3.IntegrityError:
        return False, "Member ID already exists or the data is invalid."


def find_member(member_id):
    with database_connection() as connection:
        cursor = connection.execute("""
            SELECT member_id, name, plan, join_date, visits
            FROM members
            WHERE member_id = ?
        """, (member_id,))
        return cursor.fetchone()


def update_visits(member_id, new_visits):
    if isinstance(new_visits, bool) or not isinstance(new_visits, int):
        return False, "Visits must be a whole number."
    if new_visits < 0:
        return False, "Visits cannot be negative."

    with database_connection() as connection:
        cursor = connection.execute("""
            UPDATE members
            SET visits = ?
            WHERE member_id = ?
        """, (new_visits, member_id))

        if cursor.rowcount == 0:
            return False, "Member not found."

    return True, "Visits updated successfully."


def remove_member(member_id):
    with database_connection() as connection:
        cursor = connection.execute("""
            DELETE FROM members
            WHERE member_id = ?
        """, (member_id,))

        if cursor.rowcount == 0:
            return False, "Member not found."

    return True, "Member removed successfully."


def test_transaction():
    connection = connect_db()
    try:
        try:
            with connection:
                connection.execute("""
                    INSERT INTO members (member_id, name, plan, join_date, visits)
                    VALUES (?, ?, ?, ?, ?)
                """, ("TEST99", "Test Member", "Basic", "2026-03-25", 5))

                # The duplicate primary key forces the transaction to fail.
                connection.execute("""
                    INSERT INTO members
                    (member_id, name, plan, join_date, visits)
                    VALUES (?, ?, ?, ?, ?)
                """, ("TEST99", "Another Test", "Basic", "2026-03-25", 5))
        except sqlite3.IntegrityError:
            return "Duplicate detected. Transaction rolled back."
    finally:
        connection.close()

    return "Transaction test completed."