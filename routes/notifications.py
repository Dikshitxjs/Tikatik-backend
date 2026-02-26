from lcore import Lcore, request ,  response
from db import notifications_collection
import json
notifications_app = Lcore()

@notifications_app.route("/", methods=["POST"])
def create_notification():
    data = json.loads(request.data)  
    notifications_collection.insert_one(data)
    return {"message": "Notification saved"}