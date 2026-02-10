Data Model

This document defines the data entities used by the system.
The model is intentionally minimal to reduce cost, complexity, and risk.

Entity: Job

Represents a single service job for a customer.

Fields

job_id (string, primary key)
Unique identifier for the job.

service_type (string)
Type of service.
Allowed values: painting, lawn

client_alias (string)
Non-identifying reference for the client (e.g., Client-017).

description (string)
Free-text description of the job.

status (string)
Current job state.
Allowed values:

quoted

scheduled

in_progress

done

paid

quote_amount (number)
Agreed price for the job.

created_at (ISO 8601 timestamp)
Time the job record was created.

updated_at (ISO 8601 timestamp)
Time the job record was last updated.

Entity: Photo

Represents a photo associated with a job.

Fields

photo_id (string)
Unique identifier for the photo.

job_id (string, foreign key)
References the associated job.

photo_type (string)
Indicates when the photo was taken.
Allowed values: before, after

storage_key (string)
Object storage key used to locate the photo.

uploaded_at (ISO 8601 timestamp)
Time the photo was uploaded.

uploaded_by_role (string)
Role of the uploader.
Allowed values: owner, helper

Relationships

One Job can have zero or more Photos.

Each Photo belongs to exactly one Job.

Explicit Exclusions

The data model does not include:

Customer names

Phone numbers

Physical addresses

Payment or banking information

Authentication credentials

These exclusions are intentional to minimize security and compliance risk.

Design Notes

Photos are stored outside the database; only references are persisted.

The model favors simple access patterns over relational complexity.

Fields are designed to map cleanly to a serverless, managed datastore.