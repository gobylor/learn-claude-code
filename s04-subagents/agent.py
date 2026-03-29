#!/usr/bin/env python3
"""
S04 - Subagents

Spawn a child agent with fresh messages=[]. Child works in its own
context, sharing filesystem, returns only a summary to parent.
~151 LOC target.

Course: https://learn.shareai.run/zh/s04/

Mechanism: run_subagent() with isolated messages array
Key insight: Process isolation gives context isolation for free
Delta from S03: +task tool (parent only), +run_subagent(), child has no task tool
"""

# TODO: Implement subagent spawning
