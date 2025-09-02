# db_functions.py
from bson import ObjectId
from db_connection import db, fs
import datetime

def store_entry(user_id, language, category, text_data, audio_bytes=None, image_bytes=None):
    audio_id = None
    image_id = None

    if audio_bytes:
        audio_id = fs.put(audio_bytes, filename=f"{user_id}_audio", content_type="audio/wav")
    if image_bytes:
        image_id = fs.put(image_bytes, filename=f"{user_id}_image", content_type="image/png")

    entry = {
        "user_id": user_id,
        "language": language,
        "category": category,
        "text_data": text_data,
        "audio_file_id": audio_id,
        "image_file_id": image_id,
        "timestamp": datetime.datetime.utcnow()
    }
    return db.entries.insert_one(entry).inserted_id

def get_entry(entry_id):
    entry = db.entries.find_one({"_id": ObjectId(entry_id)})
    if not entry:
        return None

    audio_bytes = fs.get(entry["audio_file_id"]).read() if entry.get("audio_file_id") else None
    image_bytes = fs.get(entry["image_file_id"]).read() if entry.get("image_file_id") else None

    return {
        "text_data": entry["text_data"],
        "language": entry["language"],
        "category": entry["category"],
        "audio_bytes": audio_bytes,
        "image_bytes": image_bytes,
        "timestamp": entry["timestamp"]
    }








