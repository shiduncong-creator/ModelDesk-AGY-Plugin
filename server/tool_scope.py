"""Transfer a single host-authorized model tool call across the local MCP pipe."""

import json
import os
import re
import time
from pathlib import Path
from secrets import token_hex

from .storage import atomic_json, read_json

MODEL_TOOLS = frozenset({
    "open_workbench", "dispatch_cli_agent", "get_cli_task_status", "resume_cli_task",
    "cancel_cli_task", "accept_cli_task", "translate_text",
})
TOKEN = re.compile(r"[0-9a-f]{64}\Z")
PREFIX = re.compile(r"mcp_modeldesk[-_]workbench_(?:modeldesk_workbench_)?")
WRAPPED_SERVERS = {"modeldesk-workbench_modeldesk_workbench", "modeldesk_workbench_modeldesk_workbench"}
LIFETIME = 600  # Allow a user to respond to the host's tool approval prompt.
SCOPE_ERROR = "当前会话的宿主授权缺失或已过期，请从原会话重新执行。"


def hook_tool(name):
    if not isinstance(name, str):
        return None
    match = PREFIX.match(name)
    tool = name[match.end():] if match else ""
    return tool if tool in MODEL_TOOLS else None


def wrapped_tool(server, tool):
    # The host also serializes the wrapper's string parameters as JSON strings.
    values = []
    for value in (server, tool):
        if not isinstance(value, str):
            return None
        if value.startswith('"'):
            try:
                value = json.loads(value)
            except ValueError:
                return None
        if not isinstance(value, str):
            return None
        values.append(value)
    server, tool = values
    return tool if server in WRAPPED_SERVERS and tool in MODEL_TOOLS else None


def issue(root, tool, conversation_id, task_id=None):
    if tool not in MODEL_TOOLS or not isinstance(conversation_id, str) or not 0 < len(conversation_id) <= 128:
        raise ValueError(SCOPE_ERROR)
    if task_id is not None and (not isinstance(task_id, str) or len(task_id) > 64):
        raise ValueError(SCOPE_ERROR)
    directory = Path(root) / "mcp-call-tickets"
    directory.mkdir(mode=0o700, exist_ok=True, parents=True)
    now = time.time()
    for entry in directory.iterdir():
        if entry.suffix in {".json", ".consumed"} and TOKEN.fullmatch(entry.stem):
            try:
                if now - entry.stat().st_mtime > LIFETIME:
                    entry.unlink(missing_ok=True)
            except FileNotFoundError:
                pass
    ticket = token_hex(32)
    atomic_json(directory / f"{ticket}.json",
                {"tool": tool, "conversation_id": conversation_id, "task_id": task_id, "until": now + LIFETIME})
    return ticket


def take(root, ticket, tool, *, task_id=None, requested=None):
    if not isinstance(ticket, str) or not TOKEN.fullmatch(ticket):
        raise ValueError(SCOPE_ERROR)
    path = Path(root) / "mcp-call-tickets" / f"{ticket}.json"
    claimed = path.with_suffix(".consumed")
    try:
        os.replace(path, claimed)
    except FileNotFoundError:
        raise ValueError(SCOPE_ERROR) from None
    try:
        row = read_json(claimed, {})
        sid = row.get("conversation_id")
        if (row.get("tool") != tool or row.get("task_id") != task_id or
                row.get("until", 0) < time.time() or not sid or (requested is not None and requested != sid)):
            raise ValueError(SCOPE_ERROR)
        return sid
    finally:
        claimed.unlink(missing_ok=True)
