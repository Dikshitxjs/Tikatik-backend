# helpers.py
from db import users_collection, projects_collection, tasks_collection, comments_collection, notifications_collection
from datetime import datetime

# -----------------------------
# Users Helpers
# -----------------------------
def create_user(user_data: dict):
    return users_collection.insert_one(user_data).inserted_id

def get_user_by_email(email: str):
    return users_collection.find_one({"email": email})

# -----------------------------
# Projects Helpers
# -----------------------------
def create_project(project_data: dict):
    return projects_collection.insert_one(project_data).inserted_id

# -----------------------------
# Tasks Helpers
# -----------------------------
def create_task(task_data: dict):
    return tasks_collection.insert_one(task_data).inserted_id

# -----------------------------
# Comments Helpers
# -----------------------------
def create_comment(task_id: str, user_id: str, body: str) -> str:
    comment = {
        "task_id": task_id,
        "user_id": user_id,
        "body": body,
        "created_at": datetime.utcnow().timestamp()
    }
    return str(comments_collection.insert_one(comment).inserted_id)

def get_comments_by_task(task_id: str) -> list:
    return list(comments_collection.find({"task_id": task_id}))

# -----------------------------
# Notifications Helpers
# -----------------------------
def create_notification(user_id: str, notif_type: str, recipient: str, subject: str, body: str) -> str:
    notification = {
        "user_id": user_id,
        "type": notif_type,
        "recipient": recipient,
        "subject": subject,
        "body": body,
        "status": "pending",
        "error": None,
        "created_at": datetime.utcnow().timestamp()
    }
    return str(notifications_collection.insert_one(notification).inserted_id)

def get_notifications_for_user(user_id: str) -> list:
    return list(notifications_collection.find({"user_id": user_id}))

def mark_notification_as_sent(notification_id: str) -> bool:
    result = notifications_collection.update_one(
        {"_id": notification_id},
        {"$set": {"status": "sent"}}
    )
    return result.modified_count > 0