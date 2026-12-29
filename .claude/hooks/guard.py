#!/usr/bin/env python3
"""Stop agent shell commands that could reach outside the lab.

The lab is one kind cluster named "forge" on a machine that also runs other containers.
This catches slips, not a determined bypass: it cannot see inside scripts or make targets,
so those must name the cluster themselves.
"""
import json
import re
import shlex
import sys

CLUSTER = "forge"
CONTEXT = f"kind-{CLUSTER}"
CONTEXT_FLAG = {"kubectl": "--context", "helm": "--kube-context", "cilium": "--context",
                "istioctl": "--context", "argocd": "--kube-context"}
# Subcommands that never contact a cluster.
LOCAL_ONLY = {"kubectl": {"kustomize", "completion"},
              "helm": {"template", "lint", "repo", "pull", "show", "search", "package",
                       "dependency", "version", "completion"},
              "cilium": {"completion"}, "istioctl": {"completion"},
              "argocd": {"completion"}}
WRAPPERS = {"sudo", "command", "env", "time", "nohup", "exec", "xargs"}


def commands(text):
    """Split a shell line into simple commands, each a list of words."""
    text = re.sub(r"\\\n", " ", text)
    for part in re.split(r"\|\||&&|[;|&\n]|\$\(|`|[()]", text):
        try:
            words = shlex.split(part, comments=True)
        except ValueError:
            words = part.split()
        while words and (words[0] in WRAPPERS or re.match(r"^\w+=", words[0])):
            words = words[1:]
        if words:
            yield words


def value_of(words, *flags):
    for i, word in enumerate(words):
        for flag in flags:
            if word == flag and i + 1 < len(words):
                return words[i + 1]
            if word.startswith(flag + "="):
                return word.split("=", 1)[1]
    return None


def problem(text):
    """Return why the command is refused, or None."""
    for words in commands(text):
        tool, args = words[0].rsplit("/", 1)[-1], words[1:]
        if "--help" in args or "-h" in args[-1:]:
            continue
        if tool in CONTEXT_FLAG:
            if args[:1] and args[0] in LOCAL_ONLY[tool]:
                continue
            if "version" in args and "--client" in args:
                continue
            if value_of(args, CONTEXT_FLAG[tool]) != CONTEXT:
                return f"{tool} must name the lab cluster: add {CONTEXT_FLAG[tool]} {CONTEXT}"
        elif tool == "kind" and args[:1] in (["create"], ["delete"]) and args[1:2] in (["cluster"], ["clusters"]):
            if value_of(args, "--name", "-n") != CLUSTER or "--all" in args:
                return f"kind may only create or delete the lab cluster: add --name {CLUSTER}"
        elif tool == "docker":
            if "prune" in args:
                return "docker prune also removes things that belong to other projects"
            verbs = args[1:] if args[:1] in (["container"], ["volume"], ["network"]) else args
            if verbs[:1] and verbs[0] in {"rm", "stop", "kill", "restart", "pause"}:
                names = [w for w in verbs[1:] if not w.startswith("-")]
                if not names or any(not n.startswith(CLUSTER) for n in names):
                    return f"docker {verbs[0]} is limited to names that start with '{CLUSTER}'"
            if args[:1] == ["compose"] and "down" in args and value_of(args, "-p", "--project-name") != CLUSTER:
                return f"docker compose down needs -p {CLUSTER}"
    return None


def main():
    reason = problem(json.load(sys.stdin).get("tool_input", {}).get("command", ""))
    if reason:
        print(f"Blocked by .claude/hooks/guard.py: {reason}", file=sys.stderr)
        sys.exit(2)


if __name__ == "__main__":
    main()
