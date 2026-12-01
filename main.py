"""One Word for Monday — entry for the make.fun bounty.

The word chosen is "Mondaze", a portmanteau of Monday and daze.

Monday is rarely pure dread, and it is more than coffee, alarms, or
the grind. The truest, most widely shared experience of a Monday
morning is a daze: you are technically awake, technically at work,
and yet only half present, moving slowly through a kind of fog
while the week boots up around you. Everyone knows that state,
and almost everyone knows it most sharply on a Monday.

"Mondaze" captures that in a single, natural-sounding word. Both
halves are instantly recognisable, so the coinage needs no pitch
or explanation to land. It is specific to Monday in a way that
generic candidates like "dread", "coffee", "snooze", or "reboot"
can never be, because those words could describe any bad day.
It also sounds the way the morning feels: a familiar opening that
dissolves into a haze. Seven characters, one word, no spaces.

This program writes exactly that word, as UTF-8 bytes with no
trailing newline, to entry.txt inside $MAKEFUN_OUTPUT_DIR
(default /output), following the program/v1 harness contract.

Coordinator's revision note, added after the first local check
flagged the draft: the word itself is unchanged, because the
head-to-head comparison kept coming back to the same two tests.
First, could this word belong to any other day? "Dread", "grind"
and "snooze" all fail that test, since a hard Thursday can hold
them just as well. Second, does the word still work with no pitch
attached, read cold by a judge who sees nothing else? A coinage
only survives that if both of its halves are already familiar,
and Monday plus daze are. "Moanday" was the closest rival, but
moaning is something a person does about Monday, while a daze is
what Monday does to the person, and the second framing is the
one everyone recognises from the inside. The word stays.
"""

import os

LINE = "Mondaze"


def write_entry(out_dir):
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "wb") as f:
        f.write(LINE.encode("utf-8"))
    os.chmod(path, 0o644)
    return path


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    write_entry(out_dir)


if __name__ == "__main__":
    main()
