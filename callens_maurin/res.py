"""res - Reseau, Escape, Surveillance: the network model R, between the cell model M and the statistical model S.

An organ is a network of cells; the immune system removes part of the clones that M lets through. R does not replace
M: it multiplies M's hazard by the share of clones the network lets escape. Three stages:

    population   h(a) = h_M(a) x [1 + Gamma (1 - E(a))]       E = 1 for the immunocompetent reference, 0 with no control
    tissue       the shape of the immune network in a tumour (Betti numbers): proposed, not yet testable here
    therapy      a checkpoint inhibitor takes E to E (1 + mu): only the ORDER inflamed > excluded > desert is kept

How the parts fit:  M (kal) -> R (res) -> D (xav.fit_dual with offset M x R) -> level adjustment (lia).
At E = 1, R changes nothing: M fitted on the general population is already the immunocompetent reference.

Every number comes from the registry `immunity.json`, with its source, its test and its status. Only components
whose status is "kept" or "survives" are used; the others are refused unless `explicit=True` is given, for
exploration. R grows by adding entries after new pre-registered tests, not by editing this code.

Research tool. Nothing here is about a person, a diagnosis or a treatment. Written by a language model; not reviewed
by a human.
"""
from __future__ import annotations

import json
import pathlib
from dataclasses import dataclass, field

import numpy as np

from . import kal

STATUSES = ("kept", "survives", "refuted", "not_kept", "untested")
USABLE = ("kept", "survives")
STAGES = ("population", "tissue", "therapy")
_FILE = pathlib.Path(__file__).with_name("immunity.json")

__all__ = ["Component", "STATUSES", "USABLE", "STAGES", "register", "load", "get", "names", "use", "sensitivity",
           "sir", "gamma", "interval", "modifier_band", "expected_band", "site_sirs", "site_sensitivities", "modifier", "site_modifier", "hazard", "expected", "offset", "amplified", "response_shares",
           "order"]


@dataclass(frozen=True)
class Component:
    name: str
    stage: str
    label: str
    status: str
    test: str
    claim: str
    source: str
    value: float | None = None
    low: float | None = None
    high: float | None = None
    shares: dict = field(default_factory=dict)
    note: str = ""

    def __post_init__(self):
        if self.status not in STATUSES:
            raise ValueError(f"{self.name}: status must be one of {STATUSES}")
        if self.stage not in STAGES:
            raise ValueError(f"{self.name}: stage must be one of {STAGES}")
        if not self.source.strip() or not self.test.strip():
            raise ValueError(f"{self.name}: a component needs a source and a test")

    @property
    def usable(self):
        return self.status in USABLE


_REGISTRY: dict[str, Component] = {}


def register(component, replace=False):
    """Add a component (after a new pre-registered test). Refuses to overwrite one silently."""
    if component.name in _REGISTRY and not replace:
        raise ValueError(f"{component.name} is already registered")
    _REGISTRY[component.name] = component
    return component


def load(path=_FILE, replace=True):
    """Read components from a JSON file (keys starting with '_' are comments)."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
    for name, fields in data.items():
        if not name.startswith("_"):
            register(Component(name=name, **fields), replace=replace)
    return names()


def get(name):
    if name not in _REGISTRY:
        raise KeyError(f"{name} is not registered; known: {', '.join(names())}")
    return _REGISTRY[name]


def names(stage=None, status=None):
    return sorted(n for n, c in _REGISTRY.items() if (stage is None or c.stage == stage)
                  and (status is None or c.status == status))


def use(name, explicit=False):
    """The component, if its test allows its use. A refuted, not kept or untested one is refused unless explicit."""
    c = get(name)
    if not c.usable and not explicit:
        raise ValueError(f"{name} is {c.status} ({c.test}, {c.claim}); pass explicit=True to explore it anyway")
    return c


# ---- stage 1: population ------------------------------------------------------------------------------------------

def sensitivity(sir_value, E_d=0.0):
    """Immune sensitivity s of an organ from its SIR under a deficit E -> E_d: SIR = (1 - s E_d) / (1 - s)."""
    sir_value = np.asarray(sir_value, float)
    return (sir_value - 1.0) / (sir_value - E_d)


def sir(s, E_d=0.0):
    """Inverse of `sensitivity`: the SIR an organ of sensitivity s shows under the deficit E_d."""
    s = np.asarray(s, float)
    return (1.0 - s * E_d) / (1.0 - s)


def gamma(sirs, weights=None, E_d=0.0):
    """Immune margin Gamma = sum_k w_k (SIR_k - 1) / (1 - E_d), weights normalised to 1 (e.g. shares of deaths)."""
    sirs = np.asarray(sirs, float)
    w = np.ones_like(sirs) if weights is None else np.asarray(weights, float)
    if np.any(w < 0) or w.sum() <= 0:
        raise ValueError("weights must be non-negative and not all zero")
    return float(np.sum(w / w.sum() * (sirs - 1.0)) / (1.0 - E_d))


def _gamma_of(g):
    return use(g).value if isinstance(g, str) else float(g)


def modifier(E, g="pop_gamma_generic_transplant"):
    """Factor on M's hazard: 1 + Gamma (1 - E), floored at 0. `g` is a number or the name of a registered margin."""
    G = _gamma_of(g)
    return np.maximum(1.0 + G * (1.0 - np.asarray(E, float)), 0.0)


def site_modifier(E, s):
    """Exact factor for one organ of sensitivity s: (1 - s E) / (1 - s), floored at 0. Equals SIR at E = E_d."""
    s = np.asarray(s, float)
    return np.maximum((1.0 - s * np.asarray(E, float)) / (1.0 - s), 0.0)


def _E_at(E, age):
    return np.asarray(E(age) if callable(E) else E, float)


def hazard(age, r, g, rho, E=1.0, margin="pop_gamma_generic_transplant", periods=(), lag=0.0):
    """M's hazard times R's factor. `E` is a number, an array or a function of age."""
    age = np.asarray(age, float)
    return kal.hazard(age, r, g, rho, periods, lag) * modifier(_E_at(E, age), margin)


def expected(age_start, age_stop, r, g, rho, E=1.0, margin="pop_gamma_generic_transplant", periods=(), lag=0.0,
             steps=400):
    """Expected onsets between two ages under M x R. Exact when E is constant; otherwise a trapezoid over `steps`."""
    if not callable(E):
        return kal.expected(age_start, age_stop, r, g, rho, periods, lag) * modifier(E, margin)
    a0, a1 = np.broadcast_arrays(np.asarray(age_start, float), np.asarray(age_stop, float))
    u = np.linspace(0.0, 1.0, steps + 1)
    grid = a0[..., None] + (a1 - a0)[..., None] * u
    h = hazard(grid, r, g, rho, E, margin, periods, lag)
    return np.trapezoid(h, grid, axis=-1) if hasattr(np, "trapezoid") else np.trapz(h, grid, axis=-1)


def offset(expected_by_M, E=1.0, margin="pop_gamma_generic_transplant"):
    """The quantity to give `xav.fit_dual` as offset when R is in the chain: M's expectation times R's factor.
    The dual layer then learns only what M and R together miss."""
    return np.asarray(expected_by_M, float) * modifier(E, margin)


def interval(name):
    """(low, value, high) of a registered margin: its 95 % interval as printed in the log of its test."""
    c = use(name)
    if c.value is None or c.low is None or c.high is None:
        raise ValueError(f"{name} has no interval")
    return c.low, c.value, c.high


def modifier_band(E, g="pop_gamma_generic_transplant"):
    """R's factor with the interval of the margin carried through: (low, central, high) arrays. The factor grows with
    Gamma for E < 1 (and falls for E > 1), so 'low' and 'high' are the factors at the margin's two limits."""
    lo, mid, hi = interval(g)
    E = np.asarray(E, float)
    f = lambda G: np.maximum(1.0 + G * (1.0 - E), 0.0)  # noqa: E731
    a, b = f(lo), f(hi)
    return np.minimum(a, b), f(mid), np.maximum(a, b)


def expected_band(age_start, age_stop, r, g, rho, E=1.0, margin="pop_gamma_generic_transplant", periods=(), lag=0.0):
    """Expected onsets under M x R with the margin's interval carried through: (low, central, high). E constant."""
    base = kal.expected(age_start, age_stop, r, g, rho, periods, lag)
    lo, mid, hi = modifier_band(E, margin)
    return base * lo, base * mid, base * hi


def site_sirs(name):
    """Registered SIRs by site, as {site: (transplant, hiv)}. Data transcribed in E38; not tested as predictions."""
    c = use(name, explicit=True)
    return {k: tuple(v) for k, v in c.shares.items()}


def site_sensitivities(name, E_d=0.0, column=0):
    """Sensitivity s of each registered site, s = (SIR - 1)/(SIR - E_d), from the transplant (0) or HIV (1) SIR.
    A SIR under 1 gives a negative s (the site is not controlled by the deficit); E_d = 0 is the registered assumption."""
    return {k: float(sensitivity(v[column], E_d)) for k, v in site_sirs(name).items()}


# ---- stage 3: therapy (only the order is kept) --------------------------------------------------------------------

def amplified(E, mu):
    """E under a checkpoint inhibitor, Butner-type multiplier: E (1 + mu). No value of mu is registered."""
    return np.asarray(E, float) * (1.0 + np.asarray(mu, float))


def response_shares(name="therapy_phenotype_order"):
    """Observed share of responders by immune phenotype (description of one single-arm trial, not a prediction)."""
    return {k: v[0] / v[1] for k, v in use(name).shares.items()}


def order(name="therapy_phenotype_order"):
    """Phenotypes from lowest to highest share of responders."""
    s = response_shares(name)
    return sorted(s, key=s.get)


# Stage 2 (tissue) has no function on purpose: its only topological component is untested (E39 uninformative).
# A tissue score enters here once a pre-registered test keeps it; until then `use("tissue_ring_score_T_cells")` refuses.

load()
