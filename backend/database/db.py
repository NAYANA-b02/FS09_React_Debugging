import aiosqlite
from pathlib import Path

DB_PATH = Path(__file__).with_name("tasks.db")

async def init_db():
    async with aiosqlite.connect(DB_PATH) as db:
        await db.execute("""
            CREATE TABLE IF NOT EXISTS tasks (
                id INTEGER PRIMARY KEY,
                title TEXT NOT NULL,
                status TEXT NOT NULL
            )
        """)

        cursor = await db.execute("SELECT COUNT(*) FROM tasks")
        count = (await cursor.fetchone())[0]

        if count == 0:
            await db.executemany(
                "INSERT INTO tasks (id, title, status) VALUES (?, ?, ?)",
                [
                    (1, "Complete assignment", "Pending"),
                    (2, "Prepare project report", "Completed"),
                    (3, "Test API", "Pending")
                ]
            )

        await db.commit()

async def get_tasks():
    async with aiosqlite.connect(DB_PATH) as db:
        db.row_factory = aiosqlite.Row
        cursor = await db.execute(
            "SELECT id, title, status FROM tasks"
        )
        rows = await cursor.fetchall()
        return [dict(row) for row in rows]