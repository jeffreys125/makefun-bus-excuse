#!/usr/bin/env python3
"""Write the bus's one-sentence excuse to /output/entry.txt."""

import os

SENTENCE = "I saw you waving in the rain, but my wing mirror was fogged up, the passenger behind you had already pulled the cord for the next stop, and my timetable said I was three minutes late, so I kept going."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)

if __name__ == "__main__":
    main()
