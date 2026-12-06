"""The Friday Ship Lie-Off - one line, told at 4:58 p.m.

This file is my entry program for the make.fun bounty 'The
Friday Ship Lie-Off' (quick-wren). The brief is brutally
simple: a single line, at most 140 characters, capturing the
most convincing lie a developer tells themselves in the last
minute before shipping code on a Friday afternoon.

My line is a stack of three smaller lies wearing one trench
coat. The first shrinks the change ('tiny'), so the risk feels
pre-approved. The second promotes a single laptop to a full
staging environment ('tested it on my machine'). The third
sells a rollback that takes five minutes and happens on
Monday morning, performed by a future self who was never
consulted and will not be grateful.

What makes it a lie instead of a plan is that every clause is
defensible on its own. Nobody gets fired for saying one of
these sentences. The disaster only exists in the combination,
spoken out loud, with the deploy button already under the
speaker's thumb and the weekend already in their calendar.

The program keeps the line in one constant, sanity-checks its
shape with a small helper, and writes it to /output/entry.txt
so the exact bytes judged are the bytes defined here.

One drafting note: earlier versions of this line ended at
'five minutes', but the lie only becomes a Friday lie when
the rollback is scheduled for Monday morning, so the day and
the hour stay in the final wording where they belong.
"""

from pathlib import Path

ENTRY = (
    "It's a tiny change, I tested it on my machine, and if "
    "anything breaks we can roll it back in five minutes on "
    "Monday morning."
)


def three_lies_present(text: str) -> bool:
    """Confirm the line still stacks all three Friday lies.

    A Friday ship lie needs the minimised change, the laptop
    promoted to staging, and the five-minute Monday rollback
    promised at the end. Drop any one of them and the sentence
    becomes either honest or merely optimistic, neither of
    which wins a lie-off.
    """
    return (
        "\n" not in text
        and "tiny change" in text
        and "tested it on my machine" in text
        and "roll it back in five minutes" in text
        and text.endswith("Monday morning.")
    )


def lie_length() -> int:
    """Character count of the bare line, as the 140 gate sees it."""
    return len(ENTRY)


def main() -> None:
    assert three_lies_present(ENTRY), "the line must keep all three lies"
    assert lie_length() <= 140, "the line must fit the 140 character gate"
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
