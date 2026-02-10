## Service Job Tracker (Serverless)

This project is a serverless backend designed to help small service-based businesses (e.g., painting and lawn care) track jobs and store before/after photos in a centralized, secure, and low-cost way.

## Problem

Small service businesses often manage jobs using:

Text messages and phone calls

Photos stored on personal phones

No centralized record of work

No reliable backup strategy

This creates risk:

Data loss if a phone is lost

Difficulty resolving customer disputes

No audit trail of completed work

Operational knowledge tied to individuals

## Solution

A lightweight, serverless API that:

Centralizes job records

Stores before/after photos securely

Enforces role-based access (owner vs helper)

Operates with strict cost controls

Requires no server management

The system intentionally stores only non-sensitive operational data.

## Key Features

Job creation and status tracking

Before/after photo uploads

Role-based access control

Signed URLs for secure photo uploads

Centralized audit-friendly timestamps

Serverless, pay-per-use architecture

## Architecture Overview

HTTP API

Serverless functions (Python)

Managed NoSQL database for job metadata

Object storage for photos

IAM-based authorization

Centralized logging

Budget alerts and teardown controls

No always-on servers are used.

## Security & Cost Philosophy

Least-privilege access enforced at the API level

No customer PII or payment data stored

Photos are private by default

Strict monthly cost budget

Easy teardown and rollback

Security and cost are treated as first-class design constraints.

## Project Structure

```text
.
├── docs/                   # System design & architecture documentation
│   ├── api-spec.md         # API definitions and endpoints
│   ├── cost-guardrails.md  # Cloud budget and scaling limits
│   ├── data-model.md       # Database schemas and ERDs
│   ├── iam-model.md        # Identity and Access Management policy
│   ├── migration-plan.md   # Deployment and data migration strategy
│   ├── problem-statement.md# Project goals and context
│   ├── requirements.md     # Functional and non-functional requirements
│   └── threat-model.md     # Security analysis and risk mitigation
├── app/                    # Source code for serverless handlers
└── README.md               # Project overview

## Status

Planning and design complete

Implementation in progress

Backend-first (API only)