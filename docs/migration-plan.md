Migration Plan

This document describes the transition from the current workflow to the proposed cloud-based system.

Current State (Before)

The business currently manages jobs using:

Phone calls and text messages for quotes and scheduling

Photos stored on personal mobile devices

No centralized system of record

No consistent backup strategy

Limited ability to review past jobs or resolve disputes

This approach works at very small scale but introduces risk as job volume increases.

Problems with Current State

Job details and photos are fragmented across devices

Data loss risk if a phone is lost or damaged

No audit trail of completed work

Difficult to verify job history or scope changes

Operational knowledge tied to individuals, not systems

Target State (After)

The target system provides:

Centralized storage for job records

Secure storage for before/after photos

Role-based access control (owner vs helper)

Audit-friendly timestamps

Minimal operational overhead

Strict cost controls

The system is designed to store only non-sensitive operational data.

Migration Strategy

Strategy: Replatform (partial)

Existing jobs are not automatically imported

New jobs are created in the system moving forward

Photos are uploaded as work is performed

Historical data remains outside the system

This minimizes complexity and avoids unnecessary data migration.

Migration Steps

Deploy serverless backend infrastructure

Configure roles and access permissions

Enable photo storage with private access

Begin using the system for new jobs only

Validate usage and adjust workflow as needed

Rollback Plan

If the system is unavailable or unsuitable:

Job tracking can immediately revert to existing text-based workflow

No business-critical data is locked into the system

No downtime impact on ongoing jobs

This ensures low risk during adoption.

Assumptions and Constraints

Low traffic and intermittent usage

Single business owner

Small number of helpers

No requirement for real-time updates or high availability

Success Criteria

The migration is considered successful if:

Jobs are consistently tracked in one system

Photos are no longer stored only on personal devices

Operational visibility improves

Monthly cloud cost remains within budget