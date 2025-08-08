from pymongo import MongoClient

client = MongoClient("")
db = client["resume_matcher"]
collection = db["matches"]
