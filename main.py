# # from typing import Union
# from fastapi import FastAPI, Request
# from fastapi.responses import HTMLResponse
# from fastapi.staticfiles import StaticFiles
# from fastapi.templating import Jinja2Templates
# from pymongo import MongoClient
#
# app = FastAPI()
# app.mount("/static", StaticFiles(directory="static"), name="static")
# templates = Jinja2Templates(directory="templates")
#
# conn = MongoClient("mongodb+srv://kaustav:1234@fastapi.ndoo2ih.mongodb.net/?retryWrites=true&w=majority&appName=Fastapi/Notes")
#
#
# @app.get("/", response_class=HTMLResponse)
# async def read_item(request: Request):
#     docs = conn.Notes.notes.find({})
#     newDocs = []
#     for doc in docs:
#         newDocs.append({
#             "id": doc["_id"],
#             "note": doc["notes"]
#         })
#     return templates.TemplateResponse("index.html", {"request": request, "newDocs": newDocs})
#
# # @app.get("/items/{item_id}")
# # def read_item(item_id: int, q: Union[str, None] = None):
# #     return {"item_id": item_id, "q": q}


from pymongo import MongoClient
import dns

uri = "mongodb+srv://kaustav:1234@fastapi.ndoo2ih.mongodb.net/?retryWrites=true&w=majority&appName=Fastapi"
client = MongoClient(uri)
print(client.list_database_names())
