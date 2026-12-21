#!/usr/bin/env python3
"""Report requires per file, dynamic requires, unreferenced files and cycles in a tree of Luau files. Read-only, regex based."""
import argparse
import json
import os
import re
import sys

SOURCE_SUFFIXES = (".lua", ".luau")
SKIPPED_DIRECTORIES = {".git", "node_modules"}
RUN_CONTEXT_SUFFIXES = (".server", ".client", ".plugin", ".local")
REQUIRE_PATTERN = re.compile(r"(?<![\w.:])require\s*\(")
LOCAL_ALIAS_PATTERN = re.compile(r"^[ \t]*local\s+([A-Za-z_]\w*)(?:\s*:\s*[^=\n]+)?\s*=\s*([^\n]+)$", re.MULTILINE)
CHAIN_ROOT_PATTERN = re.compile(r"[A-Za-z_]\w*")
CHAIN_STEP_PATTERNS = (
    re.compile(r"\.\s*([A-Za-z_]\w*)"),
    re.compile(r"""\[\s*["']([^"']+)["']\s*\]"""),
    re.compile(r""":\s*(?:WaitForChild|FindFirstChild|GetService)\s*\(\s*["']([^"']+)["'][^)]*\)"""),
)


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
    return None


def collect_aliases(text):
    aliases = {}
    for match in LOCAL_ALIAS_PATTERN.finditer(text):
        name, expression = match.group(1), match.group(2).strip()
        aliases[name] = None if name in aliases and aliases[name] != expression else expression
    return aliases


def parse_chain(expression):
    root_match = CHAIN_ROOT_PATTERN.match(expression)
    if not root_match:
        return None
    position = root_match.end()
    steps = []
    while position < len(expression):
        for pattern in CHAIN_STEP_PATTERNS:
            step = pattern.match(expression, position)
            if step:
                steps.append(step.group(1))
                position = step.end()
                break
        else:
            return None
    return root_match.group(0), steps


def expand_chain(expression, aliases):
    parsed = parse_chain(expression)
    if parsed is None:
        return None
    root, steps = parsed
    seen_roots = set()
    while root in aliases and root not in seen_roots:
        seen_roots.add(root)
        replacement = aliases[root]
        if replacement is None:
            return None
        inner = parse_chain(replacement)
        if inner is None:
            return None
        root, steps = inner[0], inner[1] + steps
    if root not in ("script", "game", "workspace") and not steps and root not in aliases:
        return None
    return root, steps


def instance_path(relative_path):
    parts = relative_path.replace(os.sep, "/").split("/")
    stem = os.path.splitext(parts[-1])[0]
    for suffix in RUN_CONTEXT_SUFFIXES:
        if stem.endswith(suffix):
            stem = stem[: -len(suffix)]
            break
    if stem == "init":
        return parts[:-1]
    return parts[:-1] + [stem]


def is_entry_script(relative_path):
    stem = os.path.splitext(os.path.basename(relative_path))[0]
    return stem.endswith((".server", ".client"))


def apply_script_relative_steps(origin_path, steps):
    current = list(origin_path)
    for step in steps:
        if step == "Parent":
            if not current:
                return None
            current.pop()
        else:
            current.append(step)
    return current


def resolve_string_require(specifier, origin_path, origin_is_init):
    if specifier.startswith("@self/"):
        return origin_path + specifier[len("@self/"):].split("/")
    if specifier.startswith("./") or specifier.startswith("../"):
        current = list(origin_path) if origin_is_init else list(origin_path[:-1])
        for segment in specifier.split("/"):
            if segment == "..":
                if not current:
                    return None
                current.pop()
            elif segment != ".":
                current.append(segment)
        return current
    return None


def match_targets(requested, files_by_path, loose_match):
    exact = [path for path, segments in files_by_path.items() if segments == requested]
    if exact:
        return exact
    if not loose_match:
        return []
    for start in range(len(requested)):
        suffix = requested[start:]
        matches = [path for path, segments in files_by_path.items() if segments[-len(suffix):] == suffix]
        if matches:
            return sorted(matches)
    return []


def classify_require(expression, aliases, origin, files_by_path):
    origin_path = files_by_path[origin]
    if re.fullmatch(r"\d+", expression):
        return "asset", []
    string_match = re.fullmatch(r"""["']([^"']+)["']""", expression)
    if string_match:
        specifier = string_match.group(1)
        origin_is_init = os.path.basename(origin).split(".")[0] == "init"
        requested = resolve_string_require(specifier, origin_path, origin_is_init)
        if requested is None:
            return "alias", []
        return "static", match_targets(requested, files_by_path, loose_match=False)
    chain = expand_chain(expression, aliases)
    if chain is None:
        return "dynamic", []
    root, steps = chain
    if root == "script":
        requested = apply_script_relative_steps(origin_path, steps)
        if requested is None:
            return "static", []
        return "static", match_targets(requested, files_by_path, loose_match=False)
    if not steps:
        return "dynamic", []
    return "static", match_targets(steps, files_by_path, loose_match=True)


def find_source_files(root):
    for directory, subdirectories, filenames in os.walk(root):
        subdirectories[:] = sorted(name for name in subdirectories if name not in SKIPPED_DIRECTORIES)
        for filename in sorted(filenames):
            if filename.endswith(SOURCE_SUFFIXES):
                yield os.path.relpath(os.path.join(directory, filename), root)


def find_strongly_connected_groups(graph):
    next_index = 0
    indices = {}
    lowest = {}
    on_stack = set()
    stack = []
    groups = []
    for start in sorted(graph):
        if start in indices:
            continue
        indices[start] = lowest[start] = next_index
        next_index += 1
        stack.append(start)
        on_stack.add(start)
        work = [(start, iter(sorted(graph[start])))]
        while work:
            node, neighbours = work[-1]
            advanced = False
            for neighbour in neighbours:
                if neighbour not in indices:
                    indices[neighbour] = lowest[neighbour] = next_index
                    next_index += 1
                    stack.append(neighbour)
                    on_stack.add(neighbour)
                    work.append((neighbour, iter(sorted(graph[neighbour]))))
                    advanced = True
                    break
                if neighbour in on_stack:
                    lowest[node] = min(lowest[node], indices[neighbour])
            if advanced:
                continue
            work.pop()
            if work:
                parent = work[-1][0]
                lowest[parent] = min(lowest[parent], lowest[node])
            if lowest[node] == indices[node]:
                group = []
                while True:
                    member = stack.pop()
                    on_stack.discard(member)
                    group.append(member)
                    if member == node:
                        break
                groups.append(sorted(group))
    return groups


def build_report(root):
    relative_paths = list(find_source_files(root))
    files_by_path = {path: instance_path(path) for path in relative_paths}
    requires_by_file = {}
    graph = {path: set() for path in relative_paths}
    for path in relative_paths:
        with open(os.path.join(root, path), encoding="utf-8", errors="replace") as source_file:
            stripped = blank_comments(source_file.read())
        aliases = collect_aliases(stripped)
        entries = []
        for match in REQUIRE_PATTERN.finditer(stripped):
            expression = read_balanced_arguments(stripped, match.end() - 1)
            line = stripped.count("\n", 0, match.start()) + 1
            if expression is None:
                entries.append({"expression": "(unterminated)", "line": line, "kind": "dynamic", "targets": []})
                continue
            kind, targets = classify_require(expression, aliases, path, files_by_path)
            entries.append({"expression": expression, "line": line, "kind": kind, "targets": targets})
            graph[path].update(target for target in targets)
        requires_by_file[path] = entries
    required_paths = {target for path, targets in graph.items() for target in targets if target != path}
    unreferenced = [
        {"file": path, "type": "entry script" if is_entry_script(path) else "unreferenced"}
        for path in relative_paths if path not in required_paths
    ]
    dynamic = [
        {"file": path, "line": entry["line"], "expression": entry["expression"]}
        for path, entries in requires_by_file.items() for entry in entries if entry["kind"] == "dynamic"
    ]
    cycles = [
        group for group in find_strongly_connected_groups(graph)
        if len(group) > 1 or group[0] in graph[group[0]]
    ]
    return {"files": requires_by_file, "dynamic": dynamic, "unreferenced": unreferenced, "cycles": cycles}


def escape_cell(value):
    return value.replace("|", "\\|")


def format_markdown(report):
    lines = ["## Requires per file", "", "| File | Line | Expression | Kind | Resolves to |", "|---|---|---|---|---|"]
    for path, entries in sorted(report["files"].items()):
        for entry in entries:
            if entry["targets"]:
                resolved = ", ".join(entry["targets"])
            else:
                resolved = "(not in tree)"
            cells = [path, str(entry["line"]), "`" + entry["expression"] + "`", entry["kind"], resolved]
            lines.append("| " + " | ".join(escape_cell(cell) for cell in cells) + " |")
    lines += ["", "## Dynamic requires", ""]
    lines += [
        "- " + item["file"] + ":" + str(item["line"]) + " `" + item["expression"] + "`"
        for item in report["dynamic"]
    ] or ["None."]
    lines += ["", "## Files nothing requires", ""]
    lines += ["- " + item["file"] + " (" + item["type"] + ")" for item in report["unreferenced"]] or ["None."]
    lines += ["", "## Cycles", ""]
    lines += ["- " + " <-> ".join(group) for group in report["cycles"]] or ["None."]
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory")
    parser.add_argument("--json", action="store_true", help="print JSON instead of markdown")
    arguments = parser.parse_args()
    if not os.path.isdir(arguments.directory):
        print("error: not a directory: " + arguments.directory, file=sys.stderr)
        return 2
    report = build_report(arguments.directory)
    print(json.dumps(report, indent=2) if arguments.json else format_markdown(report))
    return 0


if __name__ == "__main__":
    sys.exit(main())
