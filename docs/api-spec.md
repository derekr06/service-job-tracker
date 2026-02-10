All functionality is exposed via an HTTP API.
Authentication is assumed to be handled outside the API (e.g., role context provided by the platform).

Conventions

Base path: /

Content-Type: application/json

Timestamps: ISO 8601

Errors: JSON with error_code and message

Authentication & Authorization

Requests execute in the context of a role: owner or helper.

Authorization is enforced per endpoint (see below).

Endpoints
Create Job

POST /jobs
Role: Owner

Request
{
  "service_type": "painting",
  "client_alias": "Client-023",
  "description": "Exterior repaint, two-story",
  "quote_amount": 4200
}

Reponse
{
  "job_id": "job_abc123",
  "status": "quoted",
  "created_at": "2026-02-10T18:25:43Z"
}


Update Job
PATCH /jobs/{job_id}
Role: Owner
Request
{
  "status": "scheduled",
  "description": "Updated scope after walkthrough"
}

Response
{
  "job_id": "job_abc123",
  "status": "scheduled",
  "updated_at": "2026-02-11T14:02:10Z"
}

List Jobs

GET /jobs
Role: Owner

Response
{
  "jobs": [
    {
      "job_id": "job_abc123",
      "service_type": "painting",
      "client_alias": "Client-023",
      "status": "scheduled",
      "quote_amount": 4200,
      "updated_at": "2026-02-11T14:02:10Z"
    }
  ]
}

Upload Photo

POST /jobs/{job_id}/photos
Role: Owner, Helper

Request
{
  "photo_type": "before"
}

Response
{
  "upload_url": "https://signed-upload-url",
  "storage_key": "photos/job_abc123/before_001.jpg"
}

List Photos

GET /jobs/{job_id}/photos
Role: Owner

Response

{
  "photos": [
    {
      "photo_id": "photo_xyz789",
      "photo_type": "before",
      "uploaded_at": "2026-02-11T15:30:00Z"
    }
  ]
}

Error Responses

400 Bad Request

{ "error_code": "INVALID_INPUT", "message": "Missing required field" }


403 Forbidden

{ "error_code": "FORBIDDEN", "message": "Insufficient permissions" }


404 Not Found

{ "error_code": "NOT_FOUND", "message": "Job not found" }


500 Internal Server Error

{ "error_code": "INTERNAL_ERROR", "message": "Unexpected error" }

Notes

Photos are uploaded via signed URLs; binaries do not pass through the API.
Helpers can upload photos but cannot list jobs or view pricing.
The API is intentionally minimal to reduce cost and complexity.
