"""Sync a VS Code workspace to the shared .workspace and matching worktrees."""

import argparse
import getpass
import json
import os
from pathlib import Path
import re
import shutil
import stat
import subprocess
import sys
import tempfile


def git(directory, *args):
    return subprocess.check_output(["git", "-C", str(directory), *args])


def matching_folders(root, branch, workspace):
    folders = {}
    branch_field = f"branch refs/heads/{branch}"
    for repository in [root, *sorted(root.iterdir())]:
        if not repository.is_dir():
            continue
        if not (repository / ".git").exists() and not (
            (repository / "HEAD").is_file() and (repository / "objects").is_dir()
        ):
            continue
        listing = os.fsdecode(git(repository, "worktree", "list", "--porcelain", "-z"))
        for record in listing.split("\0\0"):
            fields = record.split("\0")
            if not fields[0].startswith("worktree ") or branch_field not in fields:
                continue
            path = Path(fields[0].removeprefix("worktree ")).resolve()
            if path.is_dir() and path not in folders:
                folders[path] = {
                    "name": repository.name,
                    "path": Path(os.path.relpath(path, workspace.parent)).as_posix(),
                }
    return list(folders.values())


def jsonc_as_json(source):
    # Mask comments and trailing commas so JSON offsets still index the source.
    tokens = re.compile(r'"(?:[^"\\]|\\.)*"|//[^\r\n]*|/\*[\s\S]*?\*/')
    masked = tokens.sub(
        lambda match: re.sub(r"[^\r\n]", " ", match[0])
        if match[0].startswith("/") else match[0],
        source,
    )
    tokens = re.compile(r'"(?:[^"\\]|\\.)*"|,(?=\s*[}\]])')
    return tokens.sub(lambda match: " " if match[0] == "," else match[0], masked)


def update_folders(source, folders):
    clean = jsonc_as_json(source)
    content = json.loads(clean)
    if not isinstance(content, dict) or not isinstance(content.get("folders"), list):
        raise ValueError("Existing workspace must contain a top-level folders array.")
    if content["folders"] == folders:
        return source

    decoder = json.JSONDecoder()
    whitespace = re.compile(r"\s*")
    offset = clean.index("{") + 1
    while True:
        key, offset = decoder.raw_decode(clean, whitespace.match(clean, offset).end())
        offset = clean.index(":", offset) + 1
        start = whitespace.match(clean, offset).end()
        _, end = decoder.raw_decode(clean, start)
        if key == "folders":
            indent = re.match(r"[ \t]*", source[source.rfind("\n", 0, start) + 1:])[0]
            replacement = json.dumps(folders, indent=2, ensure_ascii=True)
            replacement = replacement.replace("\n", "\n" + indent)
            return source[:start] + replacement + source[end:]
        offset = clean.index(",", end) + 1


def write_workspace(workspace, content):
    workspace.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary = tempfile.mkstemp(dir=workspace.parent)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as file:
            file.write(content)
        if workspace.exists():
            os.chmod(temporary, stat.S_IMODE(workspace.stat().st_mode))
        os.replace(temporary, workspace)
    finally:
        Path(temporary).unlink(missing_ok=True)


def desktop_command(workspace, story=None):
    if sys.platform == "darwin":
        session = subprocess.run(
            ["launchctl", "print", f"gui/{os.getuid()}"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
        )
        if session.returncode != 0 or Path("/dev/console").owner() != getpass.getuser():
            return None
    elif sys.platform != "win32" and not (
        os.environ.get("DISPLAY") or os.environ.get("WAYLAND_DISPLAY")
    ):
        return None

    paths = [str(workspace)]
    if story is not None and story.is_file():
        paths.append(str(story))

    code = shutil.which("code")
    if code:
        return [code, *paths]
    if sys.platform == "darwin":
        return ["open", "-b", "com.microsoft.VSCode", *paths]
    return None


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", type=Path, required=True, help="Directory containing the repositories")
    parser.add_argument("--branch", required=True, help="Exact local branch name")
    parser.add_argument("--workspace", type=Path, help="Existing or preferred workspace path")
    parser.add_argument("--story", type=Path, help="Story Markdown file to open if it exists")
    parser.add_argument("--no-open", action="store_true", help="Only sync the file")
    args = parser.parse_args()

    try:
        root = args.root.expanduser().resolve(strict=True)
        if not root.is_dir():
            raise ValueError("--root must be a directory.")
        if args.branch.startswith("-") or args.branch.startswith("refs/"):
            raise ValueError("Use a short local branch name such as bugfix/example.")
        git(root, "check-ref-format", f"refs/heads/{args.branch}")
        workspace_directory = root / ".workspace"
        default = workspace_directory / f"{args.branch}.code-workspace"
        workspace = (args.workspace or default).expanduser().resolve()
        if workspace.suffix != ".code-workspace":
            raise ValueError("Use a .code-workspace file.")
        worktrees = matching_folders(root, args.branch, workspace)
        folders = [
            {
                "name": workspace_directory.name,
                "path": Path(os.path.relpath(workspace_directory, workspace.parent)).as_posix(),
            },
            *worktrees,
        ]
        if workspace.exists():
            original = workspace.read_bytes().decode("utf-8")
            content = update_folders(original, folders)
        elif worktrees:
            original = None
            content = json.dumps({"folders": folders}, indent=2) + "\n"
        else:
            raise ValueError(f"No checked-out worktrees found for {args.branch}.")
        workspace_directory.mkdir(exist_ok=True)
        if content != original:
            write_workspace(workspace, content)
        print(f"{'Synced' if content != original else 'Unchanged'}: {workspace}")
        for folder in folders:
            print(f"  {folder['name']}: {folder['path']}")
        if not worktrees:
            print("No matching worktrees remain.")
    except (OSError, ValueError, subprocess.CalledProcessError) as error:
        parser.exit(1, f"{error}\n")

    if not args.no_open:
        try:
            story = args.story.expanduser().resolve() if args.story is not None else None
            command = desktop_command(workspace, story)
            if command is None:
                print("VS Code was not opened because no desktop launcher was available.")
            else:
                subprocess.run(command, check=True)
                print("Sent the workspace to VS Code.")
        except (OSError, subprocess.CalledProcessError) as error:
            print(f"The workspace was saved. VS Code launch failed: {error}", file=sys.stderr)


if __name__ == "__main__":
    main()
