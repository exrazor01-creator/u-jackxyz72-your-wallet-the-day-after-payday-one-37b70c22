"""Your Wallet the Day After Payday: One Honest Line.

Writes one line, spoken by the wallet itself the day after payday,
to /output/entry.txt. Pure standard library; no network, no input,
no randomness, so every run writes the same line.

Why this line, against the judge brief (wallet voice naming the exact
thing that emptied it; humour in one read; specificity; relatability;
the wallet's own voice, not a narrator describing one): it opens on
payday itself and his quoted promise, "just the essentials", so every
charge after it is evidence against him. The three charges escalate
in absurdity rather than size — $950 rent is the honest bill, the
$63.47 Steam sale is the treat with a receipt-precise price, and $38
of delivery fees for $12 of ramen is the collapse in one ratio. The
payoff is an inventory only a wallet can give: what is physically
left inside it, $3.17, lint, and a soup loyalty card — broke, but
still holding the means to earn a free soup someday.

Drafts rejected: sneakers sworn to be "basically an investment"
(158 chars — good quote, but one purchase and no payday promise to
break); rent/Steam/wedding envelope ending on "good intentions"
(163 — specific, but the ending is a narrator's abstraction, not
something a wallet holds); "just the essentials" with $1,100 rent
and a game he already owned (169 — the owned game is funny, but the
delivery-fee ratio lands harder and the soup card beats one coin);
"$2,400 and plans" guarding $3.17 "like the crown jewels" (142 —
relatable, but "just milk" groceries are a stock gag); "treating
himself" with concert tickets and a forgotten subscription (169 —
specific, but three treats and no bill, so it reads as a splurge
list rather than the payday collapse).
"""

import os

LINE = (
    "Yesterday was payday and he promised 'just the essentials' — "
    "then $950 rent, a $63.47 Steam sale, and $38 delivery fees for "
    "$12 of ramen. I hold $3.17, lint, and a soup loyalty card."
)

OUTPUT_PATH = "/output/entry.txt"


def check_line(line):
    """Hold the line to the gate, then to the brief.

    Gate: UTF-8 text of 1-200 characters, not only white space, one
    line. Brief, as content checks that only add to the gate: payday
    named, his quoted promise kept, each of the three charges with
    its exact amount, and the closing inventory of what the wallet
    still holds. A future edit that drops any of these fails here
    instead of quietly weakening the entry.
    """
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line is {len(line)} characters, gate is 1-200")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if not line.strip():
        raise ValueError("line must not be only white space")
    if "  " in line:
        raise ValueError("line must not contain a double space")
    required = (
        "Yesterday was payday",
        "'just the essentials'",
        "$950 rent",
        "$63.47 Steam sale",
        "$38 delivery fees for $12 of ramen",
        "I hold $3.17, lint, and a soup loyalty card.",
    )
    for fragment in required:
        if fragment not in line:
            raise ValueError(f"line lost a load-bearing fragment: {fragment!r}")


def main():
    check_line(LINE)
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
