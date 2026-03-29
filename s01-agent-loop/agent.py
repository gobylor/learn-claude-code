#!/usr/bin/env python3
"""
S01 - The Agent Loop

One tool + one loop = one agent.
84 LOC target.

Course: https://learn.shareai.run/zh/s01/

Mechanism: while loop + stop_reason exit condition
Architecture:
  User prompt → LLM → tool execution → result feedback → loop
  Exit when: stop_reason != "tool_use"
"""

# TODO: Implement the agent loop
