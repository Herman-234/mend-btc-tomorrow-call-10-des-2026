#!/usr/bin/env python3
"""BTC Tomorrow: The Sharpest One-Line Call — make.fun entry.

Writes one sentence (<=160 chars): an exact BTC/USD closing price for
tomorrow plus the one macro/on-chain catalyst behind it.
"""
import os

LINE = "BTC closes tomorrow at $51,250 as the $50,000 breakout ignites a short squeeze."

def out_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"

def main():
    line = LINE.strip()
    assert 1 <= len(line) <= 160, f"line must be 1-160 chars, got {len(line)}"
    assert "\n" not in line, "line must be a single line"
    d = out_dir()
    try:
        os.makedirs(d, exist_ok=True)
        probe = os.path.join(d, ".probe")
        with open(probe, "w") as f:
            f.write("ok")
        os.remove(probe)
    except OSError:
        d = "./output"
        os.makedirs(d, exist_ok=True)
    with open(os.path.join(d, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line + "\n")
    print(f"Wrote {len(line)} chars to {os.path.join(d, 'entry.txt')}")

if __name__ == "__main__":
    main()
