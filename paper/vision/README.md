# Vision paper (EN/FR): working draft

*Written 2026-12-13 by a language model (Claude). Not human-checked. Not published, not peer-reviewed. Research only: no clinical claim, no medical advice.*

- `en/vision_en.tex`, `en/vision_en.pdf`: English version.
- `fr/vision_fr.tex`, `fr/vision_fr.pdf`: French version, same content and same numbers.
- `preamble_common.tex`: shared preamble (house style of `paper/en` and `paper/fr`).
- `figures/make_figures.py`: builds the five figures in both languages from the result files; `figures/figure_values.json` holds the plotted values.
- `NUMBERS.md`: each number of the paper and the file it comes from.
- Checked on 2026-12-13 by a second language-model session that did not write the paper; its corrections are listed in `NUMBERS.md`, section 10. This is not a human check.

Build, from the repository root:

```
python3 paper/vision/figures/make_figures.py      # needs matplotlib, numpy, duckdb
(cd paper/vision/en && latexmk -pdf vision_en.tex)
(cd paper/vision/fr && latexmk -pdf vision_fr.tex)
```

The author list is left to the laboratory's owner. The five replays quoted in table 3 are on unmerged branches; their numbers may be corrected by review.
