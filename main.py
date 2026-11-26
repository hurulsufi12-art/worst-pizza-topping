"""The Worst Pizza Topping -- make.fun entry.

Writes one funny line pitching a terrible pizza topping to
/output/entry.txt. Python stdlib only, deterministic, no network,
no model calls. The sealed scorer requires UTF-8 text of 1-200
characters, not only whitespace; that gate is checked here before
anything is written.
"""
from pathlib import Path
import sys

PARTS = {
    "intro": "New on the menu:",
    "name": "the Apology Pizza",
    "toppings": "wet socks, cold regret, and one anchovy in a tiny hat",
    "serving": "served lukewarm, as it deserves.",
}


def build_text():
    """Assemble the pitch from its named parts."""
    return "%s %s \u2014 %s, %s" % (
        PARTS["intro"],
        PARTS["name"],
        PARTS["toppings"],
        PARTS["serving"],
    )


class Gate:
    """The sealed scorer's validity gate, checked locally first."""

    MIN_LEN = 1
    MAX_LEN = 200

    def errors(self, text):
        problems = []
        if not self.MIN_LEN <= len(text) <= self.MAX_LEN:
            problems.append(
                "length %d outside %d-%d" % (len(text), self.MIN_LEN, self.MAX_LEN)
            )
        if not text.strip():
            problems.append("text is only whitespace")
        if "\n" in text or "\r" in text:
            problems.append("text must be a single line, no line breaks")
        try:
            text.encode("utf-8")
        except UnicodeEncodeError as exc:
            problems.append("not UTF-8: %s" % exc)
        return problems


def main():
    text = build_text()
    problems = Gate().errors(text)
    if problems:
        print("gate failed: " + "; ".join(problems), file=sys.stderr)
        return 1
    Path("/output").mkdir(parents=True, exist_ok=True)
    Path("/output/entry.txt").write_text(text, encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
