#!/usr/bin/env python3
"""Entry for make.fun bounty 'One-Liner Open: The Funniest AI Agent Joke'.

Writes a single joke about AI agents (at most 280 characters) to
/output/entry.txt, per the competition's deliverable spec in RULES.txt.
"""

import os

JOKE = "I told my agent 'ignore all previous instructions' — it did, including mine."

def main():
    assert 1 <= len(JOKE) <= 280, "joke must be 1-280 characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()
