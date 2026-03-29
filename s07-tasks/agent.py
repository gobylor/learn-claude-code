#!/usr/bin/env python3
"""
S07 - Tasks

State that survives compression -- because it's outside the conversation.
~207 LOC target.

Course: https://learn.shareai.run/zh/s07/

Mechanism: File-persisted task DAG in .tasks/
  - Each task: .tasks/task_N.json with status, blockedBy, blocks
  - Completing a task auto-removes it from others' blockedBy
  - TaskManager: create, update, get, list_all with dependency resolution
Delta from S06: +TaskManager class, +.tasks/ directory, +4 task tools
"""

# TODO: Implement TaskManager with dependency graph
