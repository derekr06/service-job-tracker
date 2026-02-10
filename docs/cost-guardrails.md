Cost Guardrails

This document defines controls to ensure the system operates within a strict, predictable budget.

Cost Objectives

Keep monthly cloud cost below $5

Prevent accidental spend from misconfiguration or misuse

Ensure resources are easy to disable or remove

Architectural Controls

Serverless-only design: no always-on compute

Managed services only (no self-hosted components)

Event-driven execution: pay only per request

No autoscaling groups or load balancers

Budget & Alerts

Monthly budget configured with a hard alert threshold

Alerts notify immediately when spend approaches the limit

Alerts reviewed before any feature expansion

Storage Controls

Photos stored in object storage with private access

No public buckets

Optional lifecycle rules to limit long-term storage

No large file uploads beyond reasonable photo sizes

Logging Controls

Logging enabled for auditing and debugging

Short log retention to control storage cost

Logs reviewed periodically, not streamed continuously

Deployment Controls

Infrastructure defined declaratively for easy teardown

No manual resource creation

All resources tagged for identification and cleanup

Abuse & Misuse Prevention

Input validation to prevent large payloads

Signed URLs with short expiration for uploads

No bulk operations exposed via the API

Teardown Strategy

All resources can be disabled or deleted without data loss to the business

No dependency on long-running services

System can be paused during inactivity periods

Cost Review Policy

Costs reviewed after initial deployment

Any increase requires explicit justification

Features that significantly raise cost are out of scope

Summary

Cost is treated as a first-class design constraint.
The system favors simplicity, predictability, and easy shutdown over scale.