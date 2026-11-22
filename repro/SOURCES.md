# Sources of the raw data: where each file comes from, and what may be done with it

Written on 22 November 2026 by a language model, for the reproduction of the
repository `SocrateAI-Scientific-Oncology-Epigenetics`. Not reviewed by a
person and not legal advice. The repository was only read. The files listed
here are those of the cache `/mnt/data/xdev-cache/elenchus-geo`; none of them
is copied into this directory.

Files of this directory:

| File | What it is |
|---|---|
| `manifest.psv` | one row per raw file read by a script: path, size, sha256, address, source, scripts, redistribution |
| `url_status.tsv` | for each row, how its address was checked |
| `fetch.py` | downloads and checks the rows (`python3 fetch.py DATA_ROOT [--only SOURCE] [--check-only]`, `--selftest`) |
| `check_only.txt` | output of `python3 fetch.py /mnt/data/xdev-cache/elenchus-geo --check-only` |
| `SOURCES.md` | this file |
| `_work/`, `_trace/`, `_all_sha256.txt` | working files: address checks, pages read, traced runs, checksums of the whole cache |

## 1. Reuse terms, source by source

Rule of the programme: a downloaded file is redistributed only when its
licence clearly allows it. The third column is my classification under that
rule. "Not established" does not mean "forbidden": it means that the text
read does not say that copies may be passed on.

Pages were opened on 22 November 2026. "Read directly" means an anonymous
plain request returned the page and the quotation was copied from its text.
"Read through an automated page fetch" means that a plain request was
refused (HTTP 403) and the page was read by a fetching tool that returns
short excerpts: these quotations were not compared with the page by eye.

| Source (value of `source` in the manifest) | Terms read: page and quotation | Classification |
|---|---|---|
| **NHANES public-use files**, NCHS / CDC (`nhanes`): survey, laboratory, telomere files, and the epigenetic biomarker file `dnmepi` | NCHS Data User Agreement, https://www.cdc.gov/nchs/policy/data-user-agreement.html (linked from the NHANES home page, which was read directly; the agreement itself was read through an automated page fetch, the plain request returned HTTP 403): "Researchers who use NCHS public-use data files can only use the information for statistical analysis or reporting purposes." ; "Make no attempt to learn the identity of any person or establishment included in these data." ; "Not link this dataset with individually identifiable data from other NCHS or non-NCHS datasets." ; "By using these data you signify your agreement to comply with the above-stated statutorily based requirements." The fetch reported no sentence on redistribution on that page. General CDC page https://www.cdc.gov/other/agencymaterials.html (automated page fetch; plain request HTTP 403), on materials of the CDC website: "is in the public domain, and may be freely used or reproduced without obtaining copyright permission." | **not established — do not redistribute.** Use is allowed under the conditions of the agreement. The agreement does not speak of copies; the public-domain sentence is general, is about the website's materials, and was read only through the fetch. The files are fetched from CDC by anyone in a few minutes |
| **NCHS public-use Linked Mortality Files**, follow-up to 31 December 2019 (`nchs-linked-mortality`) | https://www.cdc.gov/nchs/data-linkage/mortality-public.htm (automated page fetch; plain request HTTP 403): "For certain records, the follow-up time or underlying cause of death were substituted with synthetic values." ; "Restricted-use LMFs can be accessed only through the NCHS Research Data Center (RDC) network for approved projects." The fetch reported no sentence on a data use agreement, on redistribution or on a required citation on that page. The Data User Agreement above applies to NCHS public-use files in general | **not established — do not redistribute.** Same reasons |
| **NCBI GEO** (`geo`): GSE51810, GSE57342, GSE149255, GSE75133, GSE194040, GSE198673, GSE198670 samples, platform GPL13534 | GEO disclaimer, https://www.ncbi.nlm.nih.gov/geo/info/disclaimer.html: **could not be opened** (a browser check is returned to a plain request and to the automated fetch, as already noted in `protocol/PREREG-E32-known-answer-trial.md`). NCBI policies, https://www.ncbi.nlm.nih.gov/home/about/policies/ (read directly): "NCBI itself places no restrictions on the use or distribution of the data contained therein. Nor do we accept data when the submitter has requested restrictions on reuse or redistribution. However, some submitters of the original data (or the country of origin of such data) may claim patent, copyright, or other intellectual property rights in all or a portion of the data (that has been submitted). […] Therefore, NCBI cannot provide comment or unrestricted permission concerning the use, copying, or distribution of the information contained in the molecular databases." NCBI FTP notice, https://ftp.ncbi.nlm.nih.gov/README.ftp (read directly): "ALL DATA HERE IS PUBLIC, NON-SENSITIVE, UNRESTRICTED SCIENTIFIC DATA SHARING AMONG SCIENTIFIC COMMUNITIES." | **not established — do not redistribute.** The GEO page could not be opened; NCBI places no restriction of its own but states that it cannot give permission for the submitters. No series record was searched for a licence line here (E32 did it for GSE194040: none) |
| **cBioPortal datahub, MSK-IMPACT 2017** (`cbioportal-datahub`), Zehir et al., Nat Med 2017 | File `LICENSE` of the study folder, https://raw.githubusercontent.com/cBioPortal/datahub/master/public/msk_impact_2017/LICENSE (read directly; identical to the copy in the cache): "The data are available under the ODC Open Database License (ODbL) […]: you are free to share and modify the data so long as you attribute any public use of the database, or works produced from the database; keep the resulting data-sets open; and offer your shared or adapted version of the data-set under the same ODbL license." | **allowed with conditions**: attribution; any shared or adapted version under the same ODbL licence; kept open |
| **Fabre et al., Nature 2022, supplementary tables** (`fabre-2022-supplement`), doi 10.1038/s41586-022-04785-z | Article page, https://www.nature.com/articles/s41586-022-04785-z (read directly), "Rights and permissions": "Open Access This article is licensed under a Creative Commons Attribution 4.0 International License, which permits use, sharing, adaptation, distribution and reproduction in any medium or format, as long as you give appropriate credit to the original author(s) and the source, provide a link to the Creative Commons license, and indicate if changes were made. The images or other third party material in this article are included in the article's Creative Commons license, unless indicated otherwise in a credit line to the material." | **allowed with conditions**: CC BY 4.0 (credit to authors and source, link to the licence, say if changed). Limit: the page has no separate sentence on the supplementary tables; they are taken here as part of the article |
| **Mack, Pershad et al., Haematologica 2025, table `Mack_Pershad_s01.txt`** (`mack-pershad-2025-github`), repository `bicklab/mtp` | Repository record, https://api.github.com/repos/bicklab/mtp (read directly): field `license` is `null`; no licence file in the listing of the pinned commit. `protocol/PREREG-E22-clone-growth-measured.md` says the same: "No licence is stated in the repository" | **not established — do not redistribute** |
| **Tomasetti & Vogelstein, Science 2015, Table S1, held as an unofficial transcription** (`tomasetti-2015-transcription`), gist `lmmx/4ab13755925e068d2999` | Gist page, https://gist.github.com/lmmx/4ab13755925e068d2999 (automated page fetch): no licence; description "Tomasetti & Vogelstein (2015) Science 'bad luck of cancer' paper supplementary table S1. Finalised via Yaniv Erlich & Aaron Quinlan's draft clean-ups of the PDF supplement". Article page https://www.science.org/doi/10.1126/science.1260825: **could not be opened** (HTTP 403). Crossref record of the DOI (read directly): publisher American Association for the Advancement of Science, licence address `http://www.sciencemag.org/about/science-licenses-journal-article-reuse`, not opened | **not established — do not redistribute.** A third party's retyping of a publisher's supplement, with no licence on either side; not checked against the official supplement |
| **Cross-reactive probe list, Chen et al., Epigenetics 2013, held as a third-party copy** (`chen-2013-crossreactive-copy`), repository `sirselim/illumina450k_filtering` | Repository record, https://api.github.com/repos/sirselim/illumina450k_filtering (read directly): field `license` is `null`. Its README (read directly) attributes the file to Chen et al. 2013. Article, https://pmc.ncbi.nlm.nih.gov/articles/PMC3592906/ (automated page fetch): "Copyright © 2013 Landes Bioscience" ; "This is an open-access article licensed under a Creative Commons Attribution-NonCommercial 3.0 Unported License." ; "The article may be redistributed, reproduced, and reused for non-commercial purposes," ; "provided the original source is properly cited." | **not established — do not redistribute.** The file held is a copy in a repository without licence. The article's licence would allow non-commercial copies with citation if it covers the list; that was not established |
| **ENCODE** (`encode`): peak files and gene quantifications | https://www.encodeproject.org/help/citing-encode/ (read directly), "Data Use Policy for External Users": "External data users may freely download, analyze and publish results based on any ENCODE data without restrictions. This applies to all datasets, regardless of type or size, and includes no grace period for ENCODE data producers, either as individual members or as part of the Consortium." ; "We request that researchers who use ENCODE datasets (published or unpublished) in publications and presentations cite the ENCODE Consortium in all of the following ways: […] Reference the ENCODE accession numbers of the datasets (ENCSR...) and files (ENCFF...) used" | **not established — do not redistribute.** Use is unrestricted, with a request to cite. The sentence names downloading, analysing and publishing results; it does not name copies of the files. This is the least clear-cut classification of the table: a reader could reasonably call it "clearly allowed" |

Sources not named in the request, but read by a script:

| Source | Terms read: page and quotation | Classification |
|---|---|---|
| **HGNC complete set** (`hgnc`), read by G4k | https://www.genenames.org/about/license/ (read directly): "all data is released under the Creative Commons Public Domain (CC0) License . This means that any form of reuse of the content is permitted ." ; "Although stating the source is not mandatory, the HGNC recommends attribution" | **redistribution clearly allowed** (CC0) |
| **GENCODE v29 basic annotation** (`gencode`), read by G4l | https://www.gencodegenes.org/pages/data_access.html (read directly): "All the GENCODE project data is open access and can be accessed by any of the following methods." No licence sentence on that page | **not established — do not redistribute** |
| **EPIC hg38 manifest, Zhou laboratory** (`zhou-infinium-annotation`), read by G4l | Repository record, https://api.github.com/repos/zhou-lab/InfiniumAnnotationV1 (read directly; the repository is now named `zhou-lab/InfiniumAnnotationData`): field `license` is `null` | **not established — do not redistribute** |
| **Hugging Face dataset `openaging/human_methylation_bench_ver1_train`**, read by G4d, not held in the cache | Dataset record at the pinned revision, https://huggingface.co/api/datasets/openaging/human_methylation_bench_ver1_train/revision/86aeb0f5cf9a89931e5332e667bc0f2a43aebc55 (read directly): tag `license:cc-by-4.0`. The dataset card was not read; the 65 underlying studies have their own terms, not examined | allowed with conditions (CC BY 4.0), as tagged; not a row of the manifest |

## 2. Addresses: where they come from and how each was checked

The repository holds no download script and almost no file address. It
names the hosts (`program/REFERENCES.md`: `wwwn.cdc.gov/Nchs/Data/Nhanes/Public`,
`ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality`,
`wwwn.cdc.gov/nchs/nhanes/dnam`, `encodeproject.org`, `public-download-files/hgnc`),
the accession numbers, the commit of `bicklab/mtp`, the gist and the
third-party repository of the probe list. Each address of the manifest was
therefore built from those and then checked, one anonymous request at a
time (User-Agent `elenchus-lit-screen`), without downloading the file
again, except nine small files (1.5 MB in all) fetched once to test
`fetch.py` from end to end. The check of each row is in `url_status.tsv`.

| Address form | Rows | Check |
|---|---|---|
| `https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/<first year>/DataFiles/<FILE>.xpt` (NHANES; telomere files included) | 270 | HEAD 200 and `Content-Length` equal to the local size, for every row. Two files fetched again, sha256 equal. The older form `https://wwwn.cdc.gov/Nchs/Nhanes/<cycle>/<FILE>.XPT` now answers with an HTML page (tried on `DEMO_C`): not used |
| `https://wwwn.cdc.gov/nchs/data/nhanes/dnam/dnmepi.sas7bdat` | 1 | HEAD 200, same size (1,245,184 bytes). The repository gives only the directory `wwwn.cdc.gov/nchs/nhanes/dnam`; the file address is a guess that the size confirms |
| `https://ftp.cdc.gov/pub/Health_Statistics/NCHS/datalinkage/linked_mortality/NHANES_<years>_MORT_2019_PUBLIC.dat` | 15 | HEAD 200, same size. One file fetched again, sha256 equal |
| `https://ftp.ncbi.nlm.nih.gov/geo/series/…/suppl/`, `…/matrix/`, `geo/samples/…/suppl/`, `geo/platforms/GPL13nnn/GPL13534/suppl/` | 17 | HEAD 200, same size. One series matrix fetched again, sha256 equal. The 1.36 GB file was not fetched again |
| `https://www.encodeproject.org/files/<ENCFF…>/@@download/<file>` | 16 | md5 and size of the ENCODE file record equal those of the local file, all 16. One file fetched again, sha256 equal |
| `gitlfs+https://raw.githubusercontent.com/cBioPortal/datahub/<commit>/…` (MSK-IMPACT 2017) | 3 | the Git-LFS pointer at commit `026a269c` names the sha256 and size of the local file, all 3. `panel341.txt` (2 kB) fetched again through the LFS interface, sha256 equal. The address `media.githubusercontent.com` answers 404 for `data_mutations.txt`: the datahub uses its own LFS store, named in its `.lfsconfig` |
| `https://static-content.springer.com/esm/art%3A10.1038%2Fs41586-022-04785-z/MediaObjects/41586_2022_4785_MOESM<n>_ESM.xlsx` | 3 | the addresses are those of the article page; HEAD 200, same size. `MOESM11` fetched again, sha256 equal |
| `raw.githubusercontent.com` at a pinned commit (`bicklab/mtp` 9530bb5; `sirselim/illumina450k_filtering` eac4781; `zhou-lab/InfiniumAnnotationData` 175566c) | 3 | git blob sha1 of the local file equal to the one GitHub lists; HEAD 200, same size |
| gist raw address with the blob identifier `542332f2…` (Tomasetti table) | 1 | the identifier in the address is the git blob sha1 of the local file; fetched again, sha256 equal (`fbcd0cc0…`, as registered in E24 and E30) |
| `https://ftp.ebi.ac.uk/pub/databases/gencode/Gencode_human/release_29/gencode.v29.basic.annotation.gtf.gz` | 1 | HEAD 200, same size |
| `https://storage.googleapis.com/public-download-files/hgnc/tsv/tsv/hgnc_complete_set.txt` | 1 | md5 and size in the bucket listing equal the local file. **Moving file**, see below |

Counted by strength: 30 rows are checked by a checksum given by the server
or by a second download (ENCODE 16, datahub 3, GitHub and gist 4, HGNC 1,
six of the files fetched again); 301 rows by HTTP status and size only. A
size is not a checksum: for those 301 rows the proof of identity will be
the sha256 computed by `fetch.py` after download. The checksums that the
scripts of `sim/` register (14 full sha256, 27 prefixes) all agree with the
manifest.

## 3. Files whose origin is not recorded

**Among the 331 rows: none.** Every row has an address that answered and
agreed in size or checksum on 22 November 2026.

What is not recorded, or not stable, and matters for a later reader:

- **Date and address of each original download.** The repository records
  neither. The addresses above are reconstructions that agree with the
  bytes held; they are not a log of what was typed.
- **`rna/hgnc_complete_set.txt`** (G4k). The address serves the current
  release (object updated 13 November 2026, same md5 as the file held). At
  the next HGNC release it will serve another file and `fetch.py` will
  report a mismatch. No dated archive copy with this md5 was found in the
  bucket (monthly archive listed up to 2026-10-06). Since HGNC is CC0,
  this one file could be redistributed.
- **`setd2/EPIC.hg38.manifest.tsv.gz`**: the script names "the Zhou
  laboratory, InfiniumAnnotationV1", not an address. The GitHub repository
  (now `InfiniumAnnotationData`) holds a file with the same git blob; whether
  the original download came from GitHub or from the laboratory's server is
  not recorded.
- **`crossreactive/48639-non-specific-probes-Illumina450k.csv`**: a
  third-party copy, said so in `protocol/PREREG-E29-switchable-loci.md`
  ("the original address at the authors' hospital no longer serves it").
- **`tomasetti/tomasetti-vogelstein-table-s1.tsv`**: an unofficial
  transcription; the official supplement was not fetched and not compared.
- **cBioPortal datahub**: the three addresses are pinned to the commit of
  20 November 2026. They resolve as long as the LFS store keeps the
  objects; `fetch.py` refuses a pointer that names another object.
- **Read by G4d, not held in the cache**: the two CSV files of the Hugging
  Face dataset `openaging/human_methylation_bench_ver1_train` at revision
  `86aeb0f5`. They are comment lines of the manifest (`#absent|…`), not
  rows. The server announces 959,303,390 bytes and the sha256
  `e505b8c9…acaf9ec69` for the main file, which is the checksum printed in
  `results/methylation_bimodality_log.txt`. For the metadata file only a
  git blob identifier is announced; its sha256 is not known.

Files of the cache that are not data and must not be taken for it:

- `nhanes/COT_E.xpt`, `nhanes/COT_F.xpt`, `nhanes/pool/COT_E.xpt`,
  `nhanes/pool/COT_F.xpt`, `nhanes/dnam/L18_B.xpt`, `nhanes/pool/L18_B.xpt`:
  1,245 bytes each, the address of the pattern answers 404. They are
  failed downloads (the real files are `COTNAL_E`, `COTNAL_F`, `L40_B`).
  No script reads them.
- `comut/msk_impact_2017.tar.gz` (263 bytes): an "Access Denied" answer.
- `comut/msk_impact_2017/lfs_url.txt` and `lfs.json`: a signed storage
  address with temporary credentials, expired since 21 November. **Do not
  publish these two files.** The manifest uses the pointer address instead.

## 4. How the list was made

"Read by a script" was established by running, not by reading names in the
code. `sim/`, `data/`, `results/`, `cellmodel/`, `program/` and `protocol/`
were copied into `_trace/repo/` (the repository itself was not written to;
the logs rewritten by these runs are in the copy and are not results). Each
script that takes data was started there on one core with an audit hook
that records every file opened under the cache (`_trace/trace_run.py`,
`_trace/run_all.sh`), with `ELENCHUS_ZERO_FIX=1` for the scripts of E14 to
E27, and stopped after 150 seconds. 14 runs ended by themselves; 21 were
cut. For the cut runs:

- the loader functions not reached were called directly under the same
  hook (`_trace/loaders.py`: `cell_leads_model.leads`,
  `cell_size_energy.new_leads`, `coupling_loop.blood_counts`,
  `coupling_loop.replicative`, and `pesticides_organic.add` on
  `exposure_work_income.load`), and the result given to the scripts whose
  logs show that part ran;
- the remaining reads were taken from the code (`_work/static_used.tsv`):
  the scripts of G4e to G4k and E29, which name their files in full;
  `cell_factors_model.py` (`dnmepi`, `MCQ_C`, `MCQ_D`, `MCQ_E`);
  `specificity.py` (`BPX`, `BPX_B`, `BPX_C`), which brings its count to 38
  files, the number its own log prints.

Directories given to the scripts. The logs do not record them; they were
inferred. E2, E3, E4: `nhanes/` (files dated 21 November 08:30 to 09:30,
before `nhanes/pool/` existed). E5 to E8: `nhanes/dnam/`. E9 and later:
`nhanes/pool/`, with `nhanes/dnam/` and `lit25/nh/` where a script takes
them. G4e to G4k, E29: the cache root, with `encode/` and `rna/`. The 114
file names held in two or three of these directories have the same bytes
in each, so the inference changes which copy a row points to, never a
checksum.

Scripts with a committed log that read no file of the cache are absent
from `used_by` (for instance `zero_fix_compare.py`, which reads logs, and
`lit_screen.py`, which uses another cache). `methylation_bimodality.py`
(G4d) reads files that are not in the cache.

## 5. Files of the cache that no script reads (not in the manifest)

`clones/fabre/MOESM4, 6, 7, 8, 9, 10, 12, 13, 14.xlsx`;
`clones/robertson/MOESM3.xlsx`; `clones/mtp/README.md`;
`edc/GSE261739_DIOXIN_Matrix_processed.txt.gz` and
`edc/GSE261739_series_matrix.txt.gz`;
`setd2/GSE198673_signal_intensities.txt.gz`; `tomasetti/gist_lmmx.json`;
`comut/msk_impact_2017/LICENSE`, `Readme.txt`, `meta_study.txt`, `lfs*`;
`nhanes/PFAS_H.xpt`, `nhanes/UPP_D.xpt`, `nhanes/UPP_E.xpt` and their copies
in `nhanes/pool/`; `nhanes/pool/FSQ_*.xpt` and `HIQ_*.xpt` (read from
`nhanes/` only); `nhanes/pool/L40_B.XPT`, `L40_C.XPT`, `LAB18.XPT` (copies
in capitals of files read under their lower-case name); the six failed
downloads named above; all of `lit25/gh/` (four cloned code repositories)
and `lit25/pmc/` (twelve article files). Full list: `_work/not_read.txt`.
