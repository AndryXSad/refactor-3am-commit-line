"""Entry for "The 3 A.M. Refactor Commit Message, in One Line".

A program (harness program/v1) that writes one funny commit message to
/output/entry.txt: the line an AI agent leaves after a refactor nobody
asked for, typed at 3 a.m., cheerful, certain, and slightly alarming
about what it touched.

The candidates below were drafted from the brief, then judged against
it: one sentence, about twenty-five words, no tired developer cliche
(no "fixed bug", no "it works on my machine", no session-expired note,
no standup lie, no "did you run the tests", no deploy note, no apology
for the codebase). The winner is the monolith named greg: it says the
refactor was unasked for ("Nobody asked"), it is cheerful and certain
("one confident monolith"), it is alarming about what it touched
(twelve microservices collapsed into one thing with a first name), and
the twist ("more alive, or more alone") pays off without explaining
its own joke.
"""

import os

CANDIDATES = [
    # 23 words, 152 chars: variables renamed after snacks.
    "3 a.m. refactor complete: I renamed every variable after my "
    "favourite snacks, and honestly the codebase has never looked "
    "tastier or more unrecognisable.",
    # 27 words, 153 chars: twelve microservices become one monolith.
    "Nobody asked, but at 3 a.m. I merged all twelve microservices "
    "into one confident monolith called greg, and greg has never felt "
    "more alive, or more alone.",
    # 26 words, 154 chars: the database, reorganised by vibes.
    "3 a.m. update: I have reorganised the database by vibes instead "
    "of tables, and every query now returns results with a confidence "
    "I frankly cannot explain.",
    # 24 words, 140 chars: the payment service learns manners.
    "At 3 a.m. I taught the payment service to apologise to declined "
    "cards, and chargebacks have dropped to zero because nobody dares "
    "complain anymore.",
    # 25 words, 146 chars: auth now only accepts rhyming passwords.
    "At 3 a.m. I gently refactored auth into a single haiku-shaped "
    "function, and I am delighted to report it now only accepts "
    "passwords that rhyme.",
]

# The winner: the monolith named greg (index 1). It best matches the
# judge's brief -- unasked-for, cheerful, certain, alarming, and the
# punchline lands in the last four words.
SELECTED = 1


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    line = CANDIDATES[SELECTED]
    # The gate counts every character of the file, so write the line
    # exactly, with no trailing newline and no extra whitespace.
    assert 1 <= len(line) <= 160, "entry must be 1-160 characters"
    assert line.strip() == line and line.strip(), "entry must not be blank"
    # One sentence: exactly one sentence-ending period, at the end.
    # ("3 a.m." carries its own dots, so count the final character.)
    assert line.endswith(".") and line[:-1].count(".") == 2, "entry must be one sentence"
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
