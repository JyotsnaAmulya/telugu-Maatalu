# db_connection.py
from pymongo import MongoClient
import gridfs
import os
from dotenv import load_dotenv
from urllib.parse import quote_plus

load_dotenv()

# Encode username & password for safety
username = quote_plus(os.getenv("MONGO_USER"))
password = quote_plus(os.getenv("MONGO_PASS"))
# host = os.getenv("MONGO_URI")

# Connect to MongoDB (change URI if using MongoDB Atlas)
MONGO_URI = f"mongodb+srv://{username}:{password}@telugu-matalu.sdk6vdi.mongodb.net/?retryWrites=true&w=majority&appName=telugu-matalu"
DB_NAME = "telugu-matalu"

#Connect
client = MongoClient(MONGO_URI)
db = client[DB_NAME]

# GridFS for storing large files
fs = gridfs.GridFS(db)
