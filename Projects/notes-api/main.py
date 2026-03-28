from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

notes = []

class Note(BaseModel):
    text: str

@app.get("/")
def root():
    return {"message": "Notes API is running"}

@app.get("/notes")
def list_notes():
    return notes

@app.post("/notes")
def create_note(note: Note):
    notes.append(note.text)
    return note

