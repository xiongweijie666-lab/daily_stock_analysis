"""Check the dated DSA stock summary before reserving a lunch run as complete."""
from pathlib import Path
import re
import sys


COUNT = re.compile(r"^>\s*(?:共分析\s*|Analyzed\s*)?\*{0,2}([0-9]+)\*{0,2}\s*(?:只(?:股票)?|stocks?)\s*\|", re.I | re.M)
ROW = re.compile(
    r"^\s*(?:[^\w*\s]+\s+)?\*\*[^*\n]+\(([0-9]{6})\)\*\*\s*"
    r"(?:[:：]|[^\w\s|])\s*[^|\n]+?\s*\|\s*(?:评分|Score)\s*[:：]?\s*([0-9]{1,3})(?=\s*\||\s*$)",
    re.I,
)


def dated_summary(path, day):
    if not path.is_file() or path.stat().st_size > 5_000_000:
        return False
    try:
        heading, _, body = path.read_text(encoding="utf-8-sig").partition("\n")
    except UnicodeDecodeError:
        return False
    summary = body.partition("\n---\n")[0]
    count = COUNT.search(summary)
    rows = [m.groups() for line in summary.splitlines() if (m := ROW.match(line))]
    return (heading.startswith("# ") and day in heading and count is not None
            and len(rows) == len({code for code, _ in rows}) == int(count[1])
            and all(int(score) <= 100 for _, score in rows))


if __name__ == "__main__":
    raise SystemExit(0 if dated_summary(Path(sys.argv[1]), sys.argv[2]) else 1)
