---
name: example
description: An example skill to demonstrate the two-layer injection mechanism.
tags: demo
---

This is the full body of the example skill.
It gets loaded into tool_result when the agent calls load_skill("example").

Layer 1 (system prompt) only sees: "example: An example skill to demonstrate..."
Layer 2 (this content) is loaded on demand.
