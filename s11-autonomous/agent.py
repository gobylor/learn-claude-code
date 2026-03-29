#!/usr/bin/env python3
"""
S11 - Autonomous Agents

Teammates scan board and claim tasks themselves.
~499 LOC target.

Course: https://learn.shareai.run/zh/s11/

Mechanism: WORK/IDLE dual-phase lifecycle + autonomous task claiming
  - WORK phase: LLM tool calls (max 50 iterations)
  - IDLE phase: poll inbox + unclaimed tasks every 5s (60s timeout → shutdown)
  - Identity re-injection after context compression (< 4 messages)
  - scan_unclaimed_tasks(): find pending tasks with no owner and no blockers
Delta from S10: +idle/claim_task tools, +scan_unclaimed_tasks(), +make_identity_block()
"""

# TODO: Implement autonomous agent lifecycle
