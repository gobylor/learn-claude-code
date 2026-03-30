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

import os
import subprocess
from pathlib import Path

from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv(override=True)

if os.getenv("ANTHROPIC_BASE_URL"):
    os.environ.pop("ANTHROPIC_AUTH_TOKEN", None)
client = Anthropic(base_url=os.getenv("ANTHROPIC_BASE_URL"))
MODEL = os.environ["MODEL_ID"]
WORKDIR = Path.cwd()

SYSTEM = f"You are a coding agent at {os.getcwd()}. Use bash to solve tasks. Act, don't explain."


def run_bash(command: str) -> str:
    dangerous = ["rm -rf", "sudo", "shutdown", "reboot", "> dev/"]
    if any(d in command for d in dangerous):
        return "Command rejected for safety reasons."
    try:
        r = subprocess.run(
            command,
            shell=True,
            capture_output=True,
            cwd=os.getcwd(),
            text=True,
            timeout=20,
        )
        out = (r.stdout + r.stderr).strip()
        return out[:5000] if out else "Command executed with no output."
    except Exception as e:
        return f"Error executing command: {str(e)}"


def safe_path(p: str) -> Path:
    path = (WORKDIR / p).resolve()
    if not path.is_relative_to(WORKDIR):
        raise ValueError("Unsafe path detected.")
    return path


def run_read_file(path: str, limit: int = None) -> str:
    try:
        text = safe_path(path).read_text()
        lines = text.splitlines()
        if limit and len(lines) > limit:
            lines = lines[:limit] + ["... ({len(lines) - limit} more lines)"]
        return "\n".join(lines[0:50000])
    except Exception as e:
        return f"Error reading file: {str(e)}"


def run_write_file(path: str, content: str) -> str:
    try:
        fp = safe_path(path)
        fp.parent.mkdir(parents=True, exist_ok=True)
        fp.write_text(content)
        return f"Wrote {len(content)} chars to {path}."
    except Exception as e:
        return f"Error writing file: {str(e)}"


def run_edit_file(path: str, old_text: str, new_text: str) -> str:
    try:
        fp = safe_path(path)
        content = fp.read_text()
        if old_text not in content:
            return f"'{old_text}' not found in {path}."
        fp.write_text(content.replace(old_text, new_text, 1))
        return f"Replaced first occurrence of '{old_text}' with '{new_text}' in {path}."
    except Exception as e:
        return f"Error editing file: {str(e)}"


TOOLS = [
    {
        "name": "bash",
        "description": "Run a shell command.",
        "input_schema": {
            "type": "object",
            "properties": {"command": {"type": "string"}},
            "required": ["command"],
        },
    },
    {
        "name": "read_file",
        "description": "Read a file's content. Input is a JSON with 'path' and optional 'limit' for lines.",
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}, "limit": {"type": "integer"}},
            "required": ["path"],
        },
    },
    {
        "name": "write_file",
        "description": "Write content to a file. Input is a JSON with 'path' and 'content'.",
        "input_schema": {
            "type": "object",
            "properties": {"path": {"type": "string"}, "content": {"type": "string"}},
            "required": ["path", "content"],
        },
    },
    {
        "name": "edit_file",
        "description": (
            "Edit a file by replacing old text with new text. "
            "Input is a JSON with 'path', 'old_text', and 'new_text'."
        ),
        "input_schema": {
            "type": "object",
            "properties": {
                "path": {"type": "string"},
                "old_text": {"type": "string"},
                "new_text": {"type": "string"},
            },
            "required": ["path", "old_text", "new_text"],
        },
    },
]

TOOLS_HANDLERS = {
    "bash": lambda **kw: run_bash(kw["command"]),
    "read_file": lambda **kw: run_read_file(kw["path"], kw.get("limit")),
    "write_file": lambda **kw: run_write_file(kw["path"], kw["content"]),
    "edit_file": lambda **kw: run_edit_file(kw["path"], kw["old_text"], kw["new_text"]),
}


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
        messages.append({"role": "assistant", "content": response.content})
        # If the model didn't call a tool, we're done
        if response.stop_reason != "tool_use":
            return
        # Execute each tool call, collect results
        results = []
        for block in response.content:
            if block.type == "text" and block.text.strip():
                print(f"\033[32m{block.text}\033[0m")
            elif block.type == "tool_use":
                print(f"\033[33m$ {block.name}({block.input})\033[0m")
                handler = TOOLS_HANDLERS.get(block.name)
                if handler:
                    output = handler(**block.input)
                else:
                    output = f"No handler for tool {block.name}"
                print(output[:200])
                results.append(
                    {"type": "tool_result", "tool_use_id": block.id, "output": output}
                )
        # Append tool results to messages for next turn
        messages.append({"role": "user", "content": results})


if __name__ == "__main__":
    history = []
    while True:
        try:
            query = input("\033[36ms02 >> \033[0m")
        except (EOFError, KeyboardInterrupt):
            break
        if query.strip().lower() in ["exit", "quit", "q", ""]:
            break
        history.append({"role": "user", "content": query})
        agent_loop(history)
        for block in history[-1]["content"]:
            if hasattr(block, "text"):
                print(f"\033[32m{block.text}\033[0m")
