#!/usr/bin/env python3
"""Print the conversation of one or more Claude Code sessions.

The output contains what the user told the assistant
and what the assistant replied.
The user's part includes the messages sent while the assistant was working,
the answers to its questions, the rejected tool calls, the interruptions,
and a prompt passed to "claude -p".
A line marks each point at which the context was compacted.
With --details, the output also includes the records
that the help for that option lists, such as thinking and tool calls.
The remaining records, such as the output of hooks, are never printed.

An exchange that the user rewound stays in the transcript,
so it is printed like the rest of the conversation.

A session can be recorded in more than one transcript file,
because /clear starts a new file and the session name remains the same.
Each file has a session ID of its own.
The transcripts of subagents are not read.
"""

import argparse
import glob
import json
import os
import re
import sys
from typing import NamedTuple

EXAMPLES = """\
examples:
  List the transcripts of the sessions that ran in a directory:
    %(prog)s --list --project ~/repos/app
  Print the whole conversation of the session named "worker":
    %(prog)s worker
  Print the last 3 user messages and the replies to them:
    %(prog)s worker --last 3
  Print two transcripts, each selected by the first characters of its session ID:
    %(prog)s 3f2a91c0 77b0e4d2
  Print the messages of a period in detail:
    %(prog)s worker --details --since 2026-01-15T09:30 --until 2026-01-15T09:45

If any message is printed, the output ends with the line "Last message: TIMESTAMP".
To read only what was added later, pass that timestamp to --since on the next call.
"""

CONFIG_DIR = os.environ.get("CLAUDE_CONFIG_DIR") or os.path.expanduser("~/.claude")
TRANSCRIPTS = os.path.join(CONFIG_DIR, "projects", "*", "*.jsonl")

# The first characters of the user records that contain the output of a command.
COMMAND_OUTPUT = ("<local-command-", "<bash-stdout>", "<bash-stderr>")

TIMESTAMP = re.compile(r"\d{4}-\d\d-\d\d(T\d\d(:\d\d(:\d\d(\.\d{3}Z)?)?)?)?")


class Transcript(NamedTuple):
    """One transcript file, which contains a session or a part of it."""

    path: str
    id: str
    start: str
    directory: str
    names: list
    generated_title: str


class Message(NamedTuple):
    timestamp: str
    role: str
    text: str
    is_detail: bool = False


def read_transcript(path):
    """Return the Transcript of a file, without parsing the records that are not needed for its fields."""
    start = directory = generated_title = ""
    names = []
    with open(path, "rb") as f:
        for line in f:
            if start and directory and b'"custom-title"' not in line and b'"ai-title"' not in line:
                continue
            try:
                record = json.loads(line)
            except ValueError:
                continue
            start = start or record.get("timestamp") or ""
            directory = directory or record.get("cwd") or ""
            if record.get("type") == "custom-title" and record.get("customTitle") not in names:
                names.append(record["customTitle"])
            elif record.get("type") == "ai-title":
                generated_title = record.get("aiTitle") or ""
    session_id = os.path.splitext(os.path.basename(path))[0]
    return Transcript(path, session_id, start, directory, names, generated_title)


def ran_in(path, directory):
    """Return whether the session of a transcript ran in `directory` at any time.

    The records are searched
    because the name of the directory that contains a transcript
    shows only one of the directories in which the session ran.
    """
    field = f'"cwd":{json.dumps(directory, ensure_ascii=False)}'.encode()
    with open(path, "rb") as f:
        return any(field in line for line in f)


def select_transcripts(transcripts, wanted):
    """Return the transcripts that had the name `wanted`, or the one whose session ID starts with it.

    The generated title of a transcript without a name counts as its name.
    """
    wanted = wanted.lower()
    named = [t for t in transcripts if wanted in (name.lower() for name in t.names or [t.generated_title])]
    if named:
        return named
    matches = [t for t in transcripts if t.id.lower().startswith(wanted)]
    if not matches:
        sys.exit(f"No session matches {wanted!r}. To see the names and IDs, use --list.")
    if len(matches) > 1:
        sys.exit("\n".join([f"More than one session ID starts with {wanted!r}:", *map(describe, matches)]))
    return matches


def describe(transcript):
    title = ", ".join(transcript.names) or f"(no name) {transcript.generated_title}".rstrip()
    return f"{transcript.id}  {transcript.start[:16]}  {transcript.directory}  {title}"


def typed_text(text, is_human):
    """Return what the user typed for the assistant in a prompt, or None if the prompt contains no such text.

    A command that only operates Claude Code, such as /clear,
    is recorded without the origin "human".
    The function returns None for such a command,
    except for /compact with an instruction for the summary,
    as in "/compact Keep the decisions".
    """
    text = text.strip()
    if text.startswith(("<command-name>", "<command-message>")):
        name = re.search(r"<command-name>(.*?)</command-name>", text, re.DOTALL)
        arguments = re.search(r"<command-args>(.*)</command-args>", text, re.DOTALL)
        arguments = arguments[1].strip() if arguments else ""
        if not name or not (is_human or (name[1] == "/compact" and arguments)):
            return None
        return f"{name[1]} {arguments}".strip()
    if text.startswith("<bash-input>"):
        return "! " + text.removeprefix("<bash-input>").removesuffix("</bash-input>")
    return None if text.startswith(COMMAND_OUTPUT) else text


def content_text(content):
    """Return the text of the content of a message or a tool result. The content is a string or a list of blocks."""
    if isinstance(content, str):
        return content
    return "\n".join(b.get("text") or f"[{b.get('type')}]" for b in content or [])


def format_questions(questions):
    lines = []
    for question in questions:
        lines.append(f"[question] {question.get('question')}")
        lines += [f"- {o.get('label')}: {o.get('description')}" for o in question.get("options") or []]
    return "\n".join(lines)


def result_messages(block, call, timestamp):
    """Yield the messages for one tool result, given the tool call that it answers."""
    text = content_text(block.get("content"))
    if block.get("is_error") and text.startswith("The user doesn't want to"):
        # Claude Code can append a note of its own to the reason that the user gave.
        reason = text.partition("the user said:")[2].partition("\n\nNote: The user's next message")[0].strip()
        arguments = json.dumps(call.get("input"), ensure_ascii=False)
        yield Message(timestamp, "USER", f"[rejected the tool call {call.get('name')}: {arguments[:200]}] {reason}".rstrip())
    elif call.get("name") == "AskUserQuestion":
        yield Message(timestamp, "USER", f"[answer] {text}")
    else:
        yield Message(timestamp, "TOOL RESULT", text, is_detail=True)


def prompt_messages(text, origin, timestamp):
    """Yield the message for a prompt. `origin` is None or "human" if no other agent or task sent the prompt."""
    if not text.strip():
        return
    if origin not in (None, "human"):
        yield Message(timestamp, origin.upper(), text, is_detail=True)
    elif typed := typed_text(text, origin == "human"):
        yield Message(timestamp, "USER", typed)
    else:
        yield Message(timestamp, "CLAUDE CODE", text, is_detail=True)


def record_messages(record, calls):
    """Yield the messages of one transcript record.

    Each tool call in the record is added to `calls`,
    which maps the ID of a tool call to its block.
    This is because a later record contains the result of the call.
    """
    kind = record.get("type")
    timestamp = record.get("timestamp") or ""
    if kind == "system" and record.get("subtype") == "compact_boundary":
        yield Message(timestamp, "CONTEXT COMPACTED", "")
    elif kind == "assistant":
        for block in record["message"].get("content") or []:
            if block.get("type") == "text" and block["text"].strip():
                role = "CLAUDE CODE" if record["message"].get("model") == "<synthetic>" else "ASSISTANT"
                yield Message(timestamp, role, block["text"])
            elif block.get("type") == "thinking" and block.get("thinking"):
                yield Message(timestamp, "THINKING", block["thinking"], is_detail=True)
            elif block.get("type") in ("tool_use", "server_tool_use"):
                calls[block["id"]] = block
                if block["name"] == "AskUserQuestion":
                    yield Message(timestamp, "ASSISTANT", format_questions(block["input"].get("questions") or []))
                else:
                    arguments = json.dumps(block["input"], ensure_ascii=False)
                    yield Message(timestamp, "TOOL CALL", f"{block['name']} {arguments}", is_detail=True)
    elif kind == "user":
        content = record["message"].get("content")
        results = [b for b in content if b.get("type") == "tool_result"] if isinstance(content, list) else []
        for block in results:
            yield from result_messages(block, calls.get(block.get("tool_use_id")) or {}, timestamp)
        if record.get("isCompactSummary"):
            yield Message(timestamp, "COMPACTION SUMMARY", content_text(content), is_detail=True)
        elif not results:
            origin = (record.get("origin") or {}).get("kind")
            if record.get("isMeta") and not origin:
                yield Message(timestamp, "CLAUDE CODE", content_text(content), is_detail=True)
            else:
                yield from prompt_messages(content_text(content), origin, timestamp)
    elif kind == "attachment" and (record.get("attachment") or {}).get("type") == "queued_command":
        # A message that was sent while the assistant was working.
        attachment = record["attachment"]
        origin = (attachment.get("origin") or {}).get("kind")
        if not origin and attachment.get("commandMode") != "prompt":
            origin = attachment.get("commandMode") or "unknown"
        yield from prompt_messages(content_text(attachment.get("prompt")), origin, timestamp)


def read_messages(transcript):
    messages, calls, unreadable = [], {}, 0
    with open(transcript.path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                record = json.loads(line)
            except ValueError:
                unreadable += 1
                continue
            if not record.get("isSidechain"):
                messages += record_messages(record, calls)
    if unreadable:
        print(f"warning: {unreadable} unreadable lines were skipped in {transcript.path}", file=sys.stderr)
    return messages


def messages_after(messages, since):
    """Return the messages of one transcript after the timestamp `since`.

    A message sent while the assistant was working
    can be recorded after a reply that has a later timestamp.
    Therefore, if `since` is the timestamp of a message,
    the messages recorded after that message are returned.
    """
    positions = [i for i, m in enumerate(messages) if m.timestamp == since]
    if positions:
        return messages[positions[-1] + 1 :]
    return [m for m in messages if m.timestamp > since]


def last_exchanges(conversations, count):
    """Return the part of all the conversations that begins with the first of their last `count` user messages."""
    prompts = sorted(m.timestamp for _, messages in conversations for m in messages if m.role == "USER")
    if len(prompts) <= count:
        return conversations
    start = prompts[-count]
    result = []
    for transcript, messages in conversations:
        # A transcript that begins at or after `start` is kept whole, because it can begin with replies.
        if messages and messages[0].timestamp < start:
            positions = [i for i, m in enumerate(messages) if m.role == "USER" and m.timestamp >= start]
            messages = messages[positions[0] :] if positions else []
        result.append((transcript, messages))
    return result


def print_conversation(transcript, messages, max_chars):
    print(f"##### TRANSCRIPT {describe(transcript)} #####\n")
    for message in messages:
        text = message.text
        if max_chars and len(text) > max_chars:
            text = f"{text[:max_chars]} [... {len(text) - max_chars} more characters]"
        print(f"===== {message.role} {message.timestamp} =====\n{text}\n")


def timestamp_argument(value):
    if not TIMESTAMP.fullmatch(value):
        raise argparse.ArgumentTypeError(f"{value!r} is neither a timestamp in the form 2026-01-15T09:30:00.000Z nor a leading part of one that includes at least the date")
    return value


def positive_integer(value):
    if not value.isdecimal() or int(value) == 0:
        raise argparse.ArgumentTypeError(f"{value!r} is not a positive integer")
    return int(value)


def main():
    parser = argparse.ArgumentParser(description=__doc__, epilog=EXAMPLES, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("session", nargs="*", help="a session name, the generated title of a transcript without a name, or the first characters of a session ID. A name selects each whole transcript that had the name at any time, and an ID selects one transcript")
    parser.add_argument("--list", action="store_true", help="list the ID, start time (UTC), initial working directory, and names of each transcript, or of the selected ones if a session is given")
    parser.add_argument("--project", metavar="DIR", help="consider only the transcripts of sessions that ran in DIR at any time (default: all transcripts)")
    parser.add_argument("--since", type=timestamp_argument, metavar="TIMESTAMP", help="print only the messages after this UTC timestamp. A leading part that includes at least the date, such as 2026-01-15, is accepted. In that case, the messages in the period that it names are also printed")
    parser.add_argument("--until", type=timestamp_argument, metavar="TIMESTAMP", help="print only the messages up to this UTC timestamp. A leading part that includes at least the date is accepted. In that case, the messages in the period that it names are also printed")
    parser.add_argument("--last", type=positive_integer, metavar="N", help="print only the last N user messages and the replies to them. Answers, rejections, and interruptions count as user messages")
    parser.add_argument("--details", action="store_true", help="also print the thinking, tool calls, tool results, compaction summaries, task notifications, messages from other agents, and text that Claude Code added, such as loaded skills and command output")
    parser.add_argument("--max-chars", type=positive_integer, metavar="N", help="print only the first N characters of each message")
    args = parser.parse_args()
    if not args.list and not args.session:
        parser.error("a session is required unless --list is given")
    if args.list and (args.since or args.until or args.last):
        parser.error("--list cannot be combined with --since, --until, or --last")

    paths = glob.glob(TRANSCRIPTS)
    if args.project:
        directory = os.path.abspath(os.path.expanduser(args.project))
        paths = [path for path in paths if ran_in(path, directory)]
    if not paths:
        sys.exit(f"No transcripts found in {TRANSCRIPTS}" + (f" for {directory}" if args.project else ""))
    transcripts = list(map(read_transcript, paths))
    if args.session:
        selected = {t.path: t for wanted in args.session for t in select_transcripts(transcripts, wanted)}
        transcripts = list(selected.values())
    transcripts.sort(key=lambda t: t.start)
    if args.list:
        print("\n".join(map(describe, transcripts)))
        return

    conversations = [(t, read_messages(t)) for t in transcripts]
    if not any(m.role == "USER" for _, messages in conversations for m in messages):
        print("warning: no message from the user was found", file=sys.stderr)
    if not args.details:
        conversations = [(t, [m for m in messages if not m.is_detail]) for t, messages in conversations]
    if args.since:
        conversations = [(t, messages_after(messages, args.since)) for t, messages in conversations]
    if args.until:
        conversations = [
            (t, [m for m in messages if m.timestamp <= args.until or m.timestamp.startswith(args.until)])
            for t, messages in conversations
        ]
    if args.last:
        conversations = last_exchanges(conversations, args.last)

    conversations = [(t, messages) for t, messages in conversations if messages]
    for transcript, messages in conversations:
        print_conversation(transcript, messages, args.max_chars)
    if conversations:
        print(f"Last message: {max(messages[-1].timestamp for _, messages in conversations)}")
    else:
        print("No messages in the requested range.")


if __name__ == "__main__":
    try:
        main()
        sys.stdout.flush()
    except BrokenPipeError:
        # The reader of the output, such as `head`, closed the pipe early.
        os.dup2(os.open(os.devnull, os.O_WRONLY), sys.stdout.fileno())
