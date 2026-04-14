# gprofiler2 -- an R package for gene list functional enrichment analysis and namespace conversion toolset g:Profiler

## Source Metadata

- PDF path: `raw/ALS/CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf`
- PDF link: [CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf](../../raw/ALS/CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf)
- Filename convention check: MAJOR MISMATCH. Actual paper is by Kolberg L, Raudvere U, Kuzmin I, Vilo J, and Peterson H (2020), published in F1000Research 9(ELIXIR):709. Not by Carrasco-Zanini. Not published in 2024. PMID 39039249 does not correspond to this paper. This is NOT an ALS paper; it is a bioinformatics software tool article about the gprofiler2 R package for gene list functional enrichment analysis. Should be renamed to `Kolberg_2020_NA_gprofiler2_enrichment_gene_ontology_R_package.pdf` and moved to `raw/Genomics/`.
- Content check: FAILED. Filename indicates ALS proteomics/single-cell study by Carrasco-Zanini (2024), but actual content is a bioinformatics tool paper about the gprofiler2 R package by Kolberg et al. (2020).

## Full PDF

- [Open local PDF](../../raw/ALS/CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

g:Profiler (https://biit.cs.ut.ee/gprofiler) is a widely used gene list functional profiling and namespace conversion toolset that has been contributing to reproducible biological data analysis already since 2007. Here we introduce the accompanying R package, gprofiler2, developed to facilitate programmatic access to g:Profiler computations and databases via REST API. The gprofiler2 package provides an easy-to-use functionality that enables researchers to incorporate functional enrichment analysis into automated analysis pipelines written in R. The package also implements interactive visualisation methods to help to interpret the enrichment results and to illustrate them for publications. In addition, gprofiler2 gives access to the versatile gene/protein identifier conversion functionality in g:Profiler enabling to map between hundreds of different identifier types or orthologous species. The gprofiler2 package is freely available at the CRAN repository.

## Methods

- gprofiler2 is a collection of R wrapper functions that send POST requests to the g:Profiler REST API using the RCurl package.
- Four main API wrapper functions: `gost` (functional enrichment analysis via hypergeometric test), `gconvert` (identifier mapping), `gorth` (orthologous gene mapping), `gsnpense` (SNP rs-ID mapping).
- Annotation databases include Gene Ontology (GO), KEGG, Reactome, WikiPathways, miRTarBase, TRANSFAC, Human Protein Atlas, CORUM, and Human Phenotype Ontology.
- Visualization uses ggplot2 and plotly packages for Manhattan plots and enrichment result displays.
- Demonstrated use case: differential gene expression analysis with DESeq2 followed by functional enrichment with gprofiler2.

## Key Points

- gprofiler2 provides programmatic R access to the g:Profiler web-based functional enrichment analysis platform, supporting over 600 species.
- The `gost` function performs over-representation analysis using hypergeometric tests, accepting mixed identifier types (gene IDs, SNP rs-IDs, chromosomal intervals).
- Supports ordered queries (similar to GSEA), allowing ranking of genes by biological measures such as p-value or fold change.
- Interactive Manhattan plot visualization via `gostplot` function enables publication-quality figures with customizable enrichment term highlighting.
- Results can be sent back to the g:Profiler web interface via short-links for interactive exploration.

## Relevance To Wiki

- NOT relevant to ALS wiki. This is a general bioinformatics tool paper with no ALS-specific content.
- Should be moved to `raw/Genomics/` with corrected filename `Kolberg_2020_NA_gprofiler2_enrichment_gene_ontology_R_package.pdf`.

## Sources

- Raw PDF: `raw/ALS/CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf`
