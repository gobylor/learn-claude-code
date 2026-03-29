#!/usr/bin/env python3
"""
S03 - TodoWrite

An agent without a plan drifts; list the steps first, then execute.
~176 LOC target.

Course: https://learn.shareai.run/zh/s03/

Mechanism: TodoManager (pending/in_progress/completed) + nag reminder
Key rule: Only one task can be in_progress at a time
Delta from S02: +TodoManager class, +nag injection after 3 idle rounds
"""

# TODO: Implement TodoManager + nag reminder
