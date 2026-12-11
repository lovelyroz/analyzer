# Stage 7 — Continue from Latest Owner Update

Repository: `lovelyroz/analyzer`  
Branch: `master`

## Objective

Continue Stage 7 work based on the latest owner-provided update in `reply.md`.

The owner has confirmed that `reply.md` is updated for Stage 7. Treat that update as the starting point for this task, but verify all decisions against the authoritative Stage 7 working packet and actual source code/tests.

## Scope and ownership

- Your assignment is Stage 7 only.
- Do not perform Database tasks.
- Do not modify Database implementation, Database tests, Database reports, or the Database Master Packet.
- Database work is independently owned and handled outside your assignment.
- Do not assume that a Database task is delegated to you.

## Required workflow

1. Read the latest `reply.md`.
2. Read the authoritative Stage 7 Master Working Packet and identify the current active task, accepted decisions, remaining criteria, and explicit restrictions.
3. Inspect only the Stage 7 source files and tests relevant to that active task.
4. Compare the documented status with actual implementation and test evidence.
5. Identify the highest-value next implementation increment that is explicitly authorized by the current Stage 7 scope.
6. Implement that increment if the packet and owner instructions authorize code changes.
7. Add or update focused regression tests for the implementation.
8. Update only Stage 7 documentation and progress records when justified by actual changes and evidence.

## Strict constraints

- Do not expand scope or invent requirements.
- Do not reinterpret accepted decisions without concrete contradictory evidence.
- Do not mark a task DONE merely because implementation work has started.
- Do not claim tests passed unless you actually ran them and can report the exact command and output.
- If tests cannot be run, provide the exact command for the owner.
- Do not overwrite or discard owner changes.
- Do not perform unrelated refactoring.
- Do not change Database files or Database task statuses.
- Do not perform destructive operations or modify operational data.
- If a required decision is outside your authority, stop and report the exact decision needed rather than guessing.

## Expected deliverables

At completion, report:

1. Active Stage 7 task ID and its current status.
2. Files inspected.
3. Files changed.
4. Exact implementation completed.
5. Regression tests added or modified.
6. Exact test command and actual result, or the command the owner must run.
7. Remaining acceptance criteria and blockers.
8. Stage 7 packet sections updated, if any.
9. Confirmation that no Database files or tasks were modified.

Prioritize a meaningful, independently verifiable Stage 7 increment. Do not produce a broad status-only report when an authorized implementation task can be completed.