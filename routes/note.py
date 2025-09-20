from fastapi import FastAPI, APIRouter, Request, Response
from models.note import Note
from configs.db import conn
from schemas.note import notesEntity, noteEntity
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

note = APIRouter()

note.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


@note.get("/", response_class=HTMLResponse)
async def read_item(request: Request):
    docs = conn.Notes.notes.find({})
    newDocs = []
    for doc in docs:
        newDocs.append({
            "id": doc["_id"],
            "note": doc["notes"]
        })
    return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})

@note.post("/")
def add_note(note: Note):
    conn.notes.insert_one(dict(note))
    return noteEntity(note)