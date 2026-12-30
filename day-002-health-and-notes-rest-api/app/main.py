"""Starter FastAPI application."""

from fastapi import FastAPI
from app.db import NotesDB

app = FastAPI(title="API Project")
db = NotesDB("notes.db")

@app.get("/health")
def health() -> dict:
    return {"status": "ok"}

@app.post("/notes")
def create_note(content: str):
    db.add_note(content)
    return {"message": "Note created successfully"}

@app.get("/notes")
def get_notes(page: int = 1, page_size: int = 10):
    notes = db.get_notes(page, page_size)
    return {"notes": notes}
