"""One calm, funny status line for a 3 a.m. production outage.

Gate: /output/entry.txt, UTF-8, at most 140 characters.
Judge order: keeps a tired engineer and a nervous customer calm,
gets a real smile, lands in one breath. Candidates carry scores in
that order; the emitted line must beat every runner-up and the cap.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class StatusLine:
    text: str
    calming: int
    smile: int
    one_breath: int

    @property
    def total(self):
        return self.calming + self.smile + self.one_breath


RUNNERS_UP = [
    StatusLine("We are down, we are on it, and the coffee is doing "
               "its job: updates every 15 minutes until the graphs "
               "behave.", 4, 4, 4),
    StatusLine("Something broke at 3 a.m., which is rude of it; "
               "engineers are awake and your data is safe.", 4, 4, 4),
    StatusLine("Currently experiencing an unplanned nap; please hold "
               "while we negotiate with the servers.", 3, 4, 4),
]

# "Napping" softens the outage, "woken the engineers, not your data"
# reassures on the thing customers actually fear, and the promised
# update time gives the joke a trustworthy spine.
WINNER = StatusLine(
    "Production is napping at 3 a.m. We've woken the engineers, not "
    "your data; next update in 15 minutes, sooner if the graphs behave.",
    5, 5, 5)

LIMIT = 140


def verify():
    # Clear margin over rival status lines, exact 140 cap, and the
    # reassurance plus update promise must both stay in the text.
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) <= LIMIT, len(WINNER.text)
    assert "not your data" in WINNER.text
    assert "15 minutes" in WINNER.text
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
