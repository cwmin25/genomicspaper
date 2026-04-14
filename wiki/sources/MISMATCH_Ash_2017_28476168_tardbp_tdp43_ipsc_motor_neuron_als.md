# gprofiler2 -- an R package for gene list functional enrichment analysis and namespace conversion toolset g:Profiler

## Source Metadata

- PDF path: `raw/ALS/MISMATCH_Ash_2017_28476168_tardbp_tdp43_ipsc_motor_neuron_als.pdf`
- PDF link: [MISMATCH_Ash_2017_28476168_tardbp_tdp43_ipsc_motor_neuron_als.pdf](../../raw/ALS/MISMATCH_Ash_2017_28476168_tardbp_tdp43_ipsc_motor_neuron_als.pdf)
- Filename convention check: DOES NOT match any expected pattern. Filename indicates Ash 2017 PMID 28476168 on TARDBP/TDP-43/iPSC/motor neuron/ALS, but the actual PDF is Kolberg et al. 2020 (F1000Research) describing gprofiler2, an R package for gene list functional enrichment analysis. This paper has NO relation to ALS, TDP-43, or motor neurons.
- Content check: CRITICAL MISMATCH. The PDF content (gprofiler2 software tool article) does not match the filename (Ash 2017 ALS paper) in any dimension -- wrong author, wrong year, wrong PMID, wrong topic. The PDF has been prefixed with `MISMATCH_` and requires replacement with the correct Ash 2017 paper.

## Full PDF

- [Open local PDF](../../raw/ALS/MISMATCH_Ash_2017_28476168_tardbp_tdp43_ipsc_motor_neuron_als.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

g:Profiler (https://biit.cs.ut.ee/gprofiler) is a widely used gene list functional profiling and namespace conversion toolset that has been contributing to reproducible biological data analysis already since 2007. Here we introduce the accompanying R package, gprofiler2, developed to facilitate programmatic access to g:Profiler computations and databases via REST API. The gprofiler2 package provides an easy-to-use functionality that enables researchers to incorporate functional enrichment analysis into automated analysis pipelines written in R. The package also implements interactive visualisation methods to help to interpret the enrichment results and to illustrate them for publications. In addition, gprofiler2 gives access to the versatile gene/protein identifier conversion functionality in g:Profiler enabling to map between hundreds of different identifier types or orthologous species. The gprofiler2 package is freely available at the CRAN repository.

## Methods

- This is a software tool article describing the gprofiler2 R package.
- The package provides four main API wrapper functions: gost (functional enrichment), gconvert (identifier mapping), gorth (orthologous gene mapping), and gsnpense (SNP annotation).
- Demonstrated with a use case of differential gene expression analysis using the DESeq2/airway Bioconductor workflow.
- Uses g:Profiler REST API for all computations; annotations drawn from Ensembl, Gene Ontology, KEGG, Reactome, WikiPathways, and other databases.

## Key Points

- This paper describes gprofiler2, an R package for programmatic access to g:Profiler functional enrichment analysis.
- The paper has NO relevance to ALS, TDP-43, motor neurons, or iPSC -- the filename is entirely incorrect.
- The actual Ash 2017 PMID 28476168 paper needs to be re-downloaded and placed in the ALS raw folder.

## Relevance To Wiki

- This paper has NO relevance to the ALS wiki. It is a bioinformatics software tool article that was incorrectly filed.
- ACTION REQUIRED: The correct PDF for Ash 2017 (PMID 28476168) on TARDBP/TDP-43 in iPSC motor neurons needs to be obtained and placed in the raw/ALS folder.

## Sources

- Raw PDF: `raw/ALS/MISMATCH_Ash_2017_28476168_tardbp_tdp43_ipsc_motor_neuron_als.pdf`
