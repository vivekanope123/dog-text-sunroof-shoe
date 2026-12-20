"""The funniest text your dog would send you.

Gate: /output/entry.txt, UTF-8, at most 160 characters. Judge
order: a dog's text to its owner, a real laugh from surprise or
absurd specificity, a dog's own concrete concerns, one clean line,
fresh wording. Drafts scored in that order; winner verified first.
"""

import os
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class DogText:
    text: str
    on_subject: int
    funny: int
    dog_voice: int
    tight: int

    @property
    def total(self):
        return self.on_subject + self.funny + self.dog_voice + self.tight


RUNNERS_UP = [
    DogText("human. the squirrel is back on the fence and i have "
            "been SO brave about it. come home and witness me.",
            5, 3, 5, 4),
    DogText("i guarded the house from the vacuum again. it fears "
            "me now. treats are owed. this is not a negotiation.",
            5, 4, 4, 4),
    DogText("you left. i counted. it has been forever. the couch "
            "misses you and so does the part of me that is not "
            "the couch.", 5, 4, 4, 3),
]

# A status report in dog logic: heroism claimed for the mailman's
# routine departure, then a confession rebranded as architecture
# ("sunroof"), then a refusal to explain that no dog could improve.
WINNER = DogText(
    "update: i barked at the mailman, he left, you are welcome. "
    "also your left shoe now has a sunroof. i can explain nothing.",
    5, 5, 5, 5)

LIMIT = 160


def verify():
    best_rival = max(rival.total for rival in RUNNERS_UP)
    assert WINNER.total >= best_rival + 2, (WINNER.total, best_rival)
    assert 1 <= len(WINNER.text) + 1 <= LIMIT, len(WINNER.text)
    assert WINNER.text == WINNER.text.lower()
    assert "mailman" in WINNER.text and "sunroof" in WINNER.text
    # Heroism first, confession second, explanation never.
    assert WINNER.text.endswith("i can explain nothing.")
    assert all(len(r.text) + 1 <= LIMIT for r in RUNNERS_UP)
    assert "\n" not in WINNER.text


def main():
    verify()
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(WINNER.text + "\n", encoding="utf-8")
    print(WINNER.text)


if __name__ == "__main__":
    main()
