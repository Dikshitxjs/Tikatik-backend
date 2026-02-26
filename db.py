from pymongo import MongoClient

# Connect to MongoDB
client = MongoClient("mongodb://localhost:27017/")

# Select database (doesn't create yet)
db = client["microrecipies"]
# Collections
users_collection = db["users"]
recipes_collection = db["recipes"]
tasks_collection = db["tasks"]
notifications_collection = db["notifications"]

# Insert first document in each collection to actually create it
db["users"].insert_one({"username": "dikshit", "email": "dikshit@gmail.com"})
db["recipes"].insert_one({"title": "Momo", "content": "Mix dough and meat"})
db["tasks"].insert_one({"title": "Cook Momo"})
db["notifications"].insert_one({"user_id": "1", "body": "Welcome!"})

print("Database 'microrecipies' and collections created!")