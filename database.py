from pymongo import MongoClient

client = MongoClient("mongodb+srv://resume_user:Resume123@cluster1.xwnrllv.mongodb.net/?retryWrites=true&w=majority&appName=Cluster1")
db = client["resume_matcher"]
collection = db["matches"]
