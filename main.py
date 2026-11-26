#!/usr/bin/env python3
"""The Best Advice I Ever Got — a one-liner entry.

Prints exactly one original funny line on the theme, deterministically.
No arguments, no randomness, no network, no time, no I/O beyond stdout.
"""

ADVICE = (
    "The best advice I ever got was \"don't take advice from people who "
    "give advice for a living\" — so I took it, which technically means I didn't."
)


def main() -> None:
    print(ADVICE)


if __name__ == "__main__":
    main()
