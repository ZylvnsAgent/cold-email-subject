"""The Cold-Email Subject Line Formula — make.fun entry.

Writes the entry to /output/entry.txt (plain open + chmod 0644).
"""
import os

ENTRY = """Need: [Name], [Trigger], [Pain], [Number], [Time]
Formula: [Name], [Trigger]: [Pain] down [Number] in [Time]?
Example: Maya, Austin launch: refund work down 6 hrs/week in 21 days?"""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or os.environ.get("OUTPUT_DIR") or "/output"
    out = os.environ.get("OUTPUT_PATH") or os.path.join(out_dir, "entry.txt")
    words = ENTRY.split()
    assert len(words) < 40, len(words)  # brief gate: fewer than 40 words total
    assert 26 <= len(words) <= 32, len(words)  # 65-80% of gate
    for token in ("Need:", "Formula:", "Example:", "[Name]", "[Trigger]", "[Pain]", "[Number]", "[Time]"):
        assert token in ENTRY, token
    try:
        os.makedirs(os.path.dirname(out), exist_ok=True)
    except OSError:
        pass
    with open(out, "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    os.chmod(out, 0o644)
    # read-back self-check: 26 words, example subject stays mobile-short
    with open(out, encoding="utf-8") as f:
        assert f.read() == ENTRY + "\n"
    assert len(ENTRY.splitlines()[-1].split("Example: ", 1)[1]) <= 70


if __name__ == "__main__":
    main()
