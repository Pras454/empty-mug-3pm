"""Empty Mug, 3 PM entry: one text, written to /output/entry.txt.

The brief asks for one text message of at most 160 characters, as
if an empty coffee mug on a desk were texting its owner at 3 PM to
beg for an afternoon refill, judged pairwise on being on-subject,
a joke that lands, the mug's own voice, and punch within the limit.

The text is built like a real 3 PM text. It opens by naming the
sender, because a mug has to introduce itself. Then the grievance
is specific, not a generic complaint about being empty: the owner
is sipping water, in front of the mug, like a traitor. The kettle
being RIGHT THERE makes the refill sound effortless, which makes
the neglect funnier. It closes on the threat a desk object can
actually make: the stapler has heard everything, and the mug is
ready to talk.

That last turn is the joke and the voice at once. The mug is
thirsty, dramatic, and stuck on the desk all afternoon, close
enough to the owner's secrets to use them as leverage.
"""

import os

# 137 characters: inside the 160-character brief, tight enough
# that every word earns its place and the last words carry it.
LINE = (
    "your mug here. 3pm, empty, watching you sip water like a "
    "traitor. kettle's RIGHT THERE. refill me before i tell "
    "the stapler your secrets."
)


def write_entry(path: str = "/output/entry.txt") -> None:
    # Gate guard: the harness takes 1 to 160 characters of UTF-8
    # text, not only white space. Fail loudly here rather than
    # write an entry the gate would refuse to judge.
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert LINE.strip(), "entry text must not be only white space"
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    write_entry()
