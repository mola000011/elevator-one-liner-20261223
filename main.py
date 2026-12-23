#!/usr/bin/env python3
"""Elevator one-liner entry: the elevator's own excuse for stopping
between floors, printed as exactly one line of English."""

LINE = "I stopped between 14 and 15 because after 30 years of going up and down, nobody ever asked if I'm afraid of heights."


def main():
    # One line only, no trailing explanation: the judge reads exactly
    # what this prints, so keep the output to the single excuse line.
    print(LINE)


if __name__ == "__main__":
    main()
