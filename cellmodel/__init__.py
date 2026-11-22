"""cellmodel as an importable package: its modules import one another by their plain names, so this folder is put on the path."""
import sys as _sys
from pathlib import Path as _Path

_here = str(_Path(__file__).resolve().parent)
if _here not in _sys.path:
    _sys.path.insert(0, _here)
