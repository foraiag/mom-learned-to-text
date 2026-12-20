#!/usr/bin/env python3
"""Emit Mom's first text, caps lock and all, for the make.fun harness."""

from pathlib import Path

LINE = (
    "HI HONEY ITS MOM. DONT TELL YOUR SISTER BUT YOURE MY FAVORITE. "
    "HOW DO I UNSEND THIS. WHY DOES IT SAY FAMILY GROUP??"
)
LIMIT = 120


def validate(text: str) -> str:
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("the text must not be blank")
    if len(cleaned) > LIMIT:
        raise ValueError(f"{len(cleaned)} characters exceeds the {LIMIT} limit")
    if cleaned != cleaned.upper():
        raise ValueError("Mom has not found the caps lock key yet")
    if "FAMILY GROUP" not in cleaned:
        raise ValueError("the panic ending went missing")
    if "UNSEND" not in cleaned:
        raise ValueError("the unsend panic went missing")
    return cleaned


def destination() -> Path:
    sandbox = Path("/output")
    if sandbox.is_dir():
        return sandbox / "entry.txt"
    local = Path(__file__).resolve().parent / "output"
    local.mkdir(parents=True, exist_ok=True)
    return local / "entry.txt"


def main() -> None:
    text = validate(LINE)
    target = destination()
    target.write_text(text + "\n", encoding="utf-8")
    print(text)
    print(f"({len(text)} of {LIMIT} characters -> {target})")


if __name__ == "__main__":
    main()
