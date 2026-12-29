#!/usr/bin/env python3
"""Check the ticket drafts in planning/backlog, and create them as GitHub issues.

  python3 planning/tickets.py                      check every draft
  python3 planning/tickets.py create A B           show what would be created
  python3 planning/tickets.py create A B --apply   create it

Once an issue exists, GitHub holds the truth. The draft is only its starting text.
"""
import argparse
import json
import re
import subprocess
import sys
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

BACKLOG = Path(__file__).resolve().parent / "backlog"
RELEASES = {
    "v0.1 · A cluster you can rebuild": "AB",
    "v0.2 · Trusted releases": "CDE",
    "v0.3 · Secure and observable": "FGH",
    "v1.0 · Independent rebuild": "I",
}
OPTIONAL = "X"
CARD = re.compile(r"^\[([A-Z]\d{2}[a-z]?)\] \S")
META = re.compile(r"^(\d+) h · (Easy|Medium|Hard) · (.+) · Needs (.+)$")
CRITERIA = ("Pass", "Challenge", "Evidence and recovery")


def load(folder=BACKLOG):
    """Return (phases, cards), or raise ValueError listing every problem found."""
    phases, cards, problems = {}, {}, []
    for file in sorted(Path(folder).glob("*.md")):
        intro, *entries = re.split(r"(?m)^## ", file.read_text(encoding="utf-8"))
        phase = file.stem
        phases[phase] = {"title": intro.splitlines()[0].removeprefix("# "),
                         "intro": "\n".join(intro.splitlines()[1:]).strip()}
        for entry in entries:
            title, _, rest = entry.partition("\n")
            match = CARD.match(title)
            blocks = [b.strip() for b in re.split(r"\n\s*\n", rest) if b.strip()]
            meta = META.match(blocks[0]) if blocks else None
            if not match or not meta:
                problems.append(f"{file.name}: bad heading or metadata near {title!r}")
                continue
            card = match.group(1)
            if card in cards:
                problems.append(f"{card}: defined twice")
            if not card.startswith(phase):
                problems.append(f"{card}: in the wrong file, {file.name}")
            for name in CRITERIA:
                if len(re.findall(rf"(?m)^- \[ \] \*\*{name}\*\* — \S", rest)) != 1:
                    problems.append(f"{card}: needs exactly one '{name}' criterion")
            needs = [] if meta.group(4) == "-" else meta.group(4).split()
            cards[card] = {"title": title.strip(), "phase": phase, "hours": int(meta.group(1)),
                           "difficulty": meta.group(2), "area": meta.group(3), "needs": needs,
                           "body": "\n\n".join(blocks[1:])}
    for card, data in cards.items():
        for need in data["needs"]:
            if need not in cards:
                problems.append(f"{card}: needs unknown ticket {need}")
    if not problems:
        try:
            tuple(TopologicalSorter({c: d["needs"] for c, d in cards.items()}).static_order())
        except CycleError as error:
            problems.append(f"tickets block each other in a loop: {error.args[1]}")
    if problems:
        raise ValueError("\n".join(problems))
    return phases, cards


def release_for(phase):
    return next((name for name, group in RELEASES.items() if phase in group), None)


def gh(*args):
    done = subprocess.run(["gh", *args], capture_output=True, text=True)
    if done.returncode:
        sys.exit(f"gh {' '.join(args[:3])} failed: {done.stderr.strip()}")
    return done.stdout.strip()


def create(wanted, phases, cards, apply):
    unknown = [p for p in wanted if p not in phases]
    if unknown:
        sys.exit(f"Unknown phase: {', '.join(unknown)}")
    known = {}
    if apply:
        for issue in json.loads(gh("issue", "list", "--state", "all", "--limit", "1000",
                                   "--json", "number,title")):
            found = re.match(r"^\[([A-Z](?:\d{2}[a-z]?)?)\]", issue["title"])
            if found:
                known[found.group(1)] = issue["number"]

    def make(key, title, body, extra, phase):
        if key in known:
            print(f"exists   #{known[key]} {title}")
            return
        if not apply:
            print(f"would create  {title}")
            return
        release = release_for(phase)
        milestone = ["--milestone", release] if release else []
        url = gh("issue", "create", "--title", title, "--body", body, *milestone, *extra)
        known[key] = int(url.rsplit("/", 1)[1])
        print(f"created  #{known[key]} {title}")

    # Every phase gets a parent issue, so the roadmap is complete from the start.
    for phase, data in phases.items():
        if phase == OPTIONAL and phase not in wanted:
            continue
        name = data["title"].split(" · ", 1)[1]
        make(phase, f"[{phase}] {name}", data["intro"], ["--type", "Feature"], phase)
    order = TopologicalSorter({c: d["needs"] for c, d in cards.items()}).static_order()
    for card in order:
        data = cards[card]
        if data["phase"] not in wanted:
            continue
        missing = [n for n in data["needs"] if apply and n not in known]
        if missing:
            sys.exit(f"{card} needs {', '.join(missing)}. Create that phase first.")
        extra = ["--type", "Task"]
        if apply:
            extra += ["--parent", str(known[data["phase"]])]
            if data["needs"]:
                extra += ["--blocked-by", ",".join(str(known[n]) for n in data["needs"])]
        body = (f"**Estimate** {data['hours']} h · **Difficulty** {data['difficulty']} · "
                f"**Area** {data['area']}\n\n{data['body']}")
        make(card, data["title"], body, extra, data["phase"])


def main():
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("command", nargs="?", choices=["check", "create"], default="check")
    parser.add_argument("phases", nargs="*")
    parser.add_argument("--apply", action="store_true", help="really create the issues")
    args = parser.parse_args()
    try:
        phases, cards = load()
    except ValueError as error:
        sys.exit(str(error))
    if args.command == "create":
        create(args.phases, phases, cards, args.apply)
        return
    required = [c for c in cards.values() if c["phase"] != OPTIONAL]
    print(f"ok: {len(required)} required tickets, {sum(c['hours'] for c in required)} h, "
          f"{len(cards) - len(required)} optional")


if __name__ == "__main__":
    main()
