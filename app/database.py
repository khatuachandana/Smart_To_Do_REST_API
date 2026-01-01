from pymongo import MongoClient

# MongoDB connection
client = MongoClient("mongodb://localhost:27017")

# Database
db = client.smart_todo

# Collections
users_collection = db.users
tasks_collection = db.tasks
