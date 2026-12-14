#!/usr/bin/env python3
"""The Honest Excuse. Writes entry to /output/entry.txt."""
import os
LINE = 'The deadline slipped because I spent Tuesday in meetings about the deadline, Wednesday renaming final_v9, and Thursday discovering the brief changed Monday.'
def main():
    assert LINE.strip() and "\n" not in LINE
    assert len(LINE) <= 200
    os.makedirs("/output", exist_ok=True)
    open("/output/entry.txt","w",encoding="utf-8").write(LINE)
    print(LINE)
if __name__ == "__main__":
    main()
