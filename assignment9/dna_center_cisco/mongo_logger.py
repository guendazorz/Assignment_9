from pymongo import MongoClient
from datetime import datetime

MONGO_HOST = "172.31.66.75"  # e.g. "10.0.2.123"
MONGO_PORT = 27017

client = MongoClient(f"mongodb://{MONGO_HOST}:{MONGO_PORT}/")
db = client["dnac_logs"]
collection = db["requests"]


def log_action(action, device_ip=None, success=True, message=""):
    doc = {
        "timestamp": datetime.utcnow(),
        "action": action,
        "device_ip": device_ip,
        "success": success,
        "message": message,
    }
    collection.insert_one(doc)
