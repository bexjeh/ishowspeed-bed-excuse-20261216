"""A bed that remembers every promise, pleading its case at dawn."""
import os as _dawn_os
from pathlib import Path as _DawnPath

_dawn_excuse = (
    "Get up? Darling, I'm memory foam: I remember every 2 a.m. promise you whispered into my pillow, so no — "
    "the blanket has filed for custody of you, the cold floor is a hostile witness, and your alarm clock has been bribed, and gravity and I agree: five minutes, with interest."
)
_dawn_target = _DawnPath(_dawn_os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
assert 1 <= len(_dawn_excuse) <= 280 and "\n" not in _dawn_excuse  # one line, inside the gate
_dawn_target.parent.mkdir(parents=True, exist_ok=True)
_dawn_target.write_text(_dawn_excuse, encoding="utf-8")
