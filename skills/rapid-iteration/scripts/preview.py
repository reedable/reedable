#!/usr/bin/env python3
"""Manage a local develop branch as a preview of in-flight branches."""

import argparse
import os
from pathlib import Path
import subprocess
import sys

PREVIEW = "develop"
BASE = "origin/main"
BACKUP = "refs/preview/previous"


class PreviewError(Exception):
    pass


def find_worktree(repository):
    listing = subprocess.check_output(
        ["git", "-C", str(repository), "worktree", "list", "--porcelain", "-z"]
    )
    for record in os.fsdecode(listing).split("\0\0"):
        fields = record.split("\0")
        if f"branch refs/heads/{PREVIEW}" in fields:
            return Path(fields[0].removeprefix("worktree "))
    raise PreviewError(f"No worktree has {PREVIEW} checked out.")


class Preview:
    def __init__(self, repository):
        self.worktree = find_worktree(repository)
        # Git sets these for aliases and hooks. They would override the worktree.
        self.environment = {
            name: value for name, value in os.environ.items()
            if name not in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE", "GIT_PREFIX")
        }
        common = self.read("rev-parse", "--path-format=absolute", "--git-common-dir")
        self.tracking_file = Path(common) / "preview-branches"

    def run(self, *args, **options):
        sys.stdout.flush()
        return subprocess.run(
            ["git", "-C", str(self.worktree), *args], env=self.environment, **options
        )

    def read(self, *args):
        return self.run(*args, check=True, stdout=subprocess.PIPE, text=True).stdout.strip()

    def is_success(self, *args):
        return self.run(
            *args, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL
        ).returncode == 0

    def is_merging(self):
        return self.is_success("rev-parse", "--quiet", "--verify", "MERGE_HEAD")

    def is_ancestor(self, ref, descendant):
        return self.is_success("merge-base", "--is-ancestor", ref, descendant)

    def list_tracked(self):
        if not self.tracking_file.exists():
            return []
        return self.tracking_file.read_text(encoding="utf-8").split()

    def write_tracked(self, branches):
        self.tracking_file.write_text(
            "".join(f"{branch}\n" for branch in branches), encoding="utf-8"
        )

    def untrack(self, removed):
        self.write_tracked([b for b in self.list_tracked() if b not in removed])

    def find_ref(self, branch):
        for ref in (f"refs/heads/{branch}", f"refs/remotes/origin/{branch}"):
            if self.is_success("show-ref", "--verify", ref):
                return ref
        return None

    def validate_clean(self):
        if self.is_merging():
            raise PreviewError(
                f"A merge is in progress in {self.worktree}. "
                "Commit it or run git merge --abort."
            )
        if self.read("status", "--porcelain"):
            raise PreviewError(f"Uncommitted or untracked files in {self.worktree}.")

    def validate_no_unique_commits(self, force=False):
        unique = self.read(
            "log", "--oneline", "--no-merges", "HEAD",
            "--not", f"--exclude={PREVIEW}", "--branches", "--remotes",
        )
        if not unique:
            return
        message = f"Commits on {PREVIEW} that are on no other branch:\n{unique}"
        if not force:
            raise PreviewError(
                f"{message}\nMove them to another branch, or use rebuild --force to discard them."
            )
        print(f"Discarding commits. {message}")

    def validate_not_awaiting_merge(self, force=False):
        remote = f"origin/{PREVIEW}"
        if not self.is_success("show-ref", "--verify", f"refs/remotes/{remote}"):
            return
        if force or self.is_ancestor(remote, BASE):
            return
        raise PreviewError(
            f"{remote} has commits that {BASE} lacks, so a pull request from {PREVIEW} "
            "may be open. Rebuild after it merges, or use rebuild --force."
        )

    def validate_rebuild(self, force=False):
        self.validate_clean()
        self.validate_no_unique_commits(force)
        self.run("fetch", "origin", check=True)
        self.validate_not_awaiting_merge(force)

    def merge(self, branch, ref):
        if self.is_ancestor(ref, "HEAD"):
            print(f"Up to date: {branch}")
            return
        print(f"Merging: {branch}")
        merged = self.run(
            "-c", "rerere.enabled=true", "-c", "rerere.autoupdate=true",
            "merge", "--no-ff", "-m", f"Merge branch '{branch}' into {PREVIEW}", ref,
        )
        if merged.returncode == 0:
            return
        if not self.is_merging():
            raise PreviewError(f"Could not merge {branch}.")
        conflicts = self.read("diff", "--name-only", "--diff-filter=U")
        if conflicts:
            raise PreviewError(
                f"Unresolved conflicts from {branch} in {self.worktree}:\n{conflicts}\n"
                "Resolve and commit them, then run update."
            )
        if self.run("commit", "--no-edit").returncode != 0:
            raise PreviewError(f"Could not commit the merge of {branch}.")
        print(f"Resolved from recordings: {branch}")

    def merge_tracked(self):
        for branch in self.list_tracked():
            ref = self.find_ref(branch)
            if ref is None:
                print(f"No longer exists, untracked: {branch}")
                self.untrack([branch])
            else:
                self.merge(branch, ref)

    def add(self, branches):
        self.validate_clean()
        for branch in branches:
            if branch in ("main", PREVIEW):
                raise PreviewError(f"Cannot preview {branch}.")
            ref = self.find_ref(branch)
            if ref is None:
                raise PreviewError(f"No such branch: {branch}")
            if self.is_ancestor(ref, BASE):
                raise PreviewError(f"{branch} has nothing that {BASE} lacks.")
        # Track every branch first so that update can continue after a conflict.
        self.write_tracked(dict.fromkeys([*self.list_tracked(), *branches]))
        for branch in dict.fromkeys(branches):
            self.merge(branch, self.find_ref(branch))

    def update(self):
        self.validate_clean()
        self.merge_tracked()

    def remove(self, branches):
        self.validate_rebuild()
        for branch in branches:
            if branch not in self.list_tracked():
                raise PreviewError(f"Not tracked: {branch}")
        self.untrack(branches)
        self.reset_and_merge()

    def rebuild(self, force=False):
        self.validate_rebuild(force)
        self.reset_and_merge()

    def reset_and_merge(self):
        for branch in self.list_tracked():
            ref = self.find_ref(branch)
            if ref and self.is_ancestor(ref, BASE):
                print(f"Landed, untracked: {branch}")
                self.untrack([branch])
        self.run("update-ref", BACKUP, "HEAD", check=True)
        self.run("reset", "--hard", BASE, check=True)
        self.merge_tracked()

    def print_status(self):
        print(f"{PREVIEW}: {self.worktree}")
        behind = self.read("rev-list", "--count", f"HEAD..{BASE}")
        print(f"Behind {BASE} as last fetched: {behind}")
        if self.is_merging():
            print("A merge is in progress.")
        branches = self.list_tracked()
        if not branches:
            print("No tracked branches.")
        for branch in branches:
            ref = self.find_ref(branch)
            if ref is None:
                state = "no longer exists"
            elif self.is_ancestor(ref, BASE):
                state = "landed"
            elif self.is_ancestor(ref, "HEAD"):
                state = "included"
            else:
                state = f"commits to merge: {self.read('rev-list', '--count', f'HEAD..{ref}')}"
            print(f"  {branch}  {state}")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--repository", type=Path, default=Path.cwd(),
        help="Repository or any of its worktrees (default: current directory)",
    )
    commands = parser.add_subparsers(dest="command", required=True)
    add = commands.add_parser("add", help="Merge branches and track them")
    add.add_argument("branches", nargs="+", metavar="BRANCH")
    commands.add_parser("update", help="Merge new commits from tracked branches")
    remove = commands.add_parser("remove", help="Untrack branches and rebuild without them")
    remove.add_argument("branches", nargs="+", metavar="BRANCH")
    rebuild = commands.add_parser(
        "rebuild", help=f"Reset to {BASE} and merge tracked branches that have not landed"
    )
    rebuild.add_argument(
        "--force", action="store_true", help=f"Rebuild even if {PREVIEW} has commits found nowhere else or awaiting merge"
    )
    commands.add_parser("status", help="Show tracked branches")
    args = parser.parse_args()

    try:
        preview = Preview(args.repository.expanduser())
        if args.command == "add":
            preview.add(args.branches)
        elif args.command == "update":
            preview.update()
        elif args.command == "remove":
            preview.remove(args.branches)
        elif args.command == "rebuild":
            preview.rebuild(args.force)
        else:
            preview.print_status()
    except (OSError, PreviewError, subprocess.CalledProcessError) as error:
        sys.stdout.flush()
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
