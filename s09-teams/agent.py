#!/usr/bin/env python3
"""
S09 - Agent Teams

Teammates that can talk to each other.
~348 LOC target.

Course: https://learn.shareai.run/zh/s09/

Mechanism: MessageBus (JSONL inboxes) + TeammateManager (persistent named agents)
  - Each teammate: own thread, own agent loop, own inbox (.team/inbox/name.jsonl)
  - Lifecycle: spawn → WORKING → IDLE → WORKING → ... → SHUTDOWN
  - Communication: append-only JSONL, read = drain
Delta from S08: +MessageBus, +TeammateManager, +spawn/send/read/broadcast tools
"""

# TODO: Implement team communication system
