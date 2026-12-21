#!/usr/bin/env python3
"""List every remote call site and handler in a tree of Luau files. Read-only, regex based."""
import argparse
import json
import os
import re
import sys

SOURCE_SUFFIXES = (".lua", ".luau")
SKIPPED_DIRECTORIES = {".git", "node_modules"}
CALL_METHODS = {
    "FireServer": "client to server",
    "InvokeServer": "client to server",
    "FireClient": "server to client",
    "FireAllClients": "server to client",
    "InvokeClient": "server to client",
}
SIGNAL_DIRECTIONS = {
    "OnServerEvent": "client to server",
    "OnClientEvent": "server to client",
}
INVOKE_CALLBACK_DIRECTIONS = {
    "OnServerInvoke": "client to server",
    "OnClientInvoke": "server to client",
}
CALL_PATTERN = re.compile(r"[:.]\s*(" + "|".join(CALL_METHODS) + r")\s*\(")
SIGNAL_PATTERN = re.compile(r"\.\s*(OnServerEvent|OnClientEvent)\s*[:.]\s*(Connect|ConnectParallel|Once|Wait)\s*\(")
INVOKE_CALLBACK_PATTERN = re.compile(r"\.\s*(OnServerInvoke|OnClientInvoke)\s*=(?!=)\s*")
LOCAL_ALIAS_PATTERN = re.compile(r"^[ \t]*local\s+([A-Za-z_]\w*)(?:\s*:\s*[^=\n]+)?\s*=\s*([^\n]+)$", re.MULTILINE)
QUOTED_NAME_PATTERN = re.compile(r"""["']([^"']+)["']""")
FUNCTION_PARAMETERS_PATTERN = re.compile(r"function\s*[\w.:]*\s*\(([^)]*)\)")
OPENING_BRACKETS = {")": "(", "]": "["}


def long_bracket_level(text, index):
    if text[index] != "[":
        return None
    cursor = index + 1
    while cursor < len(text) and text[cursor] == "=":
        cursor += 1
    if cursor < len(text) and text[cursor] == "[":
        return cursor - index - 1
    return None


def blank_comments(text):
    characters = list(text)
    index = 0
    length = len(text)
    while index < length:
        character = text[index]
        if character in "\"'`":
            index += 1
            while index < length and text[index] != character:
                if text[index] == "\n" and character != "`":
                    break
                index += 2 if text[index] == "\\" else 1
            index += 1
        elif text.startswith("--", index):
            level = long_bracket_level(text, index + 2) if index + 2 < length else None
            if level is None:
                end = text.find("\n", index)
                end = length if end == -1 else end
            else:
                closing = text.find("]" + "=" * level + "]", index)
                end = length if closing == -1 else closing + level + 2
            for position in range(index, end):
                if characters[position] != "\n":
                    characters[position] = " "
            index = end
        else:
            level = long_bracket_level(text, index)
            if level is None:
                index += 1
            else:
                closing = text.find("]" + "=" * level + "]", index)
                index = length if closing == -1 else closing + level + 2
    return "".join(characters)


def read_receiver(text, end):
    cursor = end - 1
    while cursor >= 0 and text[cursor] in " \t\r\n":
        cursor -= 1
    stop = cursor + 1
    pending_brackets = []
    while cursor >= 0:
        character = text[cursor]
        if character in OPENING_BRACKETS:
            pending_brackets.append(OPENING_BRACKETS[character])
        elif pending_brackets:
            if character == pending_brackets[-1]:
                pending_brackets.pop()
        elif not (character.isalnum() or character in "_.:"):
            break
        cursor -= 1
    return re.sub(r"\s+", " ", text[cursor + 1:stop]).strip()


def read_balanced_arguments(text, open_index):
    depth = 0
    index = open_index
    quote = None
    while index < len(text):
        character = text[index]
        if quote:
            if character == "\\":
                index += 1
            elif character == quote:
                quote = None
        elif character in "\"'`":
            quote = character
        elif character in "([{":
            depth += 1
        elif character in ")]}":
            depth -= 1
            if depth == 0:
                return re.sub(r"\s+", " ", text[open_index + 1:index]).strip()
        index += 1
    return "(unterminated)"


def collect_aliases(text):
    aliases = {}
    for match in LOCAL_ALIAS_PATTERN.finditer(text):
        name, expression = match.group(1), match.group(2).strip()
        aliases[name] = None if name in aliases and aliases[name] != expression else expression
    return aliases


def resolve_remote_name(receiver, aliases):
    expression = receiver
    for _ in range(8):
        quoted = QUOTED_NAME_PATTERN.findall(expression)
        if quoted:
            return quoted[-1]
        if expression in aliases and aliases[expression]:
            expression = aliases[expression]
            continue
        break
    if re.fullmatch(r"[\w.]+", expression):
        return expression.split(".")[-1]
    return "?"


def line_number(text, index):
    return text.count("\n", 0, index) + 1


def describe_handler_parameters(text, start):
    window = text[start:start + 300]
    match = FUNCTION_PARAMETERS_PATTERN.match(window.lstrip())
    if match:
        return "(" + re.sub(r"\s+", " ", match.group(1)).strip() + ")"
    identifier = re.match(r"\s*([\w.:]+)", window)
    return "handler " + identifier.group(1) if identifier else "?"


def scan_source(text, relative_path):
    stripped = blank_comments(text)
    aliases = collect_aliases(stripped)
    sites = []

    def add_site(match_start, kind, direction, role, shape):
        receiver = read_receiver(stripped, match_start)
        sites.append({
            "remote": resolve_remote_name(receiver, aliases),
            "kind": kind,
            "direction": direction,
            "role": role,
            "receiver": receiver,
            "shape": shape,
            "file": relative_path,
            "line": line_number(stripped, match_start),
        })

    for match in CALL_PATTERN.finditer(stripped):
        method = match.group(1)
        arguments = read_balanced_arguments(stripped, match.end() - 1)
        add_site(match.start(), method, CALL_METHODS[method], "call", arguments)
    for match in SIGNAL_PATTERN.finditer(stripped):
        signal = match.group(1)
        if match.group(2) == "Wait":
            shape = "(yields for next event)"
        else:
            shape = describe_handler_parameters(stripped, match.end())
        add_site(match.start(), signal, SIGNAL_DIRECTIONS[signal], "handler", shape)
    for match in INVOKE_CALLBACK_PATTERN.finditer(stripped):
        callback = match.group(1)
        shape = describe_handler_parameters(stripped, match.end())
        add_site(match.start(), callback, INVOKE_CALLBACK_DIRECTIONS[callback], "handler", shape)
    return sites


def find_source_files(root):
    for directory, subdirectories, filenames in os.walk(root):
        subdirectories[:] = sorted(name for name in subdirectories if name not in SKIPPED_DIRECTORIES)
        for filename in sorted(filenames):
            if filename.endswith(SOURCE_SUFFIXES):
                yield os.path.join(directory, filename)


def scan_tree(root):
    sites = []
    for path in find_source_files(root):
        with open(path, encoding="utf-8", errors="replace") as source_file:
            sites.extend(scan_source(source_file.read(), os.path.relpath(path, root)))
    sites.sort(key=lambda site: (site["remote"], site["role"], site["file"], site["line"]))
    return sites


def escape_cell(value):
    return value.replace("|", "\\|")


def format_markdown(sites):
    lines = [
        "| Remote | Member | Direction | Role | Receiver | Arguments or handler | Location |",
        "|---|---|---|---|---|---|---|",
    ]
    for site in sites:
        cells = [
            site["remote"], site["kind"], site["direction"], site["role"],
            "`" + site["receiver"] + "`", "`" + site["shape"] + "`",
            site["file"] + ":" + str(site["line"]),
        ]
        lines.append("| " + " | ".join(escape_cell(cell) for cell in cells) + " |")
    lines.append("")
    remote_names = {site["remote"] for site in sites}
    lines.append(str(len(sites)) + " sites across " + str(len(remote_names)) + " remotes.")
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("--json", action="store_true", help="print JSON instead of a markdown table")
    arguments = parser.parse_args()
    if not os.path.isdir(arguments.directory):
        print("error: not a directory: " + arguments.directory, file=sys.stderr)
        return 2
    sites = scan_tree(arguments.directory)
    print(json.dumps(sites, indent=2) if arguments.json else format_markdown(sites))
    return 0


if __name__ == "__main__":
    sys.exit(main())
