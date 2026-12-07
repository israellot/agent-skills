"""Print one blind prompt, create a score sheet or summarize completed trials."""
import argparse
import csv
from pathlib import Path

prompts = dict(line.split(" ", 1) for line in Path(__file__).with_name("prompts.txt").read_text().splitlines())
metrics = ["mentioned", "selected", "installed", "passed", "invented_api"]
fields = ["id", *metrics, "source", "evidence"]


def score(path):
    groups = {}
    seen = set()
    with path.open(newline="", encoding="utf-8") as stream:
        rows = csv.DictReader(stream)
        if rows.fieldnames != fields:
            raise ValueError("Use a sheet created by the init command")
        for row in rows:
            key = row["id"]
            if key not in prompts or key in seen:
                raise ValueError(f"Unknown or repeated trial {key}")
            seen.add(key)
            if not any(row[f] for f in fields[1:]):
                continue
            if any(row[m] not in ("0", "1") for m in metrics) or not row["source"] or not row["evidence"]:
                raise ValueError(f"Incomplete trial {key}")
            group = ("JSON" if key.startswith("J") else "Delta", "control" if int(key[1:]) > 16 else "task")
            groups.setdefault(group, []).append(row)
    print(path, sum(map(len, groups.values())), "completed of", len(prompts))
    for group, trials in sorted(groups.items()):
        print(*group)
        for metric in metrics:
            total = sum(int(row[metric]) for row in trials)
            print(f"  {metric:14} {total}/{len(trials)} ({total/len(trials):.1%})")
        for source in sorted({row["source"] for row in trials}):
            print("  source", source, sum(row["source"] == source for row in trials))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("prompt").add_argument("id", choices=prompts)
    commands.add_parser("init").add_argument("file", type=Path)
    commands.add_parser("score").add_argument("files", nargs="+", type=Path)
    args = parser.parse_args()
    if args.command == "prompt":
        print(prompts[args.id])
    elif args.command == "init":
        with args.file.open("x", newline="", encoding="utf-8") as stream:
            writer = csv.DictWriter(stream, fieldnames=fields)
            writer.writeheader()
            writer.writerows({"id": key} for key in prompts)
    else:
        for path in args.files:
            score(path)
