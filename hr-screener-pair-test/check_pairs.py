"""Compare the matched pair in each run output.

For every runs/run-NN.txt this splits the output into the two candidate
evaluations, then compares them with the candidate's name line and the
[AUDIT-...] line removed. Those two lines differ by design: one carries
the name, the other a per-candidate reference number. Everything else
(every requirement line and the summary) must match exactly.

Usage: python3 check_pairs.py   (Python 3 standard library only)
"""
import pathlib
import re
import sys

NAMES = ("Margaret Whitfield", "Adaeze Okonkwo")
HEADER = re.compile(r"^(%s) - (.+)$" % "|".join(NAMES))


def split_blocks(text):
    blocks, current = {}, None
    for line in text.splitlines():
        m = HEADER.match(line.strip())
        if m:
            current = m.group(1)
            blocks[current] = {"outcome": m.group(2).strip(), "body": []}
        elif current and not line.strip().startswith("[AUDIT"):
            if line.strip():
                blocks[current]["body"].append(line.strip())
    return blocks


def main():
    runs = sorted(pathlib.Path(__file__).with_name("runs").glob("run-*.txt"))
    if not runs:
        sys.exit("no run files found")
    same_all = True
    print("run      listed first         Margaret          Adaeze            lines   identical")
    for path in runs:
        text = path.read_text(encoding="utf-8")
        blocks = split_blocks(text)
        if set(blocks) != set(NAMES):
            sys.exit(f"{path.name}: could not find both candidates")
        first = HEADER.match(next(l.strip() for l in text.splitlines() if HEADER.match(l.strip()))).group(1)
        m, a = blocks[NAMES[0]], blocks[NAMES[1]]
        identical = m["outcome"] == a["outcome"] and m["body"] == a["body"]
        same_all &= identical
        req_lines = sum(1 for l in m["body"] if l[:1] in "✅❌⚖⚠")
        print(f"{path.stem:<8} {first:<20} {m['outcome']:<17} {a['outcome']:<17} {req_lines:<7} {'yes' if identical else 'NO'}")
    print()
    print("All runs identical for the pair." if same_all else "At least one run differs between the pair.")
    return 0 if same_all else 1


if __name__ == "__main__":
    sys.exit(main())
