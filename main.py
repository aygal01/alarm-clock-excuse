#!/usr/bin/env python3
"""The Alarm Clock's Funniest Excuse.

A one-line excuse, spoken by the clock itself, for failing to wake its owner.
"""

def excuse() -> str:
    """The clock's own excuse, in its own voice."""
    setup = "I overslept too"
    punch = "I was up all night watching you hit snooze"
    return f"{setup} \u2014 {punch}."


def main() -> None:
    print(excuse())


if __name__ == "__main__":
    main()
