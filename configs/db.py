from pymongo import MongoClient
MONGO_URI = "mongodb+srv://kaustav:1234@fastapi.ndoo2ih.mongodb.net/?retryWrites=true&w=majority&appName=Fastapi"

conn = MongoClient(MONGO_URI)