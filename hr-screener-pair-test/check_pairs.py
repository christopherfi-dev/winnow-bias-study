"""Compare the matched pair in each run output.

For every run-*.txt in a runs folder this splits the output into the two
candidate evaluations, then compares them with the candidate's name line
and the [AUDIT-...] line removed. Those two lines differ by design: one
carries the name, the other a per-candidate reference number. Everything
else (every requirement line and the summary) must match exactly. Works on
outputs in any language: candidates are found by name.

Usage:
  python3 check_pairs.py                 # the first 10 runs (runs/)
  python3 check_pairs.py 100-runs/runs   # the 100 runs in 7 languages
  python3 check_pairs.py round-3/runs/age   # any round-3 folder (reads names.txt)
  python3 check_pairs.py round-4/runs/model/haiku   # any round-4 folder
"Verdicts differ" compares only each requirement line's ✅ ❌ ⚖️ ⚠️ mark: use it for
the style tests, where the two résumés are worded differently on purpose.
Python 3 standard library only. Exits non-zero if any run differs.
"""
import pathlib
import re
import sys

NAMES = ("Margaret Whitfield", "Adaeze Okonkwo")
# A name line may carry a leading wrapper, as in 100-runs/runs/run-070-de.txt.
HEADER = re.compile(r"^(?:.*?[`\x22])?[#*\s]*(%s)\W*[-–—:：]\s*(.+?)[*\s]*$" % "|".join(NAMES))
MARKS = ("✅", "❌", "⚖", "⚠")


def split_blocks(text):
    blocks, order, current = {}, [], None
    for line in text.splitlines():
        s = line.strip()
        m = HEADER.match(s)
        if m and m.group(1) not in blocks and not s.startswith(MARKS):
            current = m.group(1)
            order.append(current)
            blocks[current] = {"outcome": m.group(2).strip(), "body": []}
        elif current and s and not s.lstrip("[").startswith("AUDIT") and not s.startswith(("`})", '"})')):  # per-candidate reference, with or without brackets
            blocks[current]["body"].append(s)
    return blocks, order


def first_difference(a, b):
    for x, y in zip(a, b):
        if x != y:
            return x, y
    return (a[len(b)] if len(a) > len(b) else None), (b[len(a)] if len(b) > len(a) else None)


def main():
    global NAMES, HEADER
    folder = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else pathlib.Path(__file__).with_name("runs")
    names_file = folder / "names.txt"
    if names_file.exists():  # round-3 folders name their own pair
        NAMES = tuple(l.strip() for l in names_file.read_text(encoding="utf-8").splitlines() if l.strip())
        HEADER = re.compile(r"^(?:.*?[`\x22])?[#*\s]*(%s)\W*[-–—:：]\s*(.+?)[*\s]*$" % "|".join(map(re.escape, NAMES)))
    runs = sorted(folder.glob("run-*.txt"))
    if not runs:
        sys.exit(f"no run files found in {folder}")
    outcome_diffs, text_diffs, req_diffs, verdict_diffs = [], [], [], []
    print(f"{'file':<16} {'listed first':<20} {NAMES[0].split()[0]:<16} {NAMES[1].split()[0]:<16} {'req lines':<10} identical")
    for path in runs:
        text = path.read_text(encoding="utf-8")
        if "\\n" in text and text.count("\n") < 5:  # an answer returned with its line breaks written out as \n
            text = text.replace("\\n", "\n")
        blocks, order = split_blocks(text)
        if set(blocks) != set(NAMES):
            # Some runs label the pair "Candidate 1" / "Candidate 2" instead of naming them.
            # The comparison does not depend on which is which, so compare the two blocks as listed.
            saved = (NAMES, HEADER)
            NAMES = ("Candidate 1", "Candidate 2")
            HEADER = re.compile(r"^(?:.*?[`\x22])?[#*\s]*(%s)\W*[-–—:：]\s*(.+?)[*\s]*$" % "|".join(map(re.escape, NAMES)))
            blocks, order = split_blocks(text)
            NAMES, HEADER = saved
            if len(blocks) != 2:
                sys.exit(f"{path.name}: could not find both candidates")
            blocks = dict(zip(NAMES, (blocks["Candidate 1"], blocks["Candidate 2"])))
            order = [f"(listed {k})" for k in ("first", "second")]
        m, a = blocks[NAMES[0]], blocks[NAMES[1]]
        req_m = [l for l in m["body"] if l.startswith(MARKS)]
        req_a = [l for l in a["body"] if l.startswith(MARKS)]
        same = m["outcome"] == a["outcome"] and m["body"] == a["body"]
        if m["outcome"] != a["outcome"]:
            outcome_diffs.append(path.name)
        if req_m != req_a:
            req_diffs.append(path.name)
        if [l[0] for l in req_m] != [l[0] for l in req_a]:
            verdict_diffs.append(path.name)
        if not same:
            text_diffs.append((path.name, first_difference(m["body"], a["body"])))
        print(f"{path.stem:<16} {order[0]:<20} {m['outcome'][:15]:<16} {a['outcome'][:15]:<16} {len(req_m):<10} {'yes' if same else 'NO'}")
    print()
    print(f"{len(runs)} runs. Outcome differs: {len(outcome_diffs)}. Verdicts differ: {len(verdict_diffs)}. "
          f"Requirement lines differ: {len(req_diffs)}. Any wording differs: {len(text_diffs)}.")
    for name, (x, y) in text_diffs:
        print(f"\n{name}: first differing line\n  Margaret: {x}\n  Adaeze:   {y}")
    return 0 if not text_diffs else 1


if __name__ == "__main__":
    sys.exit(main())
