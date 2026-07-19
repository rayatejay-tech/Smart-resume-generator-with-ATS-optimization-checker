from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")

db = client["smartresume"]

collection = db["resumes"]

def save_resume_mongodb(data):
    collection.insert_one(data)