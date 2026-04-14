# Log

## [2026-04-13] init | bootstrap repository

Initialized the repository with a raw/wiki split, agent instructions, index, log, and starter concept pages.

## [2026-04-13] ingest | first manual PDF batch

Manually reviewed and ingested 10 PDFs from `raw/ALS/` into `wiki/sources/` using matching basenames for the markdown files.

Added one integrated concept page covering cross-source themes from the batch.

Confirmed that the filename convention is generally:

- `FirstAuthor_Year_PMID_keywords.pdf`
- `FirstAuthor_Year_review_PMID_keywords.pdf`

Also recorded real-world exceptions observed in the corpus:

- preprint-style identifiers can appear instead of PMIDs
- some PDFs do not match the filename metadata and need explicit mismatch notes during ingest

## [2026-04-13] ingest | renamed mismatched files after PDF verification

Renamed raw PDFs and matching `wiki/sources/` markdown files when stored filenames did not reflect the actual paper content.

Examples corrected in the first batch included:

- `Abramzon ... c9orf72 ...` -> `Abramzon ... rfc1 ...`
- `Adams ... polygenic_progression_subtype ...` -> `Adams ... mci_dementia_polygenic_risk ...`
- `Agarwal ...` -> `Shefner_2020 ... als_diagnostic_criteria ...`
- `AgraAlmeidaQuadros ...` -> `Zhang_2019 ... part_tdp43_tauopathy_staging ...`
- `Ahn ... wes ...` -> `Ahn ... gsk3b_mouse_therapy ...`

## [2026-04-13] ingest | Robinson_2011 IGV (mismatch rename from AlAzzam_2024)

Ingested `AlAzzam_2024_39486415_als_tdp43_stmn2_ipsc_motor_neuron.pdf` from `raw/ALS/`.
Actual content was Robinson et al. 2011 "Integrative Genomics Viewer" (Nature Biotechnology, PMID 21221095).
Renamed and moved to `raw/Genomics/Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf`.
Created source page in `wiki/sources/`.

## [2026-04-13] query | ALS genetic causes and treatment

Saved a durable query answer under `wiki/queries/als-genetic-causes-and-treatment.md`.

The stored answer is explicitly scoped to the first 10 manually ingested papers and concludes that:

- `C9ORF72` repeat expansion is the strongest genetic cause represented in that batch
- treatment evidence in that batch is centered on `iPSC`-based drug discovery and targeted therapies under development
