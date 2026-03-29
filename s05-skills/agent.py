#!/usr/bin/env python3
"""
S05 - Skills

Load knowledge when needed, not upfront.
~187 LOC target.

Course: https://learn.shareai.run/zh/s05/

Mechanism: Two-layer skill injection
  Layer 1 (system prompt): skill names + short descriptions (~100 tokens/skill)
  Layer 2 (tool_result): full skill body loaded on demand via load_skill tool
Delta from S04: +SkillLoader class, +load_skill tool, +skills/ directory
"""

# TODO: Implement two-layer skill injection
