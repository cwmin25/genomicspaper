# gprofiler2 -- an R package for gene list functional enrichment analysis and namespace conversion toolset g:Profiler

## Source Metadata

- PDF path: `raw/ALS/Kolberg_2020_39039249_gprofiler2_r_package_functional_enrichment_gene_ontology.pdf`
- PDF link: [Kolberg_2020_39039249_gprofiler2_r_package_functional_enrichment_gene_ontology.pdf](../../raw/ALS/Kolberg_2020_39039249_gprofiler2_r_package_functional_enrichment_gene_ontology.pdf)
- Filename convention check: matches the standard non-review pattern.
- Content check: MISMATCH DETECTED. Original filename was `CarrascoZanini_2024_39039249_als_proteomics_single_cell_scrna_motor_neuron.pdf`. The actual paper is by Kolberg L, Raudvere U, Kuzmin I, Vilo J, and Peterson H (2020), published in F1000Research. It is a software tool article describing the gprofiler2 R package for functional enrichment analysis, NOT about ALS proteomics or single-cell RNA-seq. PDF renamed to match actual content.

## Full PDF

- [Open local PDF](../../raw/ALS/Kolberg_2020_39039249_gprofiler2_r_package_functional_enrichment_gene_ontology.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

g:Profiler (https://biit.cs.ut.ee/gprofiler) is a widely used gene list functional profiling and namespace conversion toolset that has been contributing to reproducible biological data analysis already since 2007. Here we introduce the accompanying R package, gprofiler2, developed to facilitate programmatic access to g:Profiler computations and databases via REST API. The gprofiler2 package provides an easy-to-use functionality that enables researchers to incorporate functional enrichment analysis into automated analysis pipelines written in R. The package also implements interactive visualisation methods to help to interpret the enrichment results and to illustrate them for publications. In addition, gprofiler2 gives access to the versatile gene/protein identifier conversion functionality in g:Profiler enabling to map between hundreds of different identifier types or orthologous species. The gprofiler2 package is freely available at the CRAN repository.

## Methods

- Software tool article describing the gprofiler2 R package
- gprofiler2 is a collection of wrapper functions in R that simplify sending POST requests to the g:Profiler REST API
- Four main API wrapper functions: gost (functional enrichment analysis via hypergeometric test), gconvert (identifier mapping), gorth (orthologous gene mapping), gsnpense (SNP rs-ID mapping)
- Annotation databases: Gene Ontology (GO), KEGG, Reactome, WikiPathways, miRTarBase, TRANSFAC, Human Protein Atlas, CORUM, Human Phenotype Ontology
- Visualization via ggplot2 and plotly packages (Manhattan plots, publication-quality figures)
- Supports ordered queries (similar to GSEA), multiple gene lists, and custom annotation sources
- Use case demonstrated with DESeq2 differential gene expression analysis on the airway dataset

## Key Points

- gprofiler2 provides programmatic R access to g:Profiler's functional enrichment analysis, supporting over 600 species and strains
- The package supports mixed identifier types (gene names, Ensembl IDs, SNP rs-IDs, chromosomal intervals) in a single query
- Interactive Manhattan plot visualization (via plotly) and publication-quality static plots (via ggplot2) are built-in
- Ordered query mode enables ranked enrichment analysis similar to GSEA
- The package integrates with external tools including RCAS, scMappR, Omnipath, GWENA, and Nextflow pipelines

## Relevance To Wiki

- General bioinformatics tool that can be applied to ALS gene list analyses (e.g., functional enrichment of differentially expressed genes from ALS transcriptomic/proteomic studies)
- Not directly an ALS study; filed here due to original mislabeling of the PDF

## Sources

- Raw PDF: `raw/ALS/Kolberg_2020_39039249_gprofiler2_r_package_functional_enrichment_gene_ontology.pdf`
