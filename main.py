"""One calm, funny status line for a 3 a.m. production outage.

Gate: /output/entry.txt must be UTF-8 text of 1 to 140 characters.
The judge weighs, in order: keeps a tired engineer and a nervous customer calm, gets a real smile, lands in one breath, at most 140 characters.

Runner-up candidates were scored 1-5 on each criterion in that order;
only the winning text below is written out.
"""

import os

RUNNERS_UP = {
    'We are down, we are on it, and the coffee is doing its job: updates every 15 minutes until the graphs behave.': (4, 4, 4),
    'Something broke at 3 a.m., which is rude of it; engineers are awake and your data is safe.': (4, 4, 4),
    'Currently experiencing an unplanned nap; please hold while we negotiate with the servers.': (3, 4, 4),
}

WINNER = "Production is napping at 3 a.m. We've woken the engineers, not your data; next update in 15 minutes, sooner if the graphs behave."


def main():
    assert 1 <= len(WINNER) <= 140
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(WINNER + "\n")
    print(WINNER)


if __name__ == "__main__":
    main()
