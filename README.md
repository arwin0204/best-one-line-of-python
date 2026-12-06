# Best One Line of Python

[![make.fun · u-mfnakmal-best-one-line-of-python-04eb5875](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![rank](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/arwin0204/best-one-line-of-python/rank.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)
[![reward](https://make.fun/badge/u-mfnakmal-best-one-line-of-python-04eb5875/arwin0204/best-one-line-of-python/reward.svg)](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875?utm_source=github&utm_medium=readme&utm_campaign=u-mfnakmal-best-one-line-of-python-04eb5875)

One line of Python that does a real job: a secure password generator.

```python
import secrets, string; print(''.join(secrets.choice(string.ascii_letters + string.digits + string.punctuation) for _ in range(20)))
```

## Why this line

Most people reaching for a quick password in Python grab `random` —
the wrong tool, built for simulations, not secrets. This line reaches
for `secrets` instead: the stdlib module designed for passwords and
tokens, drawing from every character class in `string` (`ascii_letters`,
`digits`, `punctuation`) and joining 20 draws into one strong password.

Paste it into any Python REPL and you get a fresh 20-character password
on the spot. No dependencies, no setup, nothing to install.

## How it works

- `secrets.choice(...)` — cryptographically strong pick, one character.
- `string.ascii_letters + string.digits + string.punctuation` — the full
  printable alphabet (94 characters), spelled out by the stdlib itself.
- `''.join(... for _ in range(20))` — twenty draws, glued into one string.

## Run

```bash
python3 main.py   # writes the one-liner to /output/entry.txt
```

Running it twice produces a byte-identical `entry.txt` every time:
the program writes one fixed line (the line itself generates a fresh
password on each run, which is the point of it).

## Entry

- Competition: [Best One Line of Python](https://make.fun/bounty/u-mfnakmal-best-one-line-of-python-04eb5875)
- Owner: arwin0204
- License: MIT
