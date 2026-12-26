"""A small registry of parameter sets, each with its source and its level of evidence.

Standalone: standard library only. MIT licence (see LICENSE-CODE.txt).

A number without a source is refused. `evidence` says what kind of number it is:
    "measured"  observed directly on cells or clones
    "fitted"    adjusted to ages at onset in one data set (a description, not a measurement)
    "cited"     taken from a publication, not recomputed here
    "assumed"   chosen for an example
"""
from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass

EVIDENCE = ("measured", "fitted", "cited", "assumed")
_FILE = pathlib.Path(__file__).with_name("tissues.json")


@dataclass(frozen=True)
class Tissue:
    name: str
    label: str
    evidence: str
    source: str
    r: float | None = None
    g: float | None = None
    rho: float | None = None
    lag: float = 0.0
    note: str = ""
    # Optional parts of the published fit that are not the three numbers of the engine (all None when not known).
    sex_ratio: float | None = None            # rate in men / rate in women (multiplies r)
    dose_effect: float | None = None          # m: log-rate per unit of ln(1 + Cd/Cd0)  (frailty term)
    inflammation_effect: float | None = None  # p: log-rate per unit of the inflammation score  (frailty term)
    entry_b: float | None = None              # b of the entry effect g(tau) = 1 - b exp(-tau/s)
    entry_s: float | None = None              # s (years) of the entry effect
    smoking_log_effect: float | None = None   # log of the factor on g while smoking

    def __post_init__(self):
        if self.evidence not in EVIDENCE:
            raise ValueError(f"evidence must be one of {EVIDENCE}")
        if not self.source.strip():
            raise ValueError("a parameter set needs a source")

    def complete(self):
        """True when r, g and rho are all given, so that a risk by age can be computed."""
        return None not in (self.r, self.g, self.rho)

    def has_entry(self):
        """True when the entry effect (b, s) is registered."""
        return self.entry_b is not None and self.entry_s is not None

    def has_frailty(self):
        """True when sex ratio, dose effect and inflammation effect are all registered."""
        return None not in (self.sex_ratio, self.dose_effect, self.inflammation_effect)

    def parameters(self):
        """(r, g, rho) for the engines; refuses a set that lacks one of them."""
        if not self.complete():
            raise ValueError(f"{self.name}: r, g and rho are not all known ({self.evidence})")
        return self.r, self.g, self.rho


_REGISTRY: dict[str, Tissue] = {}


def register(tissue, replace=False):
    """Add a parameter set. Refuses to overwrite one silently."""
    if tissue.name in _REGISTRY and not replace:
        raise ValueError(f"{tissue.name} is already registered")
    _REGISTRY[tissue.name] = tissue
    return tissue


def load(path=_FILE, replace=True):
    """Read parameter sets from a JSON file (keys starting with '_' are comments)."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    for name, fields in data.items():
        if not name.startswith("_"):
            try:
                tissue = Tissue(name=name, **fields)
            except (TypeError, ValueError) as exc:
                raise ValueError(f"{path}: parameter set {name!r} cannot be read: {exc}") from exc
            register(tissue, replace=replace)
    return names()


def get(name):
    if name not in _REGISTRY:
        raise KeyError(f"{name} is not registered; known: {', '.join(names())}")
    return _REGISTRY[name]


def names():
    return sorted(_REGISTRY)


load()
