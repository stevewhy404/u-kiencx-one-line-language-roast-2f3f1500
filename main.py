"""One-Line Language Roast entry: roasts Rust in a single line.

Candidate lines, scored against the judge criteria in order
(1) language clear from the words alone;
(2) funnier on the first read, turn earned rather than announced;
(3) fresher (avoid JS ==, PHP, Java verbosity, Python slowness,
    C segfaults as the whole joke);
(4) truer to the language;
(5) tighter.

A. "Rust's borrow checker rejected my code, my apology, and my will
   to live - in that order."
   (1) clear: names Rust + borrow checker. (2) strong: three-step
   escalation, punchline last. (3) WEAK: borrow-checker-rejection
   jokes are the single most common Rust joke. (4) true. (5) 89 chars.
   Loses on freshness.

B. "TypeScript is JavaScript with a chaperone that judges your types
   and still lets any slip through."
   (1) clear. (2) decent turn on 'any'. (3) moderate: the 'any'
   escape-hatch joke is well known. (4) true. (5) 101 chars.
   Also dilutes the roast across two languages. Runner-up.

C. "Assembly: where adding two numbers takes forty lines and a
   spiritual crisis."
   (1) clear. (2) solid kicker. (3) moderate: 'assembly is verbose'
   is a familiar trope. (4) true. (5) 77 chars. Good, but the turn
   is a single step and the trope is older than the Rust lines.

D. "My Rust code compiled on the first try, said no one, ever,
   including the compiler."
   (1) clear. (2) WEAK: the 'said no one ever' frame announces the
   joke instead of earning the turn. (4) true. (5) 79 chars.
   Loses on criterion (2).

E. "Rust gave my variable a lifetime, then spent the rest of mine
   explaining why it ended."  <-- WINNER
   (1) clear: names Rust, and 'lifetime' is Rust's own term.
   (2) strong: 'lifetime' sets up a double meaning, and the turn
   ('the rest of mine') cashes it in the final clause.
   (3) freshest: lifetime wordplay is far less used than
   borrow-checker jokes, and it dodges every banned trope.
   (4) truest: lifetimes are the core of the Rust learning curve.
   (5) tightest of the strong lines: 86 chars, one sentence.
"""

import os

LINE = "Rust gave my variable a lifetime, then spent the rest of mine explaining why it ended."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
