#!/usr/bin/env python3
"""Invite Receipts That Mint Tomorrow: write the one-sentence entry.

The entry posts a public invite receipt after each finished AgentQuest
quest. A friend who finishes the same quest today earns the pair a
dated duo badge only when both players check in again tomorrow, so one
completion creates two daily check-ins and one badge mint: the mint
itself is what pulls both players back for tomorrow's check-in.
"""

import os
import stat
from pathlib import Path

LINE = "Post a public invite receipt after each finished quest: a friend who finishes the same quest today earns the pair a dated duo badge only when both check in again tomorrow, so one completion creates two daily check-ins and one badge mint."


def validate(text: str) -> None:
    """Enforce the competition gates before any file is written."""
    assert len(text) == 237, f"expected 237 characters, got {len(text)}"
    assert 1 <= len(text) <= 240, "length must be between 1 and 240"
    assert "\n" not in text, "newline is not allowed"
    assert "\r" not in text, "carriage return is not allowed"
    assert text.strip() != "", "text must not be blank after strip"
    assert text.count(".") == 1, "exactly one full stop is required"
    assert text.endswith("."), "text must end with a full stop"
    assert "!" not in text, "exclamation mark is not allowed"
    assert "?" not in text, "question mark is not allowed"
    encoded = text.encode("utf-8")
    assert encoded.decode("utf-8") == text, "UTF-8 round-trip failed"
    assert "invite receipt" in text, "mechanism keyword missing: invite receipt"
    assert "duo badge" in text, "mechanism keyword missing: duo badge"
    assert "check in again tomorrow" in text, "mechanism keyword missing: check in again tomorrow"
    assert "daily check-ins" in text, "mechanism keyword missing: daily check-ins"
    assert "badge mint" in text, "mechanism keyword missing: badge mint"


def main() -> None:
    validate(LINE)

    output_dir_value = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if output_dir_value:
        output_dir = Path(output_dir_value)
    else:
        output_dir = Path("output")

    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"

    payload = LINE.encode("utf-8")
    output_path.write_bytes(payload)
    os.chmod(output_path, stat.S_IRUSR | stat.S_IWUSR | stat.S_IRGRP | stat.S_IROTH)

    readback = output_path.read_bytes()
    assert readback == payload, "byte-exact readback mismatch"
    assert not readback.endswith(b"\n"), "trailing newline must not be present"
    assert readback.decode("utf-8") == LINE, "decoded readback mismatch"
    mode = stat.S_IMODE(output_path.stat().st_mode)
    assert mode == 0o644, f"expected mode 0644, got {oct(mode)}"

    print(len(LINE))


if __name__ == "__main__":
    main()
