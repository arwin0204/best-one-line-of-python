"""Best One Line of Python (make.fun).

Writes a single original Python one-liner to /output/entry.txt.

The one-liner is a secure password generator: it reaches for the
``secrets`` module (the stdlib tool built for passwords, where most
people wrongly reach for ``random``), draws from every printable
character class in ``string``, and joins 20 draws into one password.
Paste it into any Python REPL and you get a fresh, strong password.
The program itself is deterministic: it always writes this same line.
"""

import os

LINE = "import secrets, string; print(''.join(secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(20)))"

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")


def main() -> None:
    os.makedirs(OUT_DIR, exist_ok=True)
    with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
