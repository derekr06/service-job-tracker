import json
import uuid
from datetime import datetime

from common.auth import get_role, require_role
from common.validation import require_fields
from common.responses import success, error

def handler(event, context):
    try:
        role = get_role(event)
        require_role(role, ["owner"])

        body = json.loads(event.get("body", "{}"))
        require_fields(body, ["service_type", "client_alias", "description", "quote_amount"])

        job = {
            "job_id": str(uuid.uuid4()),
            "service_type": body["service_type"],
            "client_alias": body["client_alias"],
            "description": body["description"],
            "status": "quoted",
            "quote_amount": body["quote_amount"],
            "created_at": datetime.utcnow().isoformat(),
            "updated_at": datetime.utcnow().isoformat()
        }

        # DB write will be added later

        return success(job, 201)

    except PermissionError:
        return error("Forbidden", 403)
    except ValueError as e:
        return error(str(e), 400)
    except Exception:
        return error("Internal error", 500)
