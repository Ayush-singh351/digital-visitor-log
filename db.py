import os
from datetime import datetime

from dotenv import load_dotenv
from pymongo import DESCENDING, MongoClient
from pymongo.errors import PyMongoError, ServerSelectionTimeoutError


load_dotenv()

MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017/")
MONGO_DB = os.getenv("MONGO_DB", "digital_visitor_log")
COLLECTION_NAME = "visitors"

_client = None


class DatabaseError(RuntimeError):
    pass


def get_collection():
    global _client

    if _client is None:
        _client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=2000)

    try:
        _client.admin.command("ping")
    except ServerSelectionTimeoutError as error:
        raise DatabaseError("MongoDB is not running or the connection URI is wrong.") from error

    return _client[MONGO_DB][COLLECTION_NAME]


def ensure_database():
    collection = get_collection()
    collection.create_index("id", unique=True)
    collection.create_index([("timestamp", DESCENDING)])


def insert_visitor(record):
    try:
        collection = get_collection()
        collection.insert_one(record)
    except PyMongoError as error:
        raise DatabaseError("Unable to save visitor record in MongoDB.") from error


def list_visitors():
    try:
        collection = get_collection()
        records = collection.find({}, {"_id": 0}).sort("timestamp", DESCENDING)
        return [_format_record(record) for record in records]
    except PyMongoError as error:
        raise DatabaseError("Unable to load visitor records from MongoDB.") from error


def get_visitor(visitor_id):
    try:
        collection = get_collection()
        record = collection.find_one({"id": visitor_id}, {"_id": 0})
        return _format_record(record) if record else None
    except PyMongoError as error:
        raise DatabaseError("Unable to load visitor record from MongoDB.") from error


def get_dashboard_stats():
    try:
        collection = get_collection()
        today = datetime.now().strftime("%Y-%m-%d")
        return {
            "total": collection.count_documents({}),
            "today": collection.count_documents({"date": today}),
            "returning": collection.count_documents({"matched_visitor": {"$ne": ""}}),
        }
    except PyMongoError as error:
        raise DatabaseError("Unable to load dashboard stats from MongoDB.") from error


def _format_record(record):
    if not record:
        return record

    timestamp = record.get("timestamp")
    if isinstance(timestamp, datetime):
        record["timestamp"] = timestamp.strftime("%Y-%m-%d %H:%M:%S")

    return record
