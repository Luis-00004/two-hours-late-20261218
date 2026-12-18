"""Write one short excuse for waking up two hours late.

The alarm negotiated: it offered nine more minutes, the employee signed
without reading, and the fine print turned a snooze into a contract.
Stdlib only, deterministic, no input.
"""

import sys
from pathlib import Path

EXCUSE = (
    "Sorry I'm late: my alarm offered nine more minutes, I signed "
    "without reading, and the fine print cost two hours and my dignity."
)


def main(argv=None):
    args = sys.argv[1:] if argv is None else argv
    output = Path(args[0]) if args else Path("entry.txt")
    output.write_text(EXCUSE + "\n", encoding="utf-8")
    print(EXCUSE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
