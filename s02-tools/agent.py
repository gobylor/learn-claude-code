#!/usr/bin/env python3
"""
S02 - Tools

Adding a tool means adding one handler. The loop stays the same.
~120 LOC target.

Course: https://learn.shareai.run/zh/s02/

Mechanism: TOOL_HANDLERS dispatch map + safe_path sandbox
New tools: read_file, write_file, edit_file
Delta from S01: dispatch map replaces hardcoded bash, path sandbox added
"""

# TODO: Implement tool dispatch
