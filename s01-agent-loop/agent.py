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

import os
import subprocess

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv(override=True)

if os.getenv("ANTHROPIC_BASE_URL"):
    os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
client = Anthropic(base_url=os.getenv("ANTHROPIC_BASE_URL"))
MODEL = os.environ["MODEL_ID"]

SYSTEM = f"You are a coding agent at {os.getcwd()}. Use bash to solve tasks. Act, don't explain."

TOOLS = [{
    "name": "bash",
    "description": "Run a shell command.",
    "input_schema": {
      "type": "object",
      "properties": {
        "command": {
          "type": "string"
        }
      },
      "required": ["command"],
    },
}]

def run_bash(command: str) -> str:
  dangerous = ["rm -rf", "sudo", "shutdown", "reboot", "> dev/"]
  if any(d in command for d in dangerous):
    return "Command rejected for safety reasons."
  try:
    r = subprocess.run(command, shell=True, capture_output=True,
                       cwd= os.getcwd(), text=True, timeout=20)
    out = (r.stdout + r.stderr).strip()
    return out[:5000] if out else "Command executed with no output."
  except Exception as e:
    return f"Error executing command: {str(e)}"

def agent_loop(messages: list):
  while True:
    response = client.messages.create(
      model=MODEL,
      system=SYSTEM,
      messages=messages,
      tools=TOOLS,
      max_tokens=8000,
    )
    # Append assistant turn
    messages.append({
      "role": "assistant",
      "content": response.content
    })
    # If the model didn't call a tool, we're done
    if response.stop_reason != "tool_use":
      return
    # Execute each tool call, collect results
    results = []
    for block in response.content:
      if block.type == "tool_use":
        print(f"\033[33m$ {block.input['command']}\033[0m")
        output = run_bash(block.input["command"])
        print(output[:200])
        results.append({
          "type" : "tool_result",
          "tool_use_id": block.id,
          "output": output
        })
    # Append tool results to messages for next turn
    messages.append({"role": "user", "content": results})
  
if __name__ == "__main__":
  history = []
  while True:
    try:
        query = input("\033[36ms01 >> \033[0m")
    except (EOFError, KeyboardInterrupt):
        break
    if query.strip().lower() in ["exit", "quit", "q", ""]:
        break
    history.append({"role": "user", "content": query})
    agent_loop(history)
    response_content = history[-1]["content"]
    if isinstance(response_content, str):
       for block in response_content:
          if hasattr(block, "text"):
            print(block.text)
    else:      print(response_content)
    # print()

       
