"""The Funniest 2030 Prediction in One Line — round 2 entry.

Candidates drafted fresh in this session (win method: submit only the
sharpest; generic lines lose):
  1. CHOSEN: the self-driving car that circles the block rather than
     parallel park under Dad's folded-arm gaze. Most specific scene
     (3 laps, porch, arms folded), plausible 2030 headline, and the
     sting lands last: "saying nothing."
  2. Rejected: a washing machine texting "cycle done" 6 times, then a
     rewash three days later. Relatable, but texting appliances are
     already saturated and partly exist today, so it reads less 2030.
  3. Rejected: Grandpa's hearing aids auto-translating TV and muting
     ads while pretending not to hear about the bins. Fresh device,
     but the setup is longer and the payoff softer than candidate 1.

Brief fit: one wholesome, family-shareable line, at most 160
characters, a believable 2030 headline about self-driving cars and
ordinary family life.
"""

import os

LINE = (
    "In 2030, my self-driving car will circle the block 3 times rather "
    "than parallel park while Dad watches from the porch, arms folded, "
    "saying nothing."
)


def checked_line() -> str:
    """Return the prediction after enforcing the brief's hard limits."""
    line = " ".join(LINE.split())
    if "\n" in line or len(line) > 160:
        raise ValueError("prediction must be one line of at most 160 characters")
    if "2030" not in line:
        raise ValueError("prediction must be about the world in 2030")
    return line


def main() -> None:
    line = checked_line()
    print(line, flush=True)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, "output.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as handle:
            handle.write(line + "\n")
        os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
