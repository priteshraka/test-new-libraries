import json
def extract_user_id(raw_json):
    try:
        data = json.loads(raw_json)
        user_id = data["customer"]["id"]

        return {"status":"success", "user_id": user_id}
    except json.JSONDecodeError:
          return{"status": "error", "message": "Invalid JSON format"}
    except KeyError:
            return {"status": "error", "message": "Missing 'customer' or 'id' key in JSON"}


webhook_data = '{"customer": {"id": 9842, "tier": "pro"}}'
print(extract_user_id(webhook_data))  # Output: {'status': 'success', 'user_id': 9842}  
