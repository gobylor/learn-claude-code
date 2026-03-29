#!/usr/bin/env python3
"""
S12 - Worktree + Task Isolation

Each works in its own directory; tasks manage goals, worktrees manage directories.
~694 LOC target.

Course: https://learn.shareai.run/zh/s12/

Mechanism: Git worktree isolation bound to task IDs
  - Control plane: .tasks/ (task metadata + worktree binding)
  - Execution plane: .worktrees/ (isolated git worktrees per task)
  - EventBus: append-only .worktrees/events.jsonl for lifecycle logging
  - Binding: create worktree with task_id → auto advance task to in_progress
  - Cleanup: worktree_remove(complete_task=True) → delete dir + mark task completed
Delta from S11: +EventBus, +WorktreeManager, +worktree_create/remove/keep tools
"""

# TODO: Implement worktree isolation system
