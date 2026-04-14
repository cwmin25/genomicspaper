# Unifying the analysis of high-throughput sequencing datasets: characterizing RNA-seq, 16S rRNA gene sequencing and selective growth experiments by compositional data analysis

## Source Metadata

- PDF path: `raw/Genomics/Fernandes_2014_24910773_aldex2_compositional_data_rnaseq_microbiome.pdf`
- PDF link: [Fernandes_2014_24910773_aldex2_compositional_data_rnaseq_microbiome.pdf](../../raw/Genomics/Fernandes_2014_24910773_aldex2_compositional_data_rnaseq_microbiome.pdf)
- Filename convention check: OK. Author (Fernandes), year (2014), PMID (24910773), and keywords (ALDEx2, compositional data, RNA-seq, microbiome) match the PDF content.
- Content check: PASS. Paper correctly identified as Fernandes et al. 2014, Microbiome, about ALDEx2 compositional data analysis.

## Full PDF

- [Open local PDF](../../raw/Genomics/Fernandes_2014_24910773_aldex2_compositional_data_rnaseq_microbiome.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

Background: Experimental designs that take advantage of high-throughput sequencing to generate datasets include RNA sequencing (RNA-seq), chromatin immunoprecipitation sequencing (ChIP-seq), sequencing of 16S rRNA gene fragments, metagenomic analysis and selective growth experiments. In each case the underlying data are similar and are composed of counts of sequencing reads mapped to a large number of features in each sample. Despite this underlying similarity, the data analysis methods used for these experimental designs are all different, and do not translate across experiments. Alternative methods have been developed in the physical and geological sciences that treat similar data as compositions. Compositional data analysis methods transform the data to relative abundances with the result that the analyses are more robust and reproducible. Results: Data from an in vitro selective growth experiment, an RNA-seq experiment and the Human Microbiome Project 16S rRNA gene abundance dataset were examined by ALDEx2, a compositional data analysis tool that uses Bayesian methods to infer technical and statistical error. The ALDEx2 approach is shown to be suitable for all three types of data: it correctly identifies both the direction and differential abundance of features in the differential growth experiment, it identifies a substantially similar set of differentially expressed genes in the RNA-seq dataset as the leading tools and it identifies as differential the taxa that distinguish the tongue dorsum and buccal mucosa in the Human Microbiome Project dataset. The design of ALDEx2 reduces the number of false positive identifications that result from datasets composed of many features in few samples. Conclusion: Statistical analysis of high-throughput sequencing datasets composed of per feature counts showed that the ALDEx2 R package is a simple and robust tool, which can be applied to RNA-seq, 16S rRNA gene sequencing and differential growth datasets, and by extension to other techniques that use a similar approach.

## Methods

- Compositional data analysis using the ALDEx2 R package, which applies centered log-ratio (clr) transformation and Dirichlet Monte Carlo sampling.
- Tested on three datasets: an in vitro selective growth experiment, an RNA-seq experiment, and the Human Microbiome Project 16S rRNA gene abundance data.
- Compared performance against established tools (DESeq, edgeR, baySeq, SAMseq) for differential abundance detection.

## Key Points

- ALDEx2 is a unified compositional data analysis tool applicable to RNA-seq, 16S rRNA, and selective growth experiments.
- The centered log-ratio (clr) transformation and Dirichlet Monte Carlo sampling reduce false positive identifications.
- ALDEx2 performs comparably to leading tools for RNA-seq while reducing false positives for compositional data.
- The tool addresses the fundamental problem that high-throughput sequencing data are compositional, not absolute counts.

## Relevance To Wiki

- Provides a unified bioinformatics framework (ALDEx2) for compositional data analysis across multiple high-throughput sequencing platforms.
- Relevant to genomics data analysis methodology and reducing false positives in differential abundance studies.

## Sources

- Raw PDF: `raw/Genomics/Fernandes_2014_24910773_aldex2_compositional_data_rnaseq_microbiome.pdf`
