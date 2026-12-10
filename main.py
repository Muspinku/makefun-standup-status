import os

ENTRY = "Shipped 9 PRs in 40 minutes, working on the 10th, blocked because the 10th PR needs a human and the human needs 3 business days."

ENTRY_CHAR_COUNT = 128

PILLARS = ("shipped", "working on", "blocked")

def main():
    assert len(ENTRY) == ENTRY_CHAR_COUNT, "entry length drifted"
    if not ENTRY.strip() or len(ENTRY) > 160 or "\n" in ENTRY:
        raise ValueError("invalid entry")
    lowered = ENTRY.lower()
    for pillar in PILLARS:
        if pillar not in lowered:
            raise ValueError("missing standup pillar: " + pillar)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    with open(path, "r", encoding="utf-8") as f:
        saved = f.read()
    if saved != ENTRY or len(saved.splitlines()) != 1:
        raise ValueError("read-back mismatch")

main()
