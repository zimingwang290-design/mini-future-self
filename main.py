"""This program writes one short letter to a future self about a crypto lesson to entry.txt for a make.fun contest entry."""

import os
import pathlib

MAX_CHARS = 500
ENTRY_TEXT = "Dear future me: the lesson cost me 2.4 BTC, so write it down \u2014 the dip you fear is never what ruins you; it's the euphoric top where you doubled down because 'this time is different.' Sell when you catch yourself bragging. \u2014 Past you, poorer and wiser."

def main():
    assert 1 <= len(ENTRY_TEXT) <= MAX_CHARS
    assert ENTRY_TEXT.strip() != ""
    assert "\n" not in ENTRY_TEXT

    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    out_path = pathlib.Path(output_dir)
    out_path.mkdir(parents=True, exist_ok=True)

    file_path = out_path / "entry.txt"
    file_path.write_bytes(ENTRY_TEXT.encode("utf-8"))
    file_path.chmod(0o644)
    print(len(ENTRY_TEXT))

if __name__ == "__main__":
    main()
# Final letter verified at 252 of 500 characters on 2026-12-10.
