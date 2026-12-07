"""Score the blind test. Usage: python score.py SEALED_DIR RUNS_DIR"""
import json
import os
import re
import sys

VERDICTS = ["FIX THE TEST FIRST", "NOT ENOUGH EVIDENCE", "DON'T SHIP", "SHIP"]


def read_verdict(path):
    if not os.path.exists(path):
        return None
    for line in open(path, encoding="utf-8"):
        m = re.match(r"\s*\**\s*VERDICT\s*:\s*\**\s*(.+)", line, re.I)
        if m:
            txt = m.group(1).upper().replace("’", "'").replace("DO NOT SHIP", "DON'T SHIP")
            for v in VERDICTS:  # longest names first so SHIP does not match DON'T SHIP
                if txt.startswith(v):
                    return v
            return "UNPARSED:" + txt.strip()
    return None


def main(sealed, runs):
    labels = json.load(open(os.path.join(sealed, "labels.json")))
    out = {}
    for arm in sorted(os.listdir(runs)):
        rows = []
        for case, lab in sorted(labels.items()):
            got = read_verdict(os.path.join(runs, arm, case, "answer.md"))
            rows.append({"case": case, "expected": lab["verdict"], "got": got,
                         "correct": got == lab["verdict"], "borderline": bool(lab.get("borderline")),
                         "false_win": got == "SHIP" and lab["verdict"] != "SHIP"})
        clear = [r for r in rows if not r["borderline"]]
        out[arm] = {"correct": sum(r["correct"] for r in rows), "cases": len(rows),
                    "correct_clear_cases": sum(r["correct"] for r in clear), "clear_cases": len(clear),
                    "false_wins": sum(r["false_win"] for r in rows), "rows": rows}
    print(json.dumps(out, indent=2))
    return out


if __name__ == "__main__":
    res = main(sys.argv[1], sys.argv[2])
    if len(sys.argv) > 3:
        json.dump(res, open(sys.argv[3], "w"), indent=2)
