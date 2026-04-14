# gprofiler2 -- an R package for gene list functional enrichment analysis and namespace conversion toolset g:Profiler

## Source Metadata

- PDF path: `raw/Genomics/Kolberg_2020_33564394_gprofiler2_enrichment_gene_ontology_r_package.pdf`
- PDF link: [Kolberg_2020_33564394_gprofiler2_enrichment_gene_ontology_r_package.pdf](../../raw/Genomics/Kolberg_2020_33564394_gprofiler2_enrichment_gene_ontology_r_package.pdf)
- Filename convention check: OK. Author (Kolberg), year (2020), PMID (33564394), and keywords (gprofiler2, enrichment, gene ontology, R package) match the PDF content.
- Content check: PASS. Paper correctly identified as Kolberg et al. 2020, F1000Research, describing the gprofiler2 R package.

## Full PDF

- [Open local PDF](../../raw/Genomics/Kolberg_2020_33564394_gprofiler2_enrichment_gene_ontology_r_package.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

g:Profiler (https://biit.cs.ut.ee/gprofiler) is a widely used gene list functional profiling and namespace conversion toolset that has been contributing to reproducible biological data analysis already since 2007. Here we introduce the accompanying R package, gprofiler2, developed to facilitate programmatic access to g:Profiler computations and databases via REST API. The gprofiler2 package provides an easy-to-use functionality that enables researchers to incorporate functional enrichment analysis into automated analysis pipelines written in R. The package also implements interactive visualisation methods to help to interpret the enrichment results and to illustrate them for publications. In addition, gprofiler2 gives access to the versatile gene/protein identifier conversion functionality in g:Profiler enabling to map between hundreds of different identifier types or orthologous species. The gprofiler2 package is freely available at the CRAN repository.

## Methods

- This is a software tool article describing the gprofiler2 R package.
- The package provides four main API wrapper functions: gost (functional enrichment), gconvert (identifier mapping), gorth (orthologous gene mapping), and gsnpense (SNP annotation).
- Demonstrated with a use case of differential gene expression analysis using the DESeq2/airway Bioconductor workflow.
- Uses g:Profiler REST API for all computations; annotations drawn from Ensembl, Gene Ontology, KEGG, Reactome, WikiPathways, and other databases.

## Key Points

- gprofiler2 is an R package for programmatic access to g:Profiler functional enrichment analysis.
- Provides four main functions: gost (enrichment), gconvert (ID mapping), gorth (orthology), gsnpense (SNP annotation).
- Supports interactive visualization of enrichment results for publication-quality figures.
- Freely available at CRAN with regular updates synced to Ensembl releases.

## Relevance To Wiki

- Useful bioinformatics tool for gene list functional enrichment analysis in genomics workflows.
- Relevant to pathway analysis and gene ontology annotation in genomics research.

## Sources

- Raw PDF: `raw/Genomics/Kolberg_2020_33564394_gprofiler2_enrichment_gene_ontology_r_package.pdf`
