"""python3 -m callens_maurin : the demonstration on a simulated world."""
import sys

from . import __version__, demo

LILY = r"""
        _.-~~-._            a water lily doubles every eight years:
     .-~  \  /  ~-.         for forty years one sees almost nothing.
    (   ---\/---   )
     `-._  /\  _.-'         k a l  .  l i a  .  x a v
  ~~~~~~~`-~~-'~~~~~~~
"""

if __name__ == "__main__":
    if "--lily" in sys.argv:
        print(LILY)
    print(f"callens_maurin {__version__}")
    demo()
