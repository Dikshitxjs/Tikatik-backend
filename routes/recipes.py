import json
from datetime import datetime
from lcore import Lcore, request, abort
from db import recipes_collection

recipes_app = Lcore()

@recipes_app.route("/", methods=["POST"])
def create_recipe():
    body_bytes = getattr(request, "body", None)
    if not body_bytes:
        abort(400, "Request body is missing")

    try:
        data = json.loads(body_bytes.decode("utf-8"))
    except Exception:
        abort(400, "Invalid JSON")

    if not data.get("title") or not data.get("description"):
        abort(400, "Title and description required")

    data["created_at"] = datetime.utcnow().timestamp()
    data["updated_at"] = datetime.utcnow().timestamp()

    result = recipes_collection.insert_one(data)

    return {"message": "Recipe created", "id": str(result.inserted_id)}