IAM Model

This document defines who can do what in the system.
Permissions follow least-privilege and are enforced at the API level.

Roles
Owner

Represents the business owner.

Permissions

Create jobs

Update job details and status

List all jobs

Upload before and after photos

List photos for any job

View pricing information

Restrictions

None within the scope of the system

Helper

Represents an employee or assistant performing work.

Permissions

Upload before and after photos for an assigned job

Restrictions

Cannot create jobs

Cannot update job details or status

Cannot list jobs

Cannot view pricing

Cannot list photos beyond uploads they perform

Service Role

Represents the backend execution role.

Permissions

Read and write job records

Generate signed upload URLs for photos

Write logs

Access object storage for photo references

Restrictions

No permission to delete data

No access beyond required resources

Endpoint Authorization Mapping
Endpoint	Owner	Helper
POST /jobs	✔️	❌
PATCH /jobs/{job_id}	✔️	❌
GET /jobs	✔️	❌
POST /jobs/{job_id}/photos	✔️	✔️
GET /jobs/{job_id}/photos	✔️	❌
Enforcement Strategy

Role context is assumed to be provided by the platform.

Each API handler must explicitly verify the caller’s role.

Unauthorized requests must return 403 Forbidden.

Authorization checks occur before any data access.

Security Principles Applied

Least privilege

Explicit deny by default

No shared credentials

No client-side trust

Auditability through logging

Non-Goals

No dynamic role creation

No fine-grained per-job permissions

No user self-service role changes

These exclusions are intentional to keep the system simple and secure.