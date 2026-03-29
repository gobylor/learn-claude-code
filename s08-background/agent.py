#!/usr/bin/env python3
"""
S08 - Background Tasks

Fire and forget -- the agent doesn't block while the command runs.
~198 LOC target.

Course: https://learn.shareai.run/zh/s08/

Mechanism: BackgroundManager with daemon threads + notification queue
  - run(): spawn thread, return task_id immediately
  - Notification queue drained before each LLM call
  - Thread-safe via threading.Lock
Delta from S07: +BackgroundManager class, +background_run/check_background tools
"""

# TODO: Implement BackgroundManager with thread pool
