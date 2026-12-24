"""A 3 pm status report from an empty desk mug, entry two.

This version of the refill text treats the mug like the most
organised member of the team. It does not wail, it does not
send a distress signal, and it does not pretend to be a piece
of office software. It simply files its afternoon report and
lets the numbers carry a complaint everyone recognises.

The report opens with the hour because three o'clock is the
whole joke's setting. Morning coffee belongs to another era
by then. The desk has seen meetings, messages, and at least
one brave attempt to answer email on willpower alone. A mug
that names the time sounds like it has been watching the
clock, which of course it has, from beside the keyboard.

Then come the two figures that define the situation. Coffee
sits at zero percent, a fact anyone could verify by looking
inside. Judgment sits at one hundred percent, a fact anyone
could verify by looking at the mug looking back. Pairing a
measurable emptiness with an unmeasurable attitude turns a
plain request into a tiny performance review, and performance
reviews are native office humour: formal, faintly unfair,
and impossible to argue with once the percentages are out.

Crucially, the mug proposes a remedy instead of only filing
a grievance. One refill fixes both numbers. That single,
reasonable ask keeps the character likeable. It is desperate
enough to text, dramatic enough to quantify its judgment,
but practical enough to accept the obvious solution without
demanding a new owner, a new desk, or a ceremony.

The last sentence supplies the gracious twist. The mug will
even pretend the first cup was enough. Both parties know it
was not, and both parties know the other knows. Offering to
maintain that polite fiction is the mug's bargaining chip:
refill me, and I will protect the story that one cup could
ever have carried a person through a whole working day.

Lowercase, short sentences, and no exclamation marks keep
it sounding like an actual text rather than a poster. The
whole message stays well inside the character gate, with
room to spare, because a status report that rambles would
undermine its own authority. Report, figures, remedy, deal.

The program itself is deliberately plain standard-library
Python. It writes the chosen text exactly, with nothing
added, to entry.txt inside MAKEFUN_OUTPUT_DIR when that
environment variable is set, and otherwise inside the
current working directory, then prints the text as well.
"""

import os
from pathlib import Path

TEXT = (
    "your mug, 3 pm status report: 0% coffee, "
    "100% judgment. one refill fixes both. "
    "i'll even pretend the first cup was enough."
)


def main() -> None:
    destination = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or Path.cwd())
    destination.mkdir(parents=True, exist_ok=True)
    (destination / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
