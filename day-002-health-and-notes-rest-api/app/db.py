import sqlite3
from typing import List, Dict

class NotesDB:
    def __init__(self, db_path: str):
        self.db_path = db_path
        self.conn = sqlite3.connect(db_path)
        self.create_table()

    def create_table(self):
        with self.conn:
            self.conn.execute('''
                CREATE TABLE IF NOT EXISTS notes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    content TEXT NOT NULL
                )
            ''')

    def add_note(self, content: str):
        with self.conn:
            self.conn.execute('INSERT INTO notes (content) VALUES (?)', (content,))

    def get_notes(self, page: int = 1, page_size: int = 10) -> List[Dict]:
        offset = (page - 1) * page_size
        with self.conn:
            notes = self.conn.execute('SELECT * FROM notes LIMIT ? OFFSET ?', (page_size, offset)).fetchall()
            return [{'id': note[0], 'content': note[1]} for note in notes]

    def close(self):
        self.conn.close()
