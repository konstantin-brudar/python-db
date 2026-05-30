from contextlib import closing


class UsersTable:

    def __init__(self, db_connection):
        self.conn = db_connection

    def create_table(self):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    username TEXT NOT NULL,
                    email TEXT NOT NULL
                )
            """)
        self.conn.commit()

    def drop_table(self):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute("DROP TABLE IF EXISTS users")

    def count_rows(self):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute("SELECT COUNT(*) FROM users")
            rows_number = cursor.fetchone()[0]

            return rows_number

    def create_user(self, username, email):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute(
                "INSERT INTO users (username, email) VALUES (?, ?) RETURNING id",
                (username, email),
            )
            user_id = cursor.fetchone()[0]
            self.conn.commit()

            return user_id

    def delete_user(self, user_id):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute("DELETE FROM users WHERE id = ?", (user_id,))
            self.conn.commit()

    def get_user_by_id(self, user_id):
        with closing(self.conn.cursor()) as cursor:
            cursor.execute(
                "SELECT id, username, email FROM users WHERE id = ?",
                (user_id,),
            )
            row = cursor.fetchone()
            if row:
                return {"id": row[0], "username": row[1], "email": row[2]}

            return None
