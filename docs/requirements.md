Requirements
Functional Requirements
Job Management

The system must allow creation of a job record.

A job must include:

job_id

service_type (e.g., painting, lawn)

client_alias

description

status

quote value (single number)

timestamps

The system must allow updating job status.

The system must allow listing existing jobs.

Photo Management

The system must allow uploading before and after photos for a job.

Photos must be associated with a specific job.

Photos must not be publicly accessible by default.

The system must store only references to photos in job records.

Access Control

The system must support role-based access.

Owner role

Full access to all jobs and photos

Helper role

Allowed to upload photos

Not allowed to modify job details or view pricing

API Behavior

All functionality must be exposed via an HTTP API.

The API must validate input and reject malformed requests.

The API must return clear success and error responses.

Non-Functional Requirements
Security

The system must not store customer names, phone numbers, addresses, or payment data.

All stored data must be encrypted at rest.

Access permissions must follow least-privilege principles.

All actions must be logged for audit purposes.

Cost

The system must operate within a strict low-cost budget.

No always-on servers are permitted.

Infrastructure must be easy to shut down when not in use.

Reliability

The system must tolerate intermittent usage.

Data must persist independently of any client device.

Failure of one request must not affect others.

Maintainability

The system must be simple to understand and modify.

Components must be loosely coupled.

Documentation must exist alongside the code.

Explicit Non-Goals

The system is not intended to:

Handle payments or invoicing

Store personally identifiable customer information

Provide a user-facing UI

Support high traffic or real-time collaboration