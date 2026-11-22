#!/usr/bin/env python3
"""E40 — the tumour-immune phenotype and response to atezolizumab (IMvigor210, metastatic urothelial cancer).

Pre-registration: protocol/PREREG-E40-immunotherapy-phenotype.md

Stage 3 of the network model R (docs/MODELE-RESEAU.md, section 5): a checkpoint inhibitor multiplies immune control,
E -> E(1 + mu), so response should order inflamed > excluded > desert. Data: the IMvigor210CoreBiologies R package
(Mariathasan et al. 2018), licence CC BY 3.0, read by a small reader of R's serialization written here (no R needed).
  KA1-KA4  the published associations, recovered first (positive control) ; one failure -> UNINFORMATIVE
  P1       PRIMARY: phenotype trend on objective response, in the order inflamed > excluded > desert
  S1-S25   secondary, Holm over the lines whose power passes: phenotype on survival, phenotype beyond TMB and PD-L1,
           R's 'excluded responds less at equal CD8 signal', generic and bladder-specific markers one at a time, blocks
Power gates are computed on the real design with simulated outcomes BEFORE the outcome is opened ; under 0.80 a line is
UNINFORMATIVE and its real result is not computed. Association in one single-arm trial: no statement for any patient.

Usage:  python3 -P sim/immunotherapy_phenotype.py --selftest      (simulated data only ; writes no log)
        python3 -P sim/immunotherapy_phenotype.py PKG             (one run ; PKG = the extracted IMvigor210CoreBiologies/ folder)
"""
from __future__ import annotations

import os

for _v in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "NUMEXPR_NUM_THREADS"):
    os.environ[_v] = "1"

import bz2  # noqa: E402
import gzip  # noqa: E402
import hashlib  # noqa: E402
import lzma  # noqa: E402
import math  # noqa: E402
import struct  # noqa: E402
import sys  # noqa: E402
import tempfile  # noqa: E402
import time  # noqa: E402
from pathlib import Path  # noqa: E402

import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
from scipy.special import gammaln  # noqa: E402

HERE = Path(__file__).resolve().parent
LOG = "immunotherapy_phenotype_log.txt"
OUT = []
EVENTS = []                       # what touched the outcome, in order (read by the self-test)

SEED = 40
GATE = 0.80
ALPHA = 0.05
N_PW_P1, N_PW_S = 2000, 400       # simulated worlds per power gate, real run
P1_OR, P1_SMALL = 2.0, 1.5        # registered size for the gate of P1 (odds ratio per phenotype step), and a smaller size printed beside it
RESP_RATE = 68 / 298              # marginal share of responders, seen
DEATH_SHARE = 232 / 348           # marginal share of deaths, seen
CENSOR = (18.0, 25.0)             # simulated administrative censoring, months (largest follow-up seen: 24.5)
PHENO = {"desert": 0, "excluded": 1, "inflamed": 2}
LEVEL3 = {"IC0": 0, "IC1": 1, "IC2+": 2, "TC0": 0, "TC1": 1, "TC2+": 2}
LUND = ["UroA", "Genomically unstable", "Infiltrated", "UroB", "Basal/SCC-like"]      # reference first
TCGA = ["I", "II", "III", "IV"]
# registered gene lists (data(human_gene_signatures) of the package ; 'gene19' is the Pan-F-TBRS of the article)
OUTCOME_COLS = ("Best Confirmed Overall Response", "binaryResponse", "os", "censOS")
SIG = {"CD 8 T effector": ["CD8A", "GZMA", "GZMB", "IFNG", "CXCL9", "CXCL10", "PRF1", "TBX21"],
       "gene19": ["ACTA2", "ACTG2", "ADAM12", "ADAM19", "CNN1", "COL4A1", "CTGF", "CTPS1", "FAM101B", "FSTL3", "HSPB1",
                  "IGFBP3", "PXDC1", "SEMA7A", "SH3PXD2A", "TAGLN", "TGFBI", "TNS1", "TPM1"]}
FILES = {"data/cds.RData": "290b48cb854a3ef0f510118f0e34693fdf7d6b88ec544fc6f6fe7dbac658e268",
         "data/fmone.RData": "cd53b0cd4b59b81fbbad36d26543f753a5a7d26033ce2684db10da6a4ebde599",
         "data/human_gene_signatures.RData": "5508203cf4ed23a65e3c3fa36622d06e16fb1f226d6524113cd88a97eb69b100"}
# registered counts, seen one variable at a time on the 348 samples (pre-registration, section 0)
REG = {
    "samples": 348, "patients": 347, "genes": 31286,
    "Immune phenotype": {"desert": 76, "excluded": 134, "inflamed": 74, None: 64},
    "IC Level": {"IC0": 97, "IC1": 132, "IC2+": 118, None: 1},
    "TC Level": {"TC0": 275, "TC1": 22, "TC2+": 50, None: 1},
    "Lund2": {"UroA": 102, "Genomically unstable": 70, "Infiltrated": 92, "UroB": 18, "Basal/SCC-like": 66},
    "TCGA Subtype": {"I": 118, "II": 95, "III": 69, "IV": 66},
    "tmb known": 272, "neo known": 245, "fmone samples": 293, "fmone patients in cds": 274,
    # published sizes (Mariathasan 2018): evaluable and phenotyped samples, n = 244 (Extended Data Fig. 1a) ; evaluable, phenotyped and
    # with TMB, by phenotype, 57 / 91 / 56 (Fig. 2f). The first version of this script took 204 for the first number (see the pre-registration, section 9)
    "evaluable phenotyped": (244, 0), "evaluable by phenotype": ({"desert": 57, "excluded": 91, "inflamed": 56}, 1),
    # after the outcome is opened (seen marginally ; Extended Data Fig. 2a: 68 responders, 230 non-responders)
    "evaluable": 298, "responders": 68, "deaths": 232,
}
NAMES = {
    "KA1": "TMB is higher in responders (two-sided Welch t test, published p = 6.9e-7)",
    "KA2": "PD-L1 on immune cells (IC0/1/2+) goes with response, more responders in IC2+ than IC0 (Fisher exact, published p = 0.0038)",
    "KA3": "the CD8 T-effector signature is higher in responders (Welch t test, published p = 0.0087)",
    "KA4": "the Pan-F-TBRS (fibroblast TGF-beta) signature is higher in non-responders among excluded tumours (Welch t test, published p = 0.0066)",
    "P1": "PRIMARY: the immune phenotype orders objective response inflamed > excluded > desert (logistic trend > 0 at 0.05 and the three response shares strictly ordered)",
}
# secondary lines: (id, outcome, tested terms, adjustment terms, direction on the log-odds / log-hazard scale or None, family, text)
# direction +1 on 'resp' = more response ; -1 on 'os' = lower hazard of death. 'gen' generic marker, 'spec' bladder-specific, 'R' the network model
KEY = ("P2", "resp", ["pheno"], ["tmb", "ic"], +1, "R", "KEY SECONDARY (fixed sequence, read only if P1 is confirmed): the phenotype adds to TMB and PD-L1 IC on response")
SEC = [
    ("S1", "os", ["pheno"], [], -1, "R", "phenotype trend on overall survival (per step desert -> excluded -> inflamed, hazard ratio < 1)"),
    ("S2", "os", ["pheno"], ["tmb", "ic"], -1, "R", "phenotype adds to TMB and PD-L1 IC on survival"),
    ("S3", "resp", ["inflamed"], ["teff"], +1, "R", "inflamed responds more than excluded at equal CD8 T-effector signal (inflamed and excluded only)"),
    ("S4", "resp", ["tmb"], [], +1, "gen", "TMB alone, response"),
    ("S5", "resp", ["neo"], [], +1, "gen", "neoantigen burden alone, response"),
    ("S6", "resp", ["ic"], [], +1, "gen", "PD-L1 on immune cells alone, response"),
    ("S7", "resp", ["tc"], [], +1, "gen", "PD-L1 on tumour cells alone, response"),
    ("S8", "resp", ["teff"], [], +1, "gen", "CD8 T-effector signature alone, response"),
    ("S9", "resp", ["tbrs"], [], -1, "gen", "Pan-F-TBRS alone, response (lower)"),
    ("S10", "resp", ["fgfr3m"], [], None, "spec", "FGFR3 mutation alone, response (no direction registered)"),
    ("S11", "resp", ["fgfr3x"], [], None, "spec", "FGFR3 expression alone, response (no direction registered)"),
    ("S12", "resp", ["lund"], [], None, "spec", "Lund subtype (5 levels) alone, response"),
    ("S13", "resp", ["tcga"], [], None, "spec", "TCGA subtype (4 levels) alone, response"),
    ("S14", "os", ["tmb"], [], -1, "gen", "TMB alone, survival"),
    ("S15", "os", ["neo"], [], -1, "gen", "neoantigen burden alone, survival"),
    ("S16", "os", ["ic"], [], -1, "gen", "PD-L1 on immune cells alone, survival"),
    ("S17", "os", ["tc"], [], -1, "gen", "PD-L1 on tumour cells alone, survival"),
    ("S18", "os", ["teff"], [], -1, "gen", "CD8 T-effector signature alone, survival"),
    ("S19", "os", ["tbrs"], [], +1, "gen", "Pan-F-TBRS alone, survival (higher hazard)"),
    ("S20", "os", ["fgfr3m"], [], None, "spec", "FGFR3 mutation alone, survival"),
    ("S21", "os", ["fgfr3x"], [], None, "spec", "FGFR3 expression alone, survival"),
    ("S22", "os", ["lund"], [], None, "spec", "Lund subtype alone, survival"),
    ("S23", "os", ["tcga"], [], None, "spec", "TCGA subtype alone, survival"),
    ("S24", "resp", ["fgfr3m", "fgfr3x", "lund", "tcga"], ["tmb", "ic", "tc", "teff", "tbrs"], None, "spec", "the bladder-specific block adds to the generic block, response"),
    ("S25", "os", ["fgfr3m", "fgfr3x", "lund", "tcga"], ["tmb", "ic", "tc", "teff", "tbrs"], None, "spec", "the bladder-specific block adds to the generic block, survival"),
]
SID = [s[0] for s in SEC]
# sizes planted for the power gates (assumptions, pre-registration section 4) ; 1 df terms per step or per standard deviation
PLANT_RESP = {"pheno": math.log(2.0), "inflamed": math.log(2.0), "tmb": math.log(2.0), "neo": math.log(2.0), "ic": math.log(2.0), "tc": math.log(2.0),
              "teff": math.log(2.0), "tbrs": -math.log(2.0), "fgfr3m": math.log(2.5), "fgfr3x": math.log(2.0), "lund": math.log(3.0), "tcga": math.log(3.0)}
PLANT_OS = {"pheno": -math.log(1.5), "inflamed": -math.log(1.5), "tmb": -math.log(1.5), "neo": -math.log(1.5), "ic": -math.log(1.5), "tc": -math.log(1.5),
            "teff": -math.log(1.5), "tbrs": math.log(1.5), "fgfr3m": -math.log(2.0), "fgfr3x": -math.log(1.5), "lund": -math.log(2.0), "tcga": -math.log(2.0)}
BASE_SHRINK = 0.5                 # adjustment terms are planted at half the size of a tested term (log scale)


QUIET = [False]                   # audit: the self-test's 80-world Holm check prints nothing


def say(s=""):
    if not QUIET[0]:
        print(s, flush=True)
    OUT.append(s)


def safeguard(tag, ok, text):
    say(f"[{'PASS' if ok else 'FAIL'}] {tag} {text}")
    return bool(ok)


def stop(why):
    say(f"  stopped, no verdict: {why}")
    say("E40: UNINFORMATIVE")
    return None


HEAD = ("E40 - THE TUMOUR-IMMUNE PHENOTYPE AND RESPONSE TO ATEZOLIZUMAB (IMvigor210CoreBiologies, Mariathasan et al. 2018, CC BY 3.0) ; "
        "associations in one single-arm trial ; no statement about any treatment or any patient")


# ================================================================ a reader of R's serialization (format 2), no code evaluated
NA_INT = -2147483648


class R:
    """one R object: kind, value, attributes (name -> R)."""
    __slots__ = ("t", "v", "a")

    def __init__(self, t, v=None, a=None):
        self.t, self.v, self.a = t, v, (a or {})


def _open(path):
    with open(path, "rb") as h:
        head = h.read(6)
    if head[:2] == b"\x1f\x8b":
        return gzip.open(path, "rb")
    if head[:3] == b"BZh":
        return bz2.open(path, "rb")
    if head[:6] == b"\xfd7zXZ\x00":
        return lzma.open(path, "rb")
    return open(path, "rb")


class _Reader:
    PAIR = (2, 6, 3, 5, 17, 240, 239)

    def __init__(self, buf):
        self.b, self.i, self.refs = buf, 0, []

    def int(self):
        v = struct.unpack_from(">i", self.b, self.i)[0]
        self.i += 4
        return v

    def length(self):
        n = self.int()
        if n == -1:
            hi, lo = self.int(), self.int()
            n = (hi << 32) + (lo & 0xFFFFFFFF)
        return n

    def item(self):
        flags = self.int()
        t = flags & 0xFF
        has_attr, has_tag = bool(flags & (1 << 9)), bool(flags & (1 << 10))
        if t == 255:                                         # reference to an earlier symbol or environment
            k = flags >> 8
            return self.refs[(k if k else self.int()) - 1]
        if t in (254, 253, 252, 251, 250, 242, 241):
            return R("NULL" if t == 254 else "special")
        if t in (249, 248, 247):                             # namespace, package, persistent name
            if self.int() != 0:
                raise ValueError("unexpected persistent name")
            o = R("namespace", [self.item().v for _ in range(self.int())])
            self.refs.append(o)
            return o
        if t == 1:
            o = R("sym", self.item().v)
            self.refs.append(o)
            return o
        if t == 4:                                           # environment: locked, enclosure, frame, hash table, attributes
            self.int()
            o = R("env", {})
            self.refs.append(o)
            self.item()
            frame, table, a = self.item(), self.item(), self.item()
            for chain in [frame] + (list(table.v) if table.t == "list" else []):
                if chain.t == "pairlist":
                    for tag, val in chain.v:
                        o.v[tag] = val
            if a.t == "pairlist":
                o.a = dict(a.v)
            return o
        if t in self.PAIR:                                   # pairlists, read cell by cell without recursion
            out, attr = [], {}
            while True:
                if has_attr:
                    a = self.item()
                    if not out and a.t == "pairlist":
                        attr = dict(a.v)
                tag = None
                if has_tag:
                    s = self.item()
                    tag = s.v if s.t == "sym" else None
                out.append((tag, self.item()))
                flags = self.int()
                if flags & 0xFF == 254:
                    break
                if flags & 0xFF not in self.PAIR:
                    self.i -= 4
                    out.append((None, self.item()))
                    break
                has_attr, has_tag = bool(flags & (1 << 9)), bool(flags & (1 << 10))
            return R("pairlist", out, attr)
        if t == 9:
            n = self.int()
            if n == -1:
                return R("char", None)
            s = self.b[self.i:self.i + n].decode("utf-8", "replace")
            self.i += n
            return R("char", s)
        if t in (10, 13):
            n = self.length()
            o = R("lgl" if t == 10 else "int", np.frombuffer(self.b, ">i4", n, self.i).astype(np.int64))
            self.i += 4 * n
        elif t == 14:
            n = self.length()
            o = R("real", np.frombuffer(self.b, ">f8", n, self.i).astype(float))
            self.i += 8 * n
        elif t == 16:
            o = R("str", [self.item().v for _ in range(self.length())])
        elif t in (19, 20):
            o = R("list", [self.item() for _ in range(self.length())])
        elif t == 24:
            n = self.length()
            o = R("raw", self.b[self.i:self.i + n])
            self.i += n
        elif t == 25:
            o = R("S4")
        else:
            raise ValueError(f"R type {t} is not handled by this reader")
        if has_attr:
            a = self.item()
            if a.t == "pairlist":
                o.a = dict(a.v)
        return o


def read_rdata(path):
    """-> {name: R} from a file written by save() (format 2)."""
    with _open(path) as h:
        buf = h.read()
    if not buf.startswith(b"RDX2\nX\n"):
        raise ValueError(f"{Path(path).name}: not an RDX2 XDR file")
    r = _Reader(buf)
    r.i = 7
    if r.int() != 2:
        raise ValueError("serialization format is not 2")
    r.int(), r.int()
    return dict(r.item().v)


def column(o):
    """a data-frame column -> numpy array (float, or object with None for NA). Factors become their labels."""
    if o.t in ("int", "lgl"):
        lev = o.a.get("levels")
        if lev is not None:
            return np.array([None if x == NA_INT else lev.v[x - 1] for x in o.v], dtype=object)
        return np.where(o.v == NA_INT, np.nan, o.v.astype(float))
    if o.t == "real":
        return o.v.astype(float)
    if o.t == "str":
        return np.array(o.v, dtype=object)
    raise ValueError(f"column of kind {o.t}")


def data_frame(o):
    """-> (row names or None, {name: array})"""
    rn = o.a.get("row.names")
    return (list(rn.v) if rn is not None and rn.t == "str" else None), {n: column(c) for n, c in zip(o.a["names"].v, o.v)}


def matrix(o):
    """an R matrix (column-major) -> (numpy array rows x columns, row names, column names)"""
    nr, nc = (int(x) for x in o.a["dim"].v)
    dn = o.a["dimnames"].v
    v = np.array(o.v, dtype=object if o.t == "str" else None).reshape(nc, nr).T
    return v, list(dn[0].v), list(dn[1].v)


# ================================================================ statistics
def logistic(X, y):
    """-> (coefficients, log-likelihood). X holds the intercept."""
    b = np.zeros(X.shape[1])
    m = min(max(y.mean(), 1e-3), 1 - 1e-3)
    b[0] = math.log(m / (1 - m))

    def ll_of(v):
        eta = np.clip(X @ v, -30, 30)
        return float(y @ eta - np.logaddexp(0, eta).sum()), eta

    ll, eta = ll_of(b)
    for _ in range(60):
        p = 1 / (1 + np.exp(-eta))
        H = (X * (p * (1 - p))[:, None]).T @ X + 1e-9 * np.eye(X.shape[1])
        step = np.linalg.solve(H, X.T @ (y - p))
        f = 1.0
        while True:
            llc, etac = ll_of(b + f * step)
            if llc >= ll - 1e-10 or f < 1e-6:
                break
            f /= 2
        done = abs(llc - ll) < 1e-10 * (1 + abs(ll))
        b, ll, eta = b + f * step, llc, etac
        if done:
            break
    return b, ll


def cox(X, t, e):
    """Cox partial likelihood, Breslow ties. -> (coefficients, log partial likelihood). X has no intercept (may have 0 columns)."""
    o = np.argsort(-t, kind="stable")
    X, t, e = X[o], t[o], e[o].astype(float)
    n, p = X.shape
    ends = np.r_[np.flatnonzero(t[1:] != t[:-1]), n - 1]             # last index of each block of tied times (descending order)
    block = np.repeat(np.arange(len(ends)), np.diff(np.r_[-1, ends]))

    def at(b):
        eta = X @ b if p else np.zeros(n)
        c = eta.max()
        w = np.exp(eta - c)
        S0 = np.cumsum(w)[ends][block]
        ll = float(e @ (eta - np.log(S0) - c))
        if not p:
            return ll, None, None
        S1 = np.cumsum(w[:, None] * X, 0)[ends][block] / S0[:, None]
        S2 = np.cumsum(w[:, None, None] * X[:, :, None] * X[:, None, :], 0)[ends][block] / S0[:, None, None]
        g = (e[:, None] * (X - S1)).sum(0)
        H = (e[:, None, None] * (S2 - S1[:, :, None] * S1[:, None, :])).sum(0)
        return ll, g, H

    b = np.zeros(p)
    ll, g, H = at(b)
    if not p:
        return b, ll
    for _ in range(60):
        step = np.linalg.solve(H + 1e-9 * np.eye(p), g)
        f = 1.0
        while True:
            llc, gc, Hc = at(b + f * step)
            if llc >= ll - 1e-10 or f < 1e-6:
                break
            f /= 2
        done = abs(llc - ll) < 1e-10 * (1 + abs(ll))
        b, ll, g, H = b + f * step, llc, gc, Hc
        if done:
            break
    return b, ll


def fisher_3x2(rows):
    """exact test of independence for a 3 x 2 table [[a, b], ...] by full enumeration ; -> p (sum of tables no more probable)."""
    r = [int(a + b) for a, b in rows]
    c = int(sum(a for a, _ in rows))
    N = sum(r)

    def lp(x):
        return sum(gammaln(ri + 1) - gammaln(xi + 1) - gammaln(ri - xi + 1) for ri, xi in zip(r, x)) - (gammaln(N + 1) - gammaln(c + 1) - gammaln(N - c + 1))

    obs = lp([int(a) for a, _ in rows])
    tot = 0.0
    for x1 in range(0, min(r[0], c) + 1):
        for x2 in range(0, min(r[1], c - x1) + 1):
            x3 = c - x1 - x2
            if 0 <= x3 <= r[2]:
                q = lp([x1, x2, x3])
                if q <= obs + 1e-7:
                    tot += math.exp(q)
    return min(tot, 1.0)


def holm(p):
    """-> list of booleans: rejected by Holm's step-down at ALPHA."""
    order = np.argsort(p)
    rej, m = [False] * len(p), len(p)
    for k, i in enumerate(order):
        if p[i] <= ALPHA / (m - k):
            rej[i] = True
        else:
            break
    return rej


# ================================================================ expression: the package's normalisation (filterNvoom, gsScore)
def tmm(m):
    """edgeR calcNormFactors, method TMM (logratioTrim 0.3, sumTrim 0.05, weighting, reference = upper quartile nearest the mean)."""
    lib = m.sum(0).astype(float)
    f75 = np.quantile(m / lib, 0.75, axis=0)
    ref = int(np.argmin(np.abs(f75 - f75.mean())))
    out = np.ones(m.shape[1])
    with np.errstate(divide="ignore", invalid="ignore"):
        for i in range(m.shape[1]):
            obs, rf, nO, nR = m[:, i].astype(float), m[:, ref].astype(float), lib[i], lib[ref]
            logR = np.log2((obs / nO) / (rf / nR))
            absE = (np.log2(obs / nO) + np.log2(rf / nR)) / 2
            v = (nO - obs) / nO / obs + (nR - rf) / nR / rf
            fin = np.isfinite(logR) & np.isfinite(absE) & (absE > -1e10)
            logR, absE, v = logR[fin], absE[fin], v[fin]
            if not len(logR) or np.max(np.abs(logR)) < 1e-6:
                continue
            n = len(logR)
            loL, loS = math.floor(n * 0.3) + 1, math.floor(n * 0.05) + 1
            rl, ra = stats.rankdata(logR), stats.rankdata(absE)
            k = (rl >= loL) & (rl <= n + 1 - loL) & (ra >= loS) & (ra <= n + 1 - loS)
            f = np.nansum(logR[k] / v[k]) / np.nansum(1 / v[k])
            out[i] = 2 ** (0.0 if not np.isfinite(f) else f)
    return out / np.exp(np.mean(np.log(out)))


def voom_z(counts):
    """filter (CPM >= 0.25 in at least a tenth of the samples), TMM, voom log2-CPM, then each gene centred and scaled. -> (z, kept rows)"""
    lib = counts.sum(0)
    keep = ((counts / lib * 1e6) >= 0.25).sum(1) >= counts.shape[1] / 10
    m = counts[keep]
    nf = tmm(m)
    E = np.log2((m + 0.5) / (m.sum(0) * nf + 1) * 1e6)
    z = (E - E.mean(1, keepdims=True)) / E.std(1, ddof=1, keepdims=True)
    return z, keep


def gs_score(gm):
    """gsScore of the package: first principal component of the genes, signed like their mean."""
    x = gm.T - gm.T.mean(0)
    u, s, _ = np.linalg.svd(x, full_matrices=False)
    pc = u[:, 0] * s[0]
    return pc * np.sign(np.corrcoef(pc, gm.mean(0))[0, 1])


# ================================================================ reading the package (no outcome)
def digest(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for blk in iter(lambda: f.read(1 << 20), b""):
            h.update(blk)
    return h.hexdigest()


def k0(root, files):
    bad = [k for k, v in files.items() if not (root / k).is_file() or digest(root / k) != v]
    return safeguard("K0", not bad, f"checksums of the {len(files)} files equal the registered ones" + (f" ; differs: {', '.join(bad)}" if bad else ""))


def load(root):
    """-> design without the outcome: patient-level arrays, and the sample-level table kept for the later outcome reader."""
    cds = read_rdata(root / "data/cds.RData")["cds"]
    rows, ph = data_frame(cds.a["phenoData"].a["data"])
    for k in OUTCOME_COLS:                                                  # the outcome is not kept with the design ; outcome_of() reads it again
        ph.pop(k, None)
    counts, genes, samples = matrix(cds.a["assayData"].v["counts"])
    _, fd = data_frame(cds.a["featureData"].a["data"])
    sym = list(fd["Symbol"])
    if samples != rows:
        raise ValueError("the samples of the counts and of the annotation differ")
    fm = read_rdata(root / "data/fmone.RData")["fmone"]
    _, fph = data_frame(fm.a["phenoData"].a["data"])
    ks, kg, kcols = matrix(fm.a["assayData"].v["known_short"])
    ls, lg, lcols = matrix(fm.a["assayData"].v["likely_short"])
    sigs = read_rdata(root / "data/human_gene_signatures.RData")["human_gene_signatures"]
    sigs = {n: list(g.v) for n, g in zip(sigs.a["names"].v, sigs.v)}
    fid = [str(int(x)) for x in fph["ANONPT_ID"]]
    mut = {}
    frows, _ = data_frame(fm.a["phenoData"].a["data"])
    if kcols != lcols or (frows is not None and kcols != frows):
        raise ValueError("the samples of the mutation channels and of their annotation differ")
    for i, p in enumerate(fid):
        a = ks[kg.index("FGFR3"), i] if "FGFR3" in kg else None
        b = ls[lg.index("FGFR3"), i] if "FGFR3" in lg else None
        mut[p] = float(any(x not in (None, "") for x in (a, b)))
    z, keep = voom_z(counts.astype(float))
    zsym = [s for s, k in zip(sym, keep) if k]
    score = {}
    for name in SIG:
        idx = [zsym.index(g) for g in SIG[name] if g in zsym]
        score[name] = gs_score(z[idx])
    fg = z[zsym.index("FGFR3")] if "FGFR3" in zsym else np.full(len(rows), np.nan)
    S = {"rows": rows, "ph": ph, "sym": sym, "zsym": zsym, "sigs": sigs, "n_genes": counts.shape[0], "fmone n": len(fid),
         "fmone ids": fid, "used": {n: sum(g in zsym for g in SIG[n]) for n in SIG}}
    pid = list(ph["ANONPT_ID"])
    first = [i for i, p in enumerate(pid) if p not in pid[:i]]                      # one sample per patient: the first in file order
    S["first"] = first
    tmb, neo = ph["FMOne mutation burden per MB"], ph["Neoantigen burden per MB"]
    d = {"n": len(first), "ids": [pid[i] for i in first],
         "pheno": np.array([PHENO.get(x, np.nan) if x is not None else np.nan for x in ph["Immune phenotype"][first]], float),
         "ic": np.array([LEVEL3[x] if x is not None else np.nan for x in ph["IC Level"][first]], float),
         "tc": np.array([LEVEL3[x] if x is not None else np.nan for x in ph["TC Level"][first]], float),
         "tmb_raw": tmb[first].astype(float), "tmb": np.log2(1 + tmb[first].astype(float)), "neo": np.log(neo[first].astype(float)),
         "teff_raw": score["CD 8 T effector"][first], "tbrs_raw": score["gene19"][first],
         "fgfr3x": fg[first], "fgfr3m": np.array([mut.get(pid[i], np.nan) for i in first], float),
         "lund": np.array(list(ph["Lund2"][first]), dtype=object), "tcga": np.array(list(ph["TCGA Subtype"][first]), dtype=object)}
    d["teff"], d["tbrs"] = d["teff_raw"].copy(), d["tbrs_raw"].copy()
    for k in ("tmb", "neo", "teff", "tbrs", "fgfr3x"):
        v = d[k]
        ok = np.isfinite(v)
        d[k] = np.where(ok, (v - np.nanmean(v)) / np.nanstd(v), np.nan)
    d["inflamed"] = np.where(d["pheno"] == 2, 1.0, np.where(d["pheno"] == 1, 0.0, np.nan))
    return d, S


def k1(S, reg):
    """counts of the annotation, one variable at a time, against the registered ones ; and the registered gene lists."""
    ph, ok = S["ph"], []
    ok.append(len(S["rows"]) == reg["samples"] and len(S["first"]) == reg["patients"] and S["n_genes"] == reg["genes"])
    for col in ("Immune phenotype", "IC Level", "TC Level", "Lund2", "TCGA Subtype"):
        got = {k: int(sum(1 for x in ph[col] if x == k)) for k in reg[col]}
        ok.append(got == reg[col])
    ok.append(int(np.isfinite(ph["FMOne mutation burden per MB"].astype(float)).sum()) == reg["tmb known"])
    ok.append(int(np.isfinite(ph["Neoantigen burden per MB"].astype(float)).sum()) == reg["neo known"])
    ok.append(S["fmone n"] == reg["fmone samples"] and len(set(S["fmone ids"]) & set(ph["ANONPT_ID"])) == reg["fmone patients in cds"])
    ok.append(all(S["sigs"].get(n) == g for n, g in SIG.items()) and all(g in S["sym"] for gl in SIG.values() for g in gl) and "FGFR3" in S["zsym"])
    return safeguard("K1", all(ok), f"annotation counts, gene lists and genes as registered ({sum(ok)} of {len(ok)} checks) ; "
                     f"genes used after the filter: CD8 T-effector {S['used']['CD 8 T effector']} of 8, Pan-F-TBRS {S['used']['gene19']} of 19")


def evaluable_of(root, S):
    """ONLY whether a sample has an evaluable best response (CR, PR, SD or PD) ; which of the four is not returned."""
    EVENTS.append("evaluable")
    _, ph = data_frame(read_rdata(root / "data/cds.RData")["cds"].a["phenoData"].a["data"])
    return np.array([x in ("CR", "PR", "SD", "PD") for x in ph["Best Confirmed Overall Response"]])


def outcome_of(root, S):
    """the outcome, all samples: response 1 / 0 / nan, survival months, death 1 / 0."""
    EVENTS.append("outcome")
    _, ph = data_frame(read_rdata(root / "data/cds.RData")["cds"].a["phenoData"].a["data"])
    b = ph["Best Confirmed Overall Response"]
    resp = np.array([1.0 if x in ("CR", "PR") else 0.0 if x in ("SD", "PD") else np.nan for x in b])
    return {"resp": resp, "os": ph["os"].astype(float), "dead": ph["censOS"].astype(float)}


def k2(ev_s, S, reg):
    """the published sizes of the evaluable, phenotyped samples (missingness of the outcome only)."""
    ph = S["ph"]["Immune phenotype"]
    tmb = np.isfinite(S["ph"]["FMOne mutation burden per MB"].astype(float))
    tot = int(sum(1 for e, p in zip(ev_s, ph) if e and p is not None))
    by = {k: int(sum(1 for e, p, t in zip(ev_s, ph, tmb) if e and p == k and t)) for k in PHENO}
    (n0, tol), (b0, tb) = reg["evaluable phenotyped"], reg["evaluable by phenotype"]
    ok = abs(tot - n0) <= tol and all(abs(by[k] - b0[k]) <= tb for k in PHENO) and int(ev_s.sum()) == reg["evaluable"]
    return safeguard("K2", ok, f"evaluable samples {int(ev_s.sum())} (registered {reg['evaluable']}) ; evaluable and phenotyped {tot} (published {n0} +/- {tol}) ; "
                     f"evaluable, phenotyped, TMB known, by phenotype {by} (published {b0} +/- {tb})")


def k3(y_s, reg):
    ev = np.isfinite(y_s["resp"])
    ok = int(ev.sum()) == reg["evaluable"] and int(np.nansum(y_s["resp"])) == reg["responders"] and int(y_s["dead"].sum()) == reg["deaths"] \
        and set(np.unique(y_s["dead"])) <= {0.0, 1.0} and bool(np.all(y_s["os"] > 0))
    return safeguard("K3", ok, f"outcome as registered: {int(np.nansum(y_s['resp']))} responders of {int(ev.sum())} evaluable, {int(y_s['dead'].sum())} deaths "
                     f"(registered {reg['responders']}, {reg['evaluable']}, {reg['deaths']})")


# ================================================================ the analysis lines
def columns(d, terms):
    out = []
    for t in terms:
        if t in ("lund", "tcga"):
            levels = LUND if t == "lund" else TCGA
            v = d[t]
            for lev in levels[1:]:
                out.append(np.array([np.nan if x is None else float(x == lev) for x in v]))
        else:
            out.append(d[t])
    return np.column_stack(out) if out else np.zeros((d["n"], 0))


def rows_of(d, terms, outcome, ev):
    X = columns(d, terms)
    ok = np.all(np.isfinite(X), 1)
    if "lund" in terms or "tcga" in terms:
        for t in ("lund", "tcga"):
            if t in terms:
                ok &= np.array([x is not None for x in d[t]])
    return ok & ev if outcome == "resp" else ok


def fit(outcome, X1, X0, y):
    """-> (coefficients of the tested columns, likelihood ratio)"""
    if outcome == "resp":
        one = np.ones((len(X1), 1))
        b1, l1 = logistic(np.column_stack([one, X0, X1]), y["resp"])
        _, l0 = logistic(np.column_stack([one, X0]), y["resp"])
    else:
        b1, l1 = cox(np.column_stack([X0, X1]), y["os"], y["dead"])
        _, l0 = cox(X0, y["os"], y["dead"])
    return b1[-X1.shape[1]:], max(2 * (l1 - l0), 0.0)


def sec_line(spec, d, y, ev):
    sid, outcome, terms, base, direction, *_ = spec
    k = rows_of(d, terms + base, outcome, ev)
    sub = {kk: v[k] for kk, v in y.items()}
    X1, X0 = columns(d, terms)[k], columns(d, base)[k]
    b, lr = fit(outcome, X1, X0, sub)
    df = X1.shape[1]
    sign_ok = True if direction is None else bool(np.sign(b[0]) == direction)
    return {"b": b, "lr": lr, "df": df, "p": float(stats.chi2.sf(lr, df)), "n": int(k.sum()),
            "events": int(np.nansum(sub["resp"] if outcome == "resp" else sub["dead"])), "sign_ok": sign_ok}


def p1_line(d, y, ev):
    k = ev & np.isfinite(d["pheno"])
    x, r = d["pheno"][k], y["resp"][k]
    b, lr = fit("resp", x[:, None], np.zeros((k.sum(), 0)), {"resp": r})
    rates = [float(r[x == lev].mean()) if np.any(x == lev) else float("nan") for lev in (0, 1, 2)]
    counts = [(int(r[x == lev].sum()), int((x == lev).sum())) for lev in (0, 1, 2)]
    ordered = rates[2] > rates[1] > rates[0]
    p = float(stats.chi2.sf(lr, 1))
    return {"b": float(b[0]), "lr": lr, "p": p, "rates": rates, "counts": counts, "ordered": ordered,
            "confirmed": bool(b[0] > 0 and p < ALPHA and ordered), "n": int(k.sum())}


def ka_lines(d, y, ev):
    """the four published associations, patient level."""
    r = y["resp"]
    out = {}
    k = ev & np.isfinite(d["tmb_raw"])
    t = stats.ttest_ind(d["tmb_raw"][k & (r == 1)], d["tmb_raw"][k & (r == 0)], equal_var=False)
    out["KA1"] = (bool(t.pvalue < ALPHA and t.statistic > 0), f"Welch t {t.statistic:+.2f}, p {t.pvalue:.2g}, n {int(k.sum())}")
    k = ev & np.isfinite(d["ic"])
    tab = [[int(np.sum(k & (d["ic"] == lev) & (r == 1))), int(np.sum(k & (d["ic"] == lev) & (r == 0)))] for lev in (0, 1, 2)]
    p = fisher_3x2(tab)
    sh = [a / max(a + b, 1) for a, b in tab]
    out["KA2"] = (bool(p < ALPHA and sh[2] > sh[0]), f"responders / patients IC0 {tab[0][0]}/{sum(tab[0])}, IC1 {tab[1][0]}/{sum(tab[1])}, IC2+ {tab[2][0]}/{sum(tab[2])} ; Fisher p {p:.2g}")
    k = ev & np.isfinite(d["teff_raw"])
    t = stats.ttest_ind(d["teff_raw"][k & (r == 1)], d["teff_raw"][k & (r == 0)], equal_var=False)
    out["KA3"] = (bool(t.pvalue < ALPHA and t.statistic > 0), f"Welch t {t.statistic:+.2f}, p {t.pvalue:.2g}, n {int(k.sum())}")
    k = ev & (d["pheno"] == 1) & np.isfinite(d["tbrs_raw"])
    t = stats.ttest_ind(d["tbrs_raw"][k & (r == 1)], d["tbrs_raw"][k & (r == 0)], equal_var=False)
    out["KA4"] = (bool(t.pvalue < ALPHA and t.statistic < 0), f"excluded tumours: Welch t {t.statistic:+.2f} (responders minus non-responders), p {t.pvalue:.2g}, n {int(k.sum())}")
    return out


# ================================================================ power on the design, simulated outcomes only
def sim_outcome(rng, d, lp_resp, lp_os):
    """outcomes drawn from linear predictors (nan rows: lp 0) ; response share RESP_RATE, death share DEATH_SHARE."""
    lr = np.zeros(d["n"]) if lp_resp is None else np.nan_to_num(lp_resp)
    lo = np.zeros(d["n"]) if lp_os is None else np.nan_to_num(lp_os)
    a = _solve(lambda c: np.mean(1 / (1 + np.exp(-(c + lr)))), RESP_RATE)
    resp = (rng.random(d["n"]) < 1 / (1 + np.exp(-(a + lr)))).astype(float)
    cens = rng.uniform(*CENSOR, d["n"])
    e0 = rng.exponential(1.0, d["n"])
    h = _solve(lambda c: np.mean(e0 / (math.exp(c) * np.exp(lo)) < cens), DEATH_SHARE)
    tt = e0 / (math.exp(h) * np.exp(lo))
    return {"resp": resp, "os": np.minimum(tt, cens), "dead": (tt < cens).astype(float)}


def _solve(f, target, lo=-15.0, hi=15.0):
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) < target else (lo, mid)
    return (lo + hi) / 2


def planted_lp(d, plant, scale=1.0):
    lp = np.zeros(d["n"])
    for t, b in plant.items():
        if t in ("lund", "tcga"):
            lev = (LUND if t == "lund" else TCGA)[1]
            lp += scale * b * np.array([float(x == lev) for x in d[t]])
        else:
            lp += scale * b * np.nan_to_num(d[t])
    return lp


def power_p1(d, ev, rng, n, odds):
    hits = 0
    for _ in range(n):
        y = sim_outcome(rng, d, math.log(odds) * np.nan_to_num(d["pheno"]), np.zeros(d["n"]))
        hits += p1_line(d, y, ev)["confirmed"]
    return hits / n


def power_sec(spec, d, ev, rng, n, m):
    sid, outcome, terms, base, direction, *_ = spec
    P = PLANT_RESP if outcome == "resp" else PLANT_OS
    plant = {t: P[t] for t in terms}
    lp = planted_lp(d, plant) + planted_lp(d, {t: P[t] for t in base}, BASE_SHRINK)
    hits = 0
    for _ in range(n):
        y = sim_outcome(rng, d, lp if outcome == "resp" else None, lp if outcome == "os" else None)
        r = sec_line(spec, d, y, ev)
        hits += r["p"] < ALPHA / m and r["sign_ok"]
    return hits / n


def power_all(d, ev, rng, n_p1=N_PW_P1, n_s=N_PW_S):
    pw = {"P1": power_p1(d, ev, rng, n_p1, P1_OR), "P1 small": power_p1(d, ev, rng, max(n_p1 // 4, 1), P1_SMALL), "P2": power_sec(KEY, d, ev, rng, n_s, 1)}
    for s in SEC:
        pw[s[0]] = power_sec(s, d, ev, rng, n_s, len(SEC))
    return pw


# ================================================================ the run (real data and self-test)
def run(d, S, open_eval, open_outcome, reg=REG, rng=None, power=power_all, n_p1=N_PW_P1, n_s=N_PW_S):
    """d, S: design without the outcome. open_eval(): evaluable flag per sample ; open_outcome(): the outcome per sample. -> dict or None"""
    t0 = time.process_time()
    rng = rng if rng is not None else np.random.default_rng(SEED)
    if not k1(S, reg):
        return stop("K1: the annotation is not as registered ; the outcome is not read")
    first = S["first"]
    ev_s = open_eval()
    if not k2(ev_s, S, reg):
        return stop("K2: the evaluable, phenotyped samples are not those of the article ; the outcome is not read")
    ev = ev_s[first]
    say(f"  patients: {d['n']} (one sample per patient, the first in file order) ; evaluable {int(ev.sum())} ; phenotype known {int(np.isfinite(d['pheno']).sum())} ; "
        f"TMB known {int(np.isfinite(d['tmb']).sum())} ; FGFR3 mutation status known {int(np.isfinite(d['fgfr3m']).sum())} (mutated {int(np.nansum(d['fgfr3m']))})")
    say(f"  correlations among markers (no outcome): CD8 T-effector with phenotype step {_r(d['teff'], d['pheno']):+.2f}, with PD-L1 IC {_r(d['teff'], d['ic']):+.2f} ; "
        f"phenotype step with PD-L1 IC {_r(d['pheno'], d['ic']):+.2f} ; TMB with phenotype step {_r(d['tmb'], d['pheno']):+.2f}")
    pw = power(d, ev, rng, n_p1, n_s)
    say(f"  POWER on the real design, simulated outcomes ({n_p1} worlds for P1, {n_s} per secondary line ; gate {GATE:.2f}):")
    say(f"    P1 at odds ratio {P1_OR} per phenotype step: {pw['P1']:.3f} {'(gate passed)' if pw['P1'] >= GATE else '(UNDER THE GATE)'} ; at {P1_SMALL}: {pw['P1 small']:.3f} (no gate)")
    say(f"    P2 at 0.05, phenotype odds ratio 2.0 per step beside TMB and PD-L1 IC: {pw['P2']:.3f} {'(gate passed)' if pw['P2'] >= GATE else '(UNDER THE GATE)'}")
    say("    secondary, at 0.05 / " + f"{len(SEC)} each: " + " ; ".join(f"{s} {pw[s]:.2f}" for s in SID))
    todo = [s for s in SID if pw[s] >= GATE]
    say(f"  secondary lines read: {', '.join(todo) or 'none'} ; not read (power under {GATE}): {', '.join(s for s in SID if s not in todo) or 'none'}")
    y_s = open_outcome()
    if y_s is None or len(y_s["resp"]) != len(S["rows"]):
        return stop("the outcome could not be read as registered")
    if not k3(y_s, reg):
        return stop("K3: the outcome counts are not the registered ones")
    y = {k: v[first] for k, v in y_s.items()}
    ka = ka_lines(d, y, ev)
    for k in ("KA1", "KA2", "KA3", "KA4"):
        say(f"{k} ({NAMES[k]}): {'RECOVERED' if ka[k][0] else 'NOT RECOVERED'} ; {ka[k][1]}")
    if not all(v[0] for v in ka.values()):
        return stop("a published association was not recovered (known-answer check) ; P1 and the secondary lines are not computed")
    res = {"power": pw, "ka": ka, "todo": todo}
    if pw["P1"] >= GATE:
        r = p1_line(d, y, ev)
        say(f"  P1: responders / evaluable desert {r['counts'][0][0]}/{r['counts'][0][1]} ({100 * r['rates'][0]:.1f} %), excluded {r['counts'][1][0]}/{r['counts'][1][1]} "
            f"({100 * r['rates'][1]:.1f} %), inflamed {r['counts'][2][0]}/{r['counts'][2][1]} ({100 * r['rates'][2]:.1f} %) ; logistic trend per step {r['b']:+.3f} "
            f"(odds ratio {math.exp(r['b']):.2f}), likelihood ratio {r['lr']:.2f}, p {r['p']:.2g} ; strictly ordered: {'yes' if r['ordered'] else 'no'}")
        res["P1"] = r
        state = "CONFIRMED" if r["confirmed"] else "REFUTED"
        why = "" if r["confirmed"] else (" (no positive trend at 0.05)" if not (r["b"] > 0 and r["p"] < ALPHA) else " (trend positive, but the three shares are not strictly ordered)")
        say(f"P1 ({NAMES['P1']}): {state}{why} ; power {pw['P1']:.2f}")
    else:
        say(f"P1 ({NAMES['P1']}): UNINFORMATIVE ; power {pw['P1']:.2f}, under the gate, real result not computed")
    if "P1" in res and res["P1"]["confirmed"] and pw["P2"] >= GATE:
        r = sec_line(KEY, d, y, ev)
        res["P2"] = r
        ok2 = r["p"] < ALPHA and r["sign_ok"]
        say(f"P2 ({KEY[6]}): {'CONFIRMED' if ok2 else 'REFUTED'} ; coefficient per step {r['b'][0]:+.3f} (odds ratio {math.exp(r['b'][0]):.2f}) beside TMB and PD-L1 IC, "
            f"likelihood ratio {r['lr']:.2f}, p {r['p']:.2g} ; n {r['n']}, responders {r['events']} ; power {pw['P2']:.2f}")
    elif pw["P2"] < GATE:
        say(f"P2 ({KEY[6]}): UNINFORMATIVE ; power {pw['P2']:.2f}, under the gate, real result not computed")
    else:
        say(f"P2 ({KEY[6]}): NOT TESTED (fixed sequence: P1 is not confirmed) ; power {pw['P2']:.2f}")
    sec = {}
    for spec in SEC:
        if spec[0] in todo:
            sec[spec[0]] = sec_line(spec, d, y, ev)
    rej = dict(zip(todo, holm([sec[s]["p"] for s in todo]))) if todo else {}
    held = []
    for spec in SEC:
        sid, outcome, _, _, direction, fam, text = spec
        if sid not in todo:
            say(f"{sid} ({text}) [{fam}]: UNINFORMATIVE ; power {pw[sid]:.2f}, real result not computed")
            continue
        r = sec[sid]
        coef = f"coefficient {r['b'][0]:+.3f} ({'odds' if outcome == 'resp' else 'hazard'} ratio {math.exp(r['b'][0]):.2f})" if r["df"] == 1 else f"{r['df']} coefficients"
        ok = rej[sid] and r["sign_ok"]
        state = "HOLDS" if ok else ("WRONG SIGN" if rej[sid] else "DOES NOT HOLD")
        held += [sid] if ok else []
        say(f"{sid} ({text}) [{fam}]: {state} ; {coef}, likelihood ratio {r['lr']:.2f} on {r['df']} df, p {r['p']:.2g} ; n {r['n']}, "
            f"{'responders' if outcome == 'resp' else 'deaths'} {r['events']} ; Holm over {len(todo)} lines")
    res.update(sec=sec, held=held)
    gen = [s for s in held if dict((x[0], x[5]) for x in SEC)[s] == "gen"]
    spe = [s for s in held if dict((x[0], x[5]) for x in SEC)[s] == "spec"]
    rr = [s for s in held if dict((x[0], x[5]) for x in SEC)[s] == "R"]
    say(f"  Q2 read-out (no verdict): generic markers holding: {', '.join(gen) or 'none'} ; bladder-specific: {', '.join(spe) or 'none'} ; lines of the model R: {', '.join(rr) or 'none'}")
    say("  associations in one single-arm trial (no control arm: a marker of response cannot be told from a marker of prognosis) ; phenotype read by the trial's "
        "pathologists ; no statement about any treatment or any patient")
    say(f"  processor time of this run: {time.process_time() - t0:.0f} s")
    return res


def _r(a, b):
    k = np.isfinite(a) & np.isfinite(b)
    return float(np.corrcoef(a[k], b[k])[0, 1]) if k.sum() > 2 else float("nan")


def real_run(root, files=FILES, reg=REG, **kw):
    if not k0(root, files):
        return stop("K0: a file is not the registered one")
    d, S = load(root)
    return run(d, S, lambda: evaluable_of(root, S), lambda: outcome_of(root, S), reg, **kw)


def claim(log):
    """one run only: the log is created at the start ; a run that finds it there refuses to start."""
    try:
        with open(log, "x") as f:
            f.write(HEAD + "\n  THE RUN HAS STARTED ; this file is rewritten when the run ends ; if this line is the last one, the run did not end\n")
        return True
    except FileExistsError:
        print(f"E40 has already been launched: {Path(log).name} exists ; the pre-registration allows one run ; nothing was computed and nothing was written")
        return False


def guarded(fn):
    try:
        fn()
        return 0
    except Exception as err:
        say(f"  THE RUN STOPPED ON AN ERROR BEFORE ITS END ({type(err).__name__}: {err}) ; no further line, no verdict")
        say("E40: UNINFORMATIVE")                                            # audit: an error is a failed safeguard, said as such in the log
        return 1


def launch(log, pkg, files=FILES, reg=REG, **kw) -> int:
    """the real run, from the claim of the log to its last line (audit: split out of main() so that the self-test exercises it)."""
    if not claim(log):
        return 3
    mark = len(OUT)
    try:
        say(HEAD)
        code = guarded(lambda: real_run(Path(pkg), files, reg, **kw))
    except BaseException as err:                                            # interrupted (KeyboardInterrupt, SystemExit): still write what was said
        say(f"  THE RUN WAS INTERRUPTED BEFORE ITS END ({type(err).__name__}) ; no further line, no verdict")
        say("E40: UNINFORMATIVE")
        code = 1
    finally:
        Path(log).write_text("\n".join(OUT[mark:]) + "\n")
    return code


USAGE = ("usage: python3 -P sim/immunotherapy_phenotype.py PKG   (PKG = the extracted IMvigor210CoreBiologies/ folder holding data/cds.RData ; "
         "the script must be in sim/, beside results/)\n       python3 -P sim/immunotherapy_phenotype.py --selftest")


def main(argv=None, log=None) -> int:
    argv = sys.argv[1:] if argv is None else list(argv)
    if argv == ["--selftest"]:
        return selftest()
    log = HERE.parent / "results" / LOG if log is None else Path(log)      # audit: the self-test passes a log in a temporary folder
    # audit: exactly one argument, a folder holding the package data ; any option, or any second argument, is refused (an unknown or
    # mistyped option used to be dropped silently, and the one real run then started)
    if len(argv) != 1 or argv[0].startswith("-") or not Path(argv[0]).is_dir() or not (Path(argv[0]) / "data" / "cds.RData").is_file() \
            or not log.parent.is_dir():
        print(USAGE)
        return 2
    return launch(log, argv[0])


# ================================================================ self-test: simulated data only
class _Writer:
    """the inverse of the reader, for simulated files only (format 2, xz-compressed like the package's files).
    Symbols and environments enter the reference table in order of appearance, as in R ; a repeated symbol is written as a reference."""

    def __init__(self):
        self.b, self.syms, self.nref = bytearray(), {}, 0

    def int(self, v):
        self.b += struct.pack(">i", v)

    def flags(self, t, attr=False, tag=False, obj=False):
        self.int(t | (obj << 8) | (attr << 9) | (tag << 10))

    def sym(self, name):
        if name in self.syms:
            self.int((self.syms[name] << 8) | 255)
            return
        self.int(1)
        self.char(name)
        self.nref += 1
        self.syms[name] = self.nref

    def char(self, s):
        if s is None:
            self.int(9)
            self.int(-1)
            return
        e = s.encode()
        self.int(9 | (1 << 15))
        self.int(len(e))
        self.b += e

    def pairlist(self, items, attrs=None):
        for k, (tag, val) in enumerate(items):
            a = bool(attrs) and k == 0
            self.flags(2, attr=a, tag=tag is not None)
            if a:
                self.pairlist(list(attrs.items()))
            if tag is not None:
                self.sym(tag)
            self.obj(val)
        self.int(254)

    def attrs(self, o):
        if o.a:
            self.pairlist(list(o.a.items()))

    def obj(self, o):
        a = bool(o.a)
        if o.t == "NULL":
            self.int(254)
        elif o.t == "pairlist":
            self.pairlist(o.v, o.a)
        elif o.t == "env":
            self.int(4)
            self.int(0)
            self.nref += 1
            self.int(253)                                        # enclosure: the global environment
            self.int(254)                                        # frame
            names = list(o.v)
            self.flags(19)
            self.int(3)                                          # a hash table of three buckets
            for j in range(3):
                bk = [(k, o.v[k]) for k in names[j::3]]
                if bk:
                    self.pairlist(bk)
                else:
                    self.int(254)
            self.int(254)                                        # attributes
        elif o.t in ("int", "lgl"):
            self.flags(13 if o.t == "int" else 10, attr=a, obj="class" in o.a)
            self.int(len(o.v))
            self.b += np.asarray(o.v, ">i4").tobytes()
            self.attrs(o)
        elif o.t == "real":
            self.flags(14, attr=a)
            self.int(len(o.v))
            self.b += np.asarray(o.v, ">f8").tobytes()
            self.attrs(o)
        elif o.t == "str":
            self.flags(16, attr=a)
            self.int(len(o.v))
            for x in o.v:
                self.char(x)
            self.attrs(o)
        elif o.t == "list":
            self.flags(19, attr=a, obj="class" in o.a)
            self.int(len(o.v))
            for x in o.v:
                self.obj(x)
            self.attrs(o)
        elif o.t == "S4":
            self.flags(25, attr=True, obj=True)
            self.attrs(o)
        else:
            raise ValueError(o.t)


def write_rdata(path, objs):
    w = _Writer()
    w.b += b"RDX2\nX\n"
    w.int(2), w.int(197379), w.int(131840)
    w.pairlist([(k, v) for k, v in objs.items()])
    with lzma.open(path, "wb") as h:
        h.write(bytes(w.b))


def _factor(vals, levels):
    code = [NA_INT if v is None else levels.index(v) + 1 for v in vals]
    return R("int", np.array(code), {"levels": R("str", list(levels)), "class": R("str", ["factor"])})


def _df(cols, rows):
    return R("list", list(cols.values()), {"names": R("str", list(cols)), "class": R("str", ["data.frame"]), "row.names": R("str", rows)})


def _s4(cls, slots):
    a = dict(slots)
    a["class"] = R("str", [cls], {"package": R("str", ["Biobase"])})
    return R("S4", None, a)


def sim_world(rng, n=348, genes=600, dup=(255, 256)):
    """a simulated package of the real sizes: annotation, counts with the signature genes, mutation calls. -> (samples table, counts, symbols)"""
    pid = [str(10001 + i) for i in range(n)]
    pid[dup[1]] = pid[dup[0]]                                    # one patient with two samples
    rows = [f"SAM{i:012x}" for i in range(n)]
    ph = rng.choice([None, "desert", "excluded", "inflamed"], n, p=[64 / 348, 76 / 348, 134 / 348, 74 / 348])
    step = np.array([np.nan if x is None else {"desert": 0, "excluded": 1, "inflamed": 2}[x] for x in ph], float)   # audit: literal, not PHENO, so that a wrong coding is seen
    latent_t = np.nan_to_num(step, nan=1.0) * 0.9 + rng.normal(0, 0.8, n)          # CD8 T-cell signal
    latent_f = np.where(step == 0, -0.6, 0.3) + rng.normal(0, 0.9, n)                 # fibroblast TGF-beta signal
    ic = np.clip(np.round(0.35 * latent_t + 1 + rng.normal(0, 0.6, n)), 0, 2)
    tc = np.where(rng.random(n) < 0.79, 0, np.where(rng.random(n) < 0.3, 1, 2))
    tmb = np.round(np.exp(rng.normal(2.1, 0.8, n)))
    tmb[rng.random(n) < 76 / 348] = np.nan
    neo = np.exp(rng.normal(-0.1, 0.8, n))
    neo[rng.random(n) < 103 / 348] = np.nan
    lund = rng.choice(LUND, n, p=[102 / 348, 70 / 348, 92 / 348, 18 / 348, 66 / 348])
    tcga = rng.choice(TCGA, n, p=[118 / 348, 95 / 348, 69 / 348, 66 / 348])
    fg_mut = (rng.random(n) < 0.18) & (lund == "UroA") | (rng.random(n) < 0.08)
    sym = list(SIG["CD 8 T effector"]) + list(SIG["gene19"]) + ["FGFR3"] + [f"G{i}" for i in range(genes - 28)]
    base = np.exp(rng.normal(4.5, 1.5, genes))
    base[0] = 0.02                                               # one gene that the filter removes
    eff = np.zeros((genes, n))
    eff[:8] = 0.8 * latent_t
    eff[8:27] = 0.7 * latent_f
    eff[27] = 0.9 * fg_mut + 0.5 * (lund == "UroA")
    lib = np.exp(rng.normal(0, 0.3, n))
    counts = rng.poisson(base[:, None] * lib[None, :] * np.exp(eff + rng.normal(0, 0.3, (genes, n)))).astype(np.int64)
    tab = {"pid": pid, "rows": rows, "ph": list(ph), "step": step, "ic": ic, "tc": tc, "tmb": tmb, "neo": neo, "lund": list(lund), "tcga": list(tcga),
           "fg_mut": fg_mut, "lt": latent_t, "lf": latent_f}
    return tab, counts, sym


def sim_outcome_world(rng, tab, b_pheno=math.log(2.5), b_tmb=math.log(3.0), b_ic=math.log(2.2), b_teff=math.log(1.6), b_tbrs_excl=-math.log(3.0),
                      order=(0, 1, 2), hz=-0.35):
    """simulated outcome per sample. `order` maps the phenotype to the step that acts (to make a world where excluded < desert)."""
    n = len(tab["rows"])
    st = np.array([np.nan if np.isnan(s) else order[int(s)] for s in tab["step"]])
    z = lambda v: np.nan_to_num((v - np.nanmean(v)) / np.nanstd(v))                       # noqa: E731
    lp = b_pheno * np.nan_to_num(st, nan=1.0) + b_tmb * z(np.log2(1 + tab["tmb"])) + b_ic * (tab["ic"] - 1) + b_teff * z(tab["lt"]) \
        + b_tbrs_excl * z(tab["lf"]) * (tab["step"] == 1)
    a = _solve(lambda c: np.mean(1 / (1 + np.exp(-(c + lp)))), RESP_RATE)
    resp = (rng.random(n) < 1 / (1 + np.exp(-(a + lp)))).astype(float)
    best = np.where(resp == 1, rng.choice(["CR", "PR"], n, p=[0.37, 0.63]), rng.choice(["SD", "PD"], n, p=[0.27, 0.73]))
    best = np.where(rng.random(n) < 50 / 348, "NE", best)
    cens = rng.uniform(*CENSOR, n)
    tt = rng.exponential(1.0, n) / (0.06 * np.exp(hz * (lp - lp.mean())))
    return {"best": list(best), "os": np.round(np.minimum(tt, cens), 3) + 0.01, "dead": (tt < cens).astype(float)}


def write_world(folder, tab, counts, sym, out):
    n = len(tab["rows"])
    (folder / "data").mkdir(parents=True, exist_ok=True)
    cols = {
        "Best Confirmed Overall Response": _factor(out["best"], ["CR", "PR", "SD", "PD", "NE"]),
        "binaryResponse": _factor([None if b == "NE" else ("CR/PR" if b in ("CR", "PR") else "SD/PD") for b in out["best"]], ["CR/PR", "SD/PD"]),
        "IC Level": _factor([["IC0", "IC1", "IC2+"][int(v)] for v in tab["ic"]], ["IC0", "IC1", "IC2+"]),
        "TC Level": _factor([["TC0", "TC1", "TC2+"][int(v)] for v in tab["tc"]], ["TC0", "TC1", "TC2+"]),
        "Immune phenotype": _factor(tab["ph"], ["desert", "excluded", "inflamed"]),
        "FMOne mutation burden per MB": R("real", tab["tmb"]),
        "Neoantigen burden per MB": R("real", tab["neo"]),
        "ANONPT_ID": R("str", tab["pid"]),
        "os": R("real", out["os"]), "censOS": R("real", out["dead"]),
        "Lund2": _factor(tab["lund"], LUND), "TCGA Subtype": _factor(tab["tcga"], TCGA),
    }
    pheno = _s4("AnnotatedDataFrame", {"varMetadata": _df({"labelDescription": R("str", [None] * len(cols))}, list(cols)), "data": _df(cols, tab["rows"])})
    ids = [str(i + 1) for i in range(len(sym))]
    cm = R("int", counts.T.reshape(-1), {"dim": R("int", np.array(counts.shape)), "dimnames": R("list", [R("str", ids), R("str", tab["rows"])])})
    feat = _s4("AnnotatedDataFrame", {"data": _df({"entrez_id": R("str", ids), "Symbol": R("str", sym)}, ids)})
    cds = _s4("CountDataSet", {"assayData": R("env", {"counts": cm}), "phenoData": pheno, "featureData": feat})
    write_rdata(folder / "data/cds.RData", {"cds": cds})
    keepf = [i for i in range(n) if i % 6 != 5 and i != 256]                                 # about 290 samples with mutation calls
    fgenes = ["TP53", "FGFR3", "RB1"]
    ks = np.full((3, len(keepf)), None, dtype=object)
    ls = np.full((3, len(keepf)), None, dtype=object)
    for j, i in enumerate(keepf):
        if tab["fg_mut"][i]:
            (ks if j % 7 else ls)[1, j] = "c.742C>T_p.R248C(0.32,602)"
    frows = [f"FM{i:05d}" for i in keepf]
    mk = lambda m: R("str", list(m.T.reshape(-1)), {"dim": R("int", np.array(m.shape)), "dimnames": R("list", [R("str", fgenes), R("str", frows)])})   # noqa: E731
    fcols = {"ANONPT_ID": R("real", np.array([float(tab["pid"][i]) for i in keepf]))}
    fm = _s4("NChannelSet", {"assayData": R("env", {"known_short": mk(ks), "likely_short": mk(ls)}),
                             "phenoData": _s4("AnnotatedDataFrame", {"data": _df(fcols, frows)})})
    write_rdata(folder / "data/fmone.RData", {"fmone": fm})
    sl = R("list", [R("str", SIG["CD 8 T effector"]), R("str", ["B2M"]), R("str", SIG["gene19"])], {"names": R("str", ["CD 8 T effector", "APM", "gene19"])})
    write_rdata(folder / "data/human_gene_signatures.RData", {"human_gene_signatures": sl})


def reg_of(tab, out):
    """the registered counts of a simulated world, computed the way section 0 of the pre-registration counted the real ones."""
    n = len(tab["rows"])
    cnt = lambda v, lev: {k: int(sum(1 for x in v if x == k)) for k in lev}                   # noqa: E731
    ev = np.array([b != "NE" for b in out["best"]])
    by = {k: int(sum(1 for e, p, t in zip(ev, tab["ph"], np.isfinite(tab["tmb"])) if e and p == k and t)) for k in PHENO}
    tot = int(sum(1 for e, p in zip(ev, tab["ph"]) if e and p is not None))
    keepf = [i for i in range(n) if i % 6 != 5 and i != 256]
    return dict(REG, **{
        "samples": n, "patients": len(set(tab["pid"])), "genes": len(tab["counts_genes"]),
        "Immune phenotype": cnt(tab["ph"], ["desert", "excluded", "inflamed", None]),
        "IC Level": {**cnt([["IC0", "IC1", "IC2+"][int(v)] for v in tab["ic"]], ["IC0", "IC1", "IC2+"]), None: 0},
        "TC Level": {**cnt([["TC0", "TC1", "TC2+"][int(v)] for v in tab["tc"]], ["TC0", "TC1", "TC2+"]), None: 0},
        "Lund2": cnt(tab["lund"], LUND), "TCGA Subtype": cnt(tab["tcga"], TCGA),
        "tmb known": int(np.isfinite(tab["tmb"]).sum()), "neo known": int(np.isfinite(tab["neo"]).sum()),
        "fmone samples": len(keepf), "fmone patients in cds": len({tab["pid"][i] for i in keepf}),
        "evaluable phenotyped": (tot, 0), "evaluable by phenotype": (by, 1),
        "evaluable": int(ev.sum()), "responders": int(sum(1 for b in out["best"] if b in ("CR", "PR"))), "deaths": int(out["dead"].sum())})


def selftest() -> int:
    clock = time.process_time()
    rng = np.random.default_rng(4040)
    ok = {}
    say("SELFTEST (simulated data only ; nothing is written to results/) ; the heading of the real run reads:")
    say(HEAD)

    # ---- statistics against independent computations
    from scipy.optimize import minimize
    X = rng.normal(size=(300, 2))
    yb = (rng.random(300) < 1 / (1 + np.exp(-(0.3 + X @ [0.8, -0.5])))).astype(float)
    b, ll = logistic(np.column_stack([np.ones(300), X]), yb)
    nll = lambda v: -(yb @ (np.column_stack([np.ones(300), X]) @ v) - np.logaddexp(0, np.column_stack([np.ones(300), X]) @ v).sum())   # noqa: E731
    ref = minimize(nll, np.zeros(3), method="BFGS", options={"gtol": 1e-10})
    ok["logistic"] = np.allclose(b, ref.x, atol=1e-4) and abs(ll + ref.fun) < 1e-6
    tt = np.round(rng.exponential(5, 300), 0) + 1                                             # many ties
    ee = (rng.random(300) < 0.7).astype(float)

    def breslow_nll(v):
        eta = X @ v
        return -sum(ee[i] * (eta[i] - np.log(np.exp(eta[tt >= tt[i]]).sum())) for i in range(300))
    bc, lc = cox(X, tt, ee)
    refc = minimize(breslow_nll, np.zeros(2), method="BFGS", options={"gtol": 1e-9})
    ok["cox"] = np.allclose(bc, refc.x, atol=1e-4) and abs(lc + refc.fun) < 1e-5 and abs(cox(np.zeros((300, 0)), tt, ee)[1] + breslow_nll(np.zeros(2))) < 1e-8
    p2 = fisher_3x2([[7, 3], [2, 9], [0, 0]])
    ok["fisher"] = abs(p2 - stats.fisher_exact([[7, 3], [2, 9]])[1]) < 1e-9 and abs(fisher_3x2([[5, 5], [5, 5], [5, 5]]) - 1.0) < 1e-9
    ok["holm"] = holm([0.01, 0.04, 0.03, 0.2]) == [True, False, False, False] and holm([0.001, 0.012, 0.03]) == [True, True, True]
    say(f"  statistics against independent computations (logistic, Cox with ties, exact test, Holm): {all(ok[k] for k in ('logistic', 'cox', 'fisher', 'holm'))}")

    # ---- normalisation
    m = rng.poisson(np.exp(rng.normal(4, 1, (500, 1))) * np.ones((1, 6))).astype(float)
    m[:, 1] = m[:, 0] * 2                                                                     # a sample of twice the depth, same composition
    m[:50, 2] *= 8                                                                            # a sample where 50 genes are up eightfold
    nf = tmm(m)
    gm = np.vstack([np.arange(10.0) + rng.normal(0, 0.1, 10) for _ in range(5)])
    ok["tmm"] = abs(nf[1] / nf[0] - 1) < 0.02 and nf[2] < nf[0] * 0.95 and abs(np.exp(np.log(nf).mean()) - 1) < 1e-12
    ok["score sign"] = np.corrcoef(gs_score(gm), gm.mean(0))[0, 1] > 0.99 and np.corrcoef(gs_score(-gm), (-gm).mean(0))[0, 1] > 0.99
    say(f"  TMM: twice the depth gives the same factor ({nf[1] / nf[0]:.3f}), fifty genes up lowers it ({nf[2] / nf[0]:.3f}) ; score signed like the mean: {ok['score sign']}")

    # ---- the reader against the writer, on a simulated package of the real sizes
    tab, counts, sym = sim_world(rng)
    tab["counts_genes"] = sym
    out = sim_outcome_world(rng, tab)
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "IMvigor210CoreBiologies"
        write_world(root, tab, counts, sym, out)
        files = {k: digest(root / k) for k in FILES}
        reg = reg_of(tab, out)
        d, S = load(root)
        back = read_rdata(root / "data/cds.RData")["cds"]
        c2, g2, s2 = matrix(back.a["assayData"].v["counts"])
        ok["reader"] = (np.array_equal(c2, counts) and s2 == tab["rows"] and list(S["ph"]["Immune phenotype"]) == tab["ph"]
                        and np.allclose(data_frame(back.a["phenoData"].a["data"])[1]["os"], out["os"]) and not any(k in S["ph"] for k in OUTCOME_COLS) and np.array_equal(np.isnan(S["ph"]["FMOne mutation burden per MB"]), np.isnan(tab["tmb"]))
                        and d["n"] == len(set(tab["pid"])) and S["first"][255] == 255 and 256 not in S["first"]
                        and np.array_equal(d["fgfr3m"][np.isfinite(d["fgfr3m"])], tab["fg_mut"][[i for i in S["first"] if i % 6 != 5 and i != 256]].astype(float))
                        and _r(d["teff"], tab["lt"][S["first"]]) > 0.8 and _r(d["tbrs"], tab["lf"][S["first"]]) > 0.8)
        say(f"  reader: counts, samples, factors, NA, the duplicated patient, FGFR3 mutation calls read back ; signatures follow the planted signals "
            f"(r = {_r(d['teff'], tab['lt'][S['first']]):.2f} and {_r(d['tbrs'], tab['lf'][S['first']]):.2f}): {ok['reader']}")

        # ---- WORLD A: everything published is planted, phenotype acts in R's order ; full path from files to verdicts
        say("  WORLD A - simulated package, published associations planted, phenotype odds ratio 2.5 per step ; real power code with fewer worlds:")
        del EVENTS[:]
        mark = len(OUT)
        A = real_run(root, files, reg, n_p1=300, n_s=60)
        lines_A = OUT[mark:]
        ok["A order"] = EVENTS == ["evaluable", "outcome"] and lines_A.index(next(s for s in lines_A if s.startswith("    P1 at odds"))) < lines_A.index(next(s for s in lines_A if s.startswith("[PASS] K3")))
        ok["A known answer"] = A is not None and all(v[0] for v in A["ka"].values())
        ok["A P1"] = A is not None and A.get("P1", {}).get("confirmed") is True and ("P2" in A) == (A["power"]["P2"] >= GATE) and any(s.startswith("P2 (") for s in lines_A)
        ok["A lines"] = A is not None and sum(s.startswith(tuple(f"{x} (" for x in SID)) for s in lines_A) == len(SEC) and any(s.startswith("  Q2 read-out") for s in lines_A)
        powA = A["power"] if A else {}
        say(f"    power read in world A (simulated design): P1 {powA.get('P1', float('nan')):.3f}")
        # ---- stop paths on the files
        say("  STOP PATHS (each must end with 'E40: UNINFORMATIVE' and no verdict ; the [FAIL] lines are wanted):")
        del EVENTS[:]
        r = real_run(root, dict(files, **{"data/fmone.RData": "0" * 64}), reg, n_p1=10, n_s=2)
        ok["K0 stops"] = r is None and OUT[-1] == "E40: UNINFORMATIVE" and not EVENTS
        r = real_run(root, files, dict(reg, **{"tmb known": reg["tmb known"] + 1}), n_p1=10, n_s=2)
        ok["K1 stops"] = r is None and OUT[-1] == "E40: UNINFORMATIVE" and not EVENTS
        r = real_run(root, files, dict(reg, **{"evaluable phenotyped": (reg["evaluable phenotyped"][0] + 1, 0)}), n_p1=10, n_s=2)
        ok["K2 stops"] = r is None and OUT[-1] == "E40: UNINFORMATIVE" and EVENTS == ["evaluable"]
        del EVENTS[:]
        r = real_run(root, files, dict(reg, responders=reg["responders"] + 1), n_p1=10, n_s=2)
        ok["K3 stops"] = r is None and OUT[-1] == "E40: UNINFORMATIVE" and EVENTS == ["evaluable", "outcome"] and not any(s.startswith("KA1 (") for s in OUT[-4:])

    # ---- design-level worlds (no files): the verdict paths
    first = S["first"]
    ev = np.array([b != "NE" for b in out["best"]])

    def world_run(o, **kw):
        y_s = {"resp": np.array([1.0 if b in ("CR", "PR") else 0.0 if b in ("SD", "PD") else np.nan for b in o["best"]]), "os": o["os"], "dead": o["dead"]}
        rg = reg_of(tab, o)
        mark = len(OUT)
        res = run(d, S, lambda: np.array([b != "NE" for b in o["best"]]), lambda: y_s, rg, **kw)
        return res, OUT[mark:]

    fixed = lambda p1, s: (lambda d_, ev_, rng_, a=None, b=None: dict({"P1": p1, "P1 small": 0.5, "P2": s}, **{k: s for k in SID}))   # noqa: E731
    say("  WORLD B - known answer broken (TMB planted at zero, and no PD-L1 effect): the run must stop after the KA lines")
    oB = sim_outcome_world(rng, tab, b_tmb=0.0, b_ic=0.0, b_teff=0.0, b_tbrs_excl=0.0, b_pheno=0.0)
    B, lines = world_run(oB, power=fixed(0.9, 0.9))
    ok["KA stops"] = B is None and OUT[-1] == "E40: UNINFORMATIVE" and any("NOT RECOVERED" in s for s in lines) and not any(s.startswith("P1 (") for s in lines)
    say("  WORLD C - phenotype acts in the order inflamed > desert > excluded (R's order broken), the rest as published")
    oC = sim_outcome_world(rng, tab, b_pheno=math.log(4.0), order=(1, 0, 2))
    C, lines = world_run(oC, power=fixed(0.9, 0.9))
    ok["C refuted"] = (C is not None and C["P1"]["confirmed"] is False and any(s.startswith("P1 (") and "REFUTED" in s for s in lines)
                       and "P2" not in C and any(s.startswith("P2 (") and "NOT TESTED" in s for s in lines))
    say("  WORLD D - gates failed by hand (P1 0.5, secondary 0.5): P1 and every secondary line UNINFORMATIVE, real results not computed")
    oD = sim_outcome_world(rng, tab)
    D, lines = world_run(oD, power=fixed(0.5, 0.5))
    ok["gates stop"] = (D is not None and "P1" not in D and not D["sec"] and any(s.startswith("P1 (") and "UNINFORMATIVE" in s for s in lines)
                        and sum(1 for s in lines if s.startswith(tuple(f"{x} (" for x in SID)) and "UNINFORMATIVE" in s) == len(SEC))
    say("  WORLD E - secondary gates passed by hand for some lines only: Holm counts only the lines read")
    part = lambda d_, ev_, rng_, a=None, b=None: dict({"P1": 0.9, "P1 small": 0.5, "P2": 0.5}, **{k: (0.9 if k in ("S4", "S8", "S12") else 0.1) for k in SID})   # noqa: E731
    E, lines = world_run(oD, power=part)
    ok["partial Holm"] = (E is not None and sorted(E["sec"]) == ["S12", "S4", "S8"] and all("Holm over 3 lines" in s for s in lines if s.startswith(("S4 (", "S8 (", "S12 (")))
                          and "P2" not in E and any(s.startswith("P2 (") and "UNINFORMATIVE" in s for s in lines))

    # ---- calibration: worlds where the phenotype does nothing (other published effects kept)
    n_null = 200
    say(f"  CALIBRATION - {n_null} simulated outcomes on this design with no phenotype effect: P1 must be confirmed in at most 5 %")
    hits = 0
    for _ in range(n_null):
        o = sim_outcome_world(rng, tab, b_pheno=0.0, b_teff=0.0, b_ic=0.0)
        yy = {"resp": np.array([1.0 if b in ("CR", "PR") else 0.0 if b in ("SD", "PD") else np.nan for b in o["best"]])[first]}
        hits += p1_line(d, yy, np.array([b != "NE" for b in o["best"]])[first])["confirmed"]
    ok["calibration P1"] = hits / n_null <= 0.05
    say(f"    P1 confirmed in {hits} of {n_null} null worlds ({100 * hits / n_null:.1f} %)")
    say("  CALIBRATION - 100 worlds with nothing planted at all, every secondary line read: some line holds (family-wise) in at most 8 %")
    fam = 0
    for _ in range(100):
        o = sim_outcome_world(rng, tab, b_pheno=0.0, b_tmb=0.0, b_ic=0.0, b_teff=0.0, b_tbrs_excl=0.0, hz=0.0)
        y = {"resp": np.array([1.0 if b in ("CR", "PR") else 0.0 if b in ("SD", "PD") else np.nan for b in o["best"]])[first], "os": o["os"][first], "dead": o["dead"][first]}
        evw = np.array([b != "NE" for b in o["best"]])[first]
        res = [sec_line(s, d, y, evw) for s in SEC]
        rej = holm([r["p"] for r in res])
        fam += any(rj and r["sign_ok"] for rj, r in zip(rej, res))
    ok["calibration family"] = fam / 100 <= 0.08
    say(f"    some secondary line holds in {fam} of 100 null worlds")

    # ---- power on the simulated design with the registered sizes
    say("  POWER on the simulated design, registered sizes (the real run recomputes these on the real design ; those bind):")
    pw = power_all(d, ev[first], np.random.default_rng(SEED), n_p1=1000, n_s=200)
    say(f"    P1 at odds ratio {P1_OR}: {pw['P1']:.3f} ; at {P1_SMALL}: {pw['P1 small']:.3f} ; P2 {pw['P2']:.3f}")
    say("    secondary: " + " ; ".join(f"{s} {pw[s]:.2f}" for s in SID))
    ok["power computed"] = 0.0 <= pw["P1"] <= 1.0

    # ---- AUDIT CHECKS (added by the independent audit ; no rule, bar, size or seed of the test is changed ; they draw from their
    # own generator, so every number printed above is the same as before the audit)
    say("  AUDIT CHECKS (added before the run by the independent audit):")
    arng = np.random.default_rng(4041)
    evf = ev[first]
    # (1) Holm inside run(): the verdict of every line read must be Holm's, computed here independently (adjusted p values),
    #     and at least one world must have a line that a test without correction would have passed
    null3 = ("S10", "S11", "S13")                                   # lines with nothing planted in the simulated outcome
    gate3 = lambda d_, ev_, rng_, a=None, b=None: dict({"P1": 0.9, "P1 small": 0.5, "P2": 0.5}, **{k: (0.9 if k in null3 else 0.1) for k in SID}) # noqa: E731
    holm_ok, differ = True, 0
    QUIET[0], qmark = True, len(OUT)
    for _ in range(80):
        o = sim_outcome_world(arng, tab)
        Hr, _lines = world_run(o, power=gate3)
        if Hr is None:
            continue
        ps = [Hr["sec"][s]["p"] for s in null3]
        srt = sorted(range(3), key=lambda i: ps[i])
        adj, run_max = [0.0] * 3, 0.0
        for j, i in enumerate(srt):
            run_max = max(run_max, min(1.0, (3 - j) * ps[i]))
            adj[i] = run_max
        want = {s for s, a in zip(null3, adj) if a <= ALPHA}
        holm_ok &= set(Hr["held"]) == want
        differ += any(p < ALPHA and a > ALPHA for p, a in zip(ps, adj))
    QUIET[0] = False
    del OUT[qmark:]
    ok["audit Holm in run"] = holm_ok and differ >= 1
    say(f"    Holm in the run: verdicts equal to Holm computed independently in 80 worlds: {holm_ok} ; worlds where no correction would differ: {differ}")
    # (1b) the phenotype coding of the design, read against labels with a literal map (the simulated world no longer uses PHENO)
    lit = {"desert": 0.0, "excluded": 1.0, "inflamed": 2.0}
    labs = [tab["ph"][i] for i in first]
    ok["audit phenotype coding"] = all((np.isnan(v) if lab is None else v == lit[lab]) for v, lab in zip(d["pheno"], labs)) \
        and all((np.isnan(v) if lab not in ("inflamed", "excluded") else v == float(lab == "inflamed")) for v, lab in zip(d["inflamed"], labs))
    say(f"    phenotype coding desert 0, excluded 1, inflamed 2 (and inflamed-vs-excluded indicator) read against the labels: {ok['audit phenotype coding']}")
    # (2) the survival lines use time and event the right way round: in world A (survival planted, TMB lowers the hazard) S14 holds with
    #     hazard ratio < 1, and a line's likelihood ratio equals the one of a direct Cox fit
    yA = {"resp": np.array([1.0 if b in ("CR", "PR") else 0.0 if b in ("SD", "PD") else np.nan for b in out["best"]])[first],
          "os": out["os"][first], "dead": out["dead"][first]}
    rS = sec_line(SEC[13], d, yA, evf)
    kS = np.isfinite(d["tmb"])
    lr_direct = 2 * (cox(d["tmb"][kS][:, None], yA["os"][kS], yA["dead"][kS])[1] - cox(np.zeros((int(kS.sum()), 0)), yA["os"][kS], yA["dead"][kS])[1])
    ok["audit survival"] = (A is not None and "S14" in A["todo"] and "S14" in A["held"] and A["sec"]["S14"]["b"][0] < 0
                            and rS["b"][0] < 0 and abs(rS["lr"] - lr_direct) < 1e-8 and rS["n"] == int(kS.sum()))
    say(f"    survival: S14 in world A held with hazard ratio {math.exp(rS['b'][0]):.2f} ; likelihood ratio equal to a direct Cox fit: {abs(rS['lr'] - lr_direct) < 1e-8} ; "
        f"all patients used, not only the evaluable ones: {rS['n'] == int(kS.sum())}")
    # (2b) the registered direction is read: response falling with TMB fails the sign of S4 ; a hazard rising with TMB fails S14
    zt = np.nan_to_num(d["tmb"])
    y_dn = {"resp": (arng.random(d["n"]) < 1 / (1 + np.exp(2 * zt))).astype(float), "os": yA["os"], "dead": yA["dead"]}
    y_up = dict(y_dn, resp=(arng.random(d["n"]) < 1 / (1 + np.exp(-2 * zt))).astype(float))
    y_hz = dict(y_dn, os=arng.exponential(1.0, d["n"]) / np.exp(zt), dead=np.ones(d["n"]))
    sd_, su_, sh_ = sec_line(SEC[3], d, y_dn, evf), sec_line(SEC[3], d, y_up, evf), sec_line(SEC[13], d, y_hz, evf)
    gate14 = lambda d_, ev_, rng_, a=None, b=None: dict({"P1": 0.9, "P1 small": 0.5, "P2": 0.5}, **{k: (0.9 if k == "S14" else 0.1) for k in SID})  # noqa: E731
    QUIET[0], qmark = True, len(OUT)
    Wr, wl = world_run(sim_outcome_world(arng, tab, hz=0.35), power=gate14)          # survival planted the wrong way: TMB raises the hazard
    QUIET[0] = False
    del OUT[qmark:]
    wrong_ok = Wr is not None and "S14" not in Wr["held"] and any(x.startswith("S14 (") and "WRONG SIGN" in x for x in wl)
    ok["audit sign"] = wrong_ok and (not sd_["sign_ok"]) and su_["sign_ok"] and sh_["b"][0] > 0 and not sh_["sign_ok"] and sec_line(SEC[13], d, yA, evf)["sign_ok"]
    say(f"    registered direction: S4 with response falling in TMB marked wrong sign: {not sd_['sign_ok']} ; S14 with hazard rising in TMB marked wrong sign: {not sh_['sign_ok']} ; S4 rising and S14 of world A read with the right sign: {su_['sign_ok'] and sec_line(SEC[13], d, yA, evf)['sign_ok']}")
    # (3) strict ordering: a significant positive trend with desert = excluded must not confirm P1 ; strictly ordered shares must
    dd = {"pheno": np.repeat([0.0, 1.0, 2.0], 40)}
    mk = lambda a, b, c: {"resp": np.r_[np.arange(40) < a, np.arange(40) < b, np.arange(40) < c].astype(float)}      # noqa: E731
    tie, strict = p1_line(dd, mk(12, 12, 32), np.ones(120, bool)), p1_line(dd, mk(10, 12, 32), np.ones(120, bool))
    ok["audit strict order"] = (tie["b"] > 0 and tie["p"] < ALPHA and not tie["ordered"] and not tie["confirmed"] and strict["confirmed"])
    say(f"    strict ordering: shares 30 % = 30 % < 80 % (trend p {tie['p']:.2g}) not confirmed: {not tie['confirmed']} ; 25 % < 30 % < 80 % confirmed: {strict['confirmed']}")
    # (4) the power of a secondary line is computed at the Holm-Bonferroni bar 0.05 / 25, below its power at 0.05
    p25 = power_sec(SEC[2], d, evf, np.random.default_rng(7), 100, len(SEC))
    p01 = power_sec(SEC[2], d, evf, np.random.default_rng(7), 100, 1)
    ok["audit power bar"] = p25 < p01
    say(f"    power bar: S3 power at 0.05 / 25 {p25:.2f} < at 0.05 {p01:.2f}: {p25 < p01}")
    # (5) the launch of the real run, on a simulated package: a failed safeguard and an error are written to the log, each ending with
    #     'E40: UNINFORMATIVE' ; a second launch is refused and leaves the log as it was ; malformed arguments are refused
    with tempfile.TemporaryDirectory() as tmp:
        root = Path(tmp) / "IMvigor210CoreBiologies"
        write_world(root, tab, counts, sym, out)
        files = {k: digest(root / k) for k in FILES}
        reg = reg_of(tab, out)
        l0, l1 = Path(tmp) / "k0.txt", Path(tmp) / "err.txt"
        c0 = launch(l0, root, dict(files, **{"data/cds.RData": "0" * 64}), reg, n_p1=10, n_s=2)
        t0 = l0.read_text().splitlines()
        c1 = launch(l1, root, files, {k: v for k, v in reg.items() if k != "evaluable"}, n_p1=10, n_s=2)
        t1 = l1.read_text().splitlines()
        c2 = launch(l0, root, files, reg, n_p1=10, n_s=2)

        def _interrupt(*_a, **_k):
            raise KeyboardInterrupt
        l3 = Path(tmp) / "interrupted.txt"
        c3 = launch(l3, root, files, reg, n_p1=10, n_s=2, power=_interrupt)
        t3 = l3.read_text().splitlines()
        ok["audit launch log"] = (c0 == 0 and t0[0] == HEAD and any(s.startswith("[FAIL] K0") for s in t0) and t0[-1] == "E40: UNINFORMATIVE"
                                  and c1 == 1 and any(s.startswith("  THE RUN STOPPED ON AN ERROR") and "KeyError" in s for s in t1) and t1[-1] == "E40: UNINFORMATIVE"
                                  and c2 == 3 and l0.read_text().splitlines() == t0
                                  and c3 == 1 and any("INTERRUPTED" in x for x in t3) and t3[-1] == "E40: UNINFORMATIVE")
        nl = Path(tmp) / "never" / LOG                              # a log the refused launches must not create ; results/ is never touched
        nl.parent.mkdir()
        ok["audit arguments"] = (main(["--selftset", str(root)], nl) == 2 and main(["--dry", str(root)], nl) == 2 and main([str(root), str(root)], nl) == 2
                                 and main(["--dry"], nl) == 2 and main([str(Path(tmp))], nl) == 2 and main(["--selftest", "x"], nl) == 2 and not nl.exists())
    say(f"    launch: failed safeguard written to the log with 'E40: UNINFORMATIVE': {c0 == 0 and t0[-1] == 'E40: UNINFORMATIVE'} ; error written: {c1 == 1 and t1[-1] == 'E40: UNINFORMATIVE'} ; "
        f"second launch refused, log unchanged: {c2 == 3} ; interrupted run written: {c3 == 1 and t3[-1] == 'E40: UNINFORMATIVE'} ; unknown option, two folders, a folder without data/ refused: {ok['audit arguments']}")

    # ---- one run only, arguments
    with tempfile.TemporaryDirectory() as tmp:
        lp = Path(tmp) / LOG
        first_c, again = claim(lp), claim(lp)
        ok["one run only"] = first_c and not again and lp.read_text().startswith(HEAD)
    ok["arguments"] = main([], Path(tempfile.gettempdir()) / "e40_never" / LOG) == 2 and main(["/nonexistent/folder"], Path(tempfile.gettempdir()) / "e40_never" / LOG) == 2
    ok["error path"] = (guarded(lambda: 1 / 0) == 1 and OUT[-2].startswith("  THE RUN STOPPED ON AN ERROR") and OUT[-1] == "E40: UNINFORMATIVE"
                        and guarded(lambda: None) == 0)
    say(f"  one run only: a second launch is refused: {ok['one run only']} ; bad arguments refused: {ok['arguments']}")
    say(f"  processor time of the self-test: {(time.process_time() - clock) / 60:.1f} minutes")
    print("SELFTEST", "PASS" if all(ok.values()) else "FAIL", ok)
    OUT.append("SELFTEST " + ("PASS" if all(ok.values()) else "FAIL") + " " + str(ok))
    return 0 if all(ok.values()) else 1


if __name__ == "__main__":
    sys.exit(main())
