"""The Callens-Maurin dual model: a cell-level model of cancer onset, a statistical model beside it, and a rule to keep them honest.

Four parts, each a small module:

    kal   Knudson-type Age Likelihood          the cell model M (initiation, clonal growth, conversion)
    res   Reseau, Escape, Surveillance         the network model R: the immune system lets part of M's clones escape
    xav   eXpectation As offset, Verified      the statistical model S and the dual layer D, which starts from M (x R)
    lia   Level In-the-large Adjustment        the shrunk recalibration of the level from observed and expected counts

The chain: M -> R -> D -> level adjustment. R's numbers live in immunity.json, each with its test and status.

Keep each claim tied to its test:
A model that fits is not a model that is true;
Leave any number without a source out of the registry.

Look at what the dual layer has to alter:
If nothing, the written biology summarises these data;
A non-zero alteration names what it lacks.

eXpect little from one blood sample;
Ask what could not have been seen;
Verify on people never used for fitting.

Research tool. Not validated for a patient; no diagnostic or therapeutic use. The bricks are other people's work
(Moolgavkar, Venzon and Knudson for the two-stage model; Crowther et al. 2014 for the flexible parametric form;
Binuya et al. 2022 for the updating steps): see README.md. Written by a language model; not reviewed by a human.
"""
import cellmodel as _cellmodel  # noqa: F401  (puts the engine's folder on the path)

from . import kal, lia, res, xav  # noqa: E402
from .demo import run as demo  # noqa: E402

__version__ = "1.2.0"
__all__ = ["kal", "res", "xav", "lia", "demo", "__version__"]
