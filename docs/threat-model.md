Threat Model

This document identifies realistic security risks for the system and the controls used to mitigate them.
The focus is on practical threats, not theoretical attacks.

Assets

The system protects the following assets:

Job records (status, descriptions, pricing)

Before/after work photos

Audit logs

Access roles (owner vs helper)

No customer PII or payment data is stored.

Threats and Mitigations
1. Unauthorized Access to Job Data

Threat
An unauthorized user attempts to view or modify job records.

Mitigations

Role-based access enforced at every API endpoint

Default deny for all actions

Explicit role checks before data access

No public endpoints

2. Unauthorized Access to Photos

Threat
Photos are accessed or shared publicly without permission.

Mitigations

Photos stored privately in object storage

Access only via short-lived signed URLs

No public read permissions

URLs expire automatically

3. Helper Accessing Restricted Data

Threat
A helper attempts to view pricing or job details beyond their role.

Mitigations

Helper role limited to photo upload only

Pricing data never returned for helper requests

Authorization enforced server-side, not client-side

4. Data Loss from Device Failure

Threat
Job data or photos are lost due to phone or device failure.

Mitigations

Data stored centrally in managed cloud services

No reliance on local device storage

Built-in redundancy provided by managed services

5. Malformed or Malicious API Requests

Threat
Invalid input causes system errors or data corruption.

Mitigations

Strict input validation at API boundaries

Reject malformed requests with clear errors

No direct database access from clients

6. Abuse Leading to Unexpected Costs

Threat
Excessive usage or misuse increases cloud costs.

Mitigations

Serverless execution model

Hard budget alerts configured

No always-on infrastructure

Minimal data retention

Out-of-Scope Threats

The following are intentionally excluded:

Payment fraud

Customer identity theft

Insider threats beyond defined roles

Advanced persistent attacks

These are excluded due to the limited scope and data sensitivity.

Security Posture Summary

The system minimizes risk by:

Reducing stored sensitive data

Enforcing least privilege

Using managed services

Keeping the attack surface small

Security decisions prioritize simplicity, cost control, and real-world risk reduction.