#!/usr/bin/env python3
"""Enable and verify auto-merge for an eligible GitHub pull request."""

import argparse
import json
import subprocess
import sys


def github(*args):
    return subprocess.check_output(["gh", *args], text=True)


def checked_pr(args):
    pr = json.loads(github(
        "pr", "view", args.pr, "--repo", args.repo, "--json",
        "baseRefName,headRefOid,state,isDraft,autoMergeRequest,url",
    ))
    if pr["baseRefName"] != args.base:
        raise ValueError(
            f"Expected base {args.base}, found {pr['baseRefName']}. "
            "Resolve the target before requesting auto-merge."
        )
    if pr["headRefOid"] != args.head:
        raise ValueError(f"Expected head {args.head}, found {pr['headRefOid']}.")
    if pr["isDraft"] or pr["state"] not in {"OPEN", "MERGED"}:
        raise ValueError(f"Expected a ready or merged pull request, found {pr['state']}.")
    return pr


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", required=True, help="GitHub owner/repository")
    parser.add_argument("--pr", required=True, help="Pull request number")
    parser.add_argument("--base", required=True, help="Expected target branch")
    parser.add_argument("--head", required=True, help="Full verified head commit ID")
    parser.add_argument("--method", required=True, choices=("merge", "rebase", "squash"))
    args = parser.parse_args()

    try:
        pr = checked_pr(args)
        if pr["state"] == "OPEN" and pr["autoMergeRequest"] is None:
            github(
                "pr", "merge", args.pr, "--repo", args.repo, "--auto",
                f"--{args.method}", "--match-head-commit", args.head,
            )
            pr = checked_pr(args)

        if pr["state"] == "MERGED":
            print(f"Merged into {args.base}: {pr['url']}")
        elif pr["autoMergeRequest"] is not None:
            print(f"Auto-merge enabled into {args.base}: {pr['url']}")
        else:
            raise ValueError(f"GitHub did not enable auto-merge for {pr['url']}.")
    except (subprocess.CalledProcessError, OSError, ValueError) as error:
        print(error, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
