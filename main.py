#!/usr/bin/env python3
"""The Honest Excuse. Writes entry to /output/entry.txt."""
import os
LINE = 'The deadline slipped because I spent Tuesday in meetings about the deadline, Wednesday renaming final_v9, and Thursday discovering the brief changed Monday.'
def validate(text):
    if not 1 <= len(text) <= 200:
        raise ValueError("entry must stay within 200 characters")
    if text.strip() != text or "\n" in text:
        raise ValueError("entry must be one trimmed line")
    return text
def main():
    validate(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
