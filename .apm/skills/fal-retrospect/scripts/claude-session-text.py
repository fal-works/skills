#!/usr/bin/env python3
"""Print the conversation text of a Claude Code session.

The output holds the prompts that the user typed and the text that the
assistant replied with. Tool calls, tool results, thinking, and loaded skill
bodies are left out.
"""

EXAMPLES = """\
examples:
  claude-session-text.py --list              list the sessions of this project with their names
  claude-session-text.py worker              print the whole conversation of the session named "worker"
  claude-session-text.py worker --last 3     print the last 3 user prompts and the replies to them
  claude-session-text.py worker --since 2026-01-15T09:30:00.000Z
                                             print only the messages after that time
  claude-session-text.py 3f2a --tools        select by the start of a session ID, and show tool calls

The output ends with the line "Last message: TIMESTAMP". To read only what was
added later, pass that timestamp to --since on the next call.
"""

import argparse
import glob
import json
import os
import sys

PROJECTS = os.path.expanduser("~/.claude/projects")


def project_dir(cwd):
    """Return the transcript directory that Claude Code uses for `cwd`."""
    name = "".join(c if c.isalnum() else "-" for c in os.path.abspath(cwd))
    return os.path.join(PROJECTS, name)


def read_records(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                yield json.loads(line)
            except json.JSONDecodeError:
                continue


def user_text(record):
    """Return the text of a prompt that the user typed, or None."""
    if (record.get("origin") or {}).get("kind") != "human" or record.get("isMeta"):
        return None
    content = record.get("message", {}).get("content")
    if isinstance(content, list):
        content = "\n".join(b.get("text", "") for b in content if b.get("type") == "text")
    if not isinstance(content, str) or content.startswith(("<command-name>", "<local-command")):
        return None
    return content


def queued_text(record):
    """Return the text of a prompt that the user sent while the assistant was working, or None."""
    attachment = record.get("attachment") or {}
    if attachment.get("type") != "queued_command" or (attachment.get("origin") or {}).get("kind") != "human":
        return None
    prompt = attachment.get("prompt")
    if isinstance(prompt, list):
        prompt = "\n".join(b.get("text", "") for b in prompt if b.get("type") == "text")
    return prompt


def assistant_parts(record, with_tools):
    for block in record.get("message", {}).get("content") or []:
        if block.get("type") == "text" and block.get("text", "").strip():
            yield block["text"]
        elif with_tools and block.get("type") == "tool_use":
            arg = json.dumps(block.get("input") or {}, ensure_ascii=False)
            yield f"[tool {block.get('name')}: {arg[:200]}]"


def load_session(path, with_tools):
    """Return the messages of one transcript as (timestamp, role, text, title).

    A session keeps its name across /clear and can be renamed, so one file can
    hold more than one name. A message belongs to the name that was current
    when it was written. A message written before the first name record
    belongs to that first name.
    """
    messages, title, pending = [], None, []
    for record in read_records(path):
        kind = record.get("type")
        if kind == "custom-title":
            title = record.get("customTitle")
            for message in pending:
                message[3] = title
            pending = []
            continue
        if record.get("isSidechain"):
            continue
        if kind == "user":
            text = user_text(record)
            parts = [text] if text is not None else []
        elif kind == "attachment":
            text = queued_text(record)
            kind, parts = "user", [text] if text else []
        elif kind == "assistant":
            parts = list(assistant_parts(record, with_tools))
        else:
            continue
        for part in parts:
            message = [record.get("timestamp", ""), kind, part, title]
            messages.append(message)
            if title is None:
                pending.append(message)
    return messages


def list_sessions(paths):
    for path in sorted(paths, key=os.path.getmtime):
        titles, first = [], ""
        for record in read_records(path):
            first = first or record.get("timestamp", "")
            if record.get("type") == "custom-title" and record.get("customTitle") not in titles:
                titles.append(record["customTitle"])
        print(f"{os.path.basename(path)[:8]}  {first[:16]}  {', '.join(titles)}")


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("session", nargs="?", help="session name (as set with /rename), or the first characters of a session ID")
    parser.add_argument("--since", metavar="TIMESTAMP", help="print only the messages after this UTC timestamp, in the form that the output prints")
    parser.add_argument("--last", type=int, metavar="N", help="print only the last N user prompts and the replies to them")
    parser.add_argument("--tools", action="store_true", help="add one line for each tool call")
    parser.add_argument("--max-chars", type=int, default=0, metavar="N", help="cut each message after N characters")
    parser.add_argument("--project", default=os.getcwd(), metavar="DIR", help="working directory of the session (default: current directory)")
    parser.add_argument("--list", action="store_true", help="list the sessions of the project with their names")
    args = parser.parse_args()

    paths = glob.glob(os.path.join(project_dir(args.project), "*.jsonl"))
    if not paths:
        sys.exit(f"No transcripts found for {args.project}")
    if args.list:
        return list_sessions(paths)
    if not args.session:
        parser.error("a session name or ID is required unless --list is given")

    wanted = args.session.lower()
    messages = []
    for path in paths:
        by_id = os.path.basename(path).lower().startswith(wanted)
        for message in load_session(path, args.tools):
            if by_id or (message[3] or "").lower() == wanted:
                messages.append(message)
    if not messages:
        sys.exit(f"No session matches {args.session!r}. Use --list to see the names.")

    messages.sort(key=lambda m: m[0])
    if args.since:
        messages = [m for m in messages if m[0] > args.since]
    if args.last:
        prompts = [i for i, m in enumerate(messages) if m[1] == "user"]
        if len(prompts) > args.last:
            messages = messages[prompts[-args.last]:]

    for timestamp, role, text, _ in messages:
        if args.max_chars and len(text) > args.max_chars:
            text = f"{text[:args.max_chars]} [... {len(text) - args.max_chars} more characters]"
        print(f"===== {role.upper()} {timestamp} =====\n{text}\n")
    if messages:
        print(f"Last message: {messages[-1][0]}")
    else:
        print("No messages in the requested range.")


if __name__ == "__main__":
    main()
