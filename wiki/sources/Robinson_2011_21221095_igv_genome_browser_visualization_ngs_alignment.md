# Integrative Genomics Viewer

## Source Metadata

- PDF path: `raw/Genomics/Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf`
- PDF link: [Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf](../../raw/Genomics/Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf)
- Filename convention check: matches the standard non-review pattern.
- Content check: **original filename was `AlAzzam_2024_39486415_als_tdp43_stmn2_ipsc_motor_neuron.pdf` in `raw/ALS/` — completely mismatched.** Renamed to reflect actual content (Robinson et al., 2011, IGV) and moved to `raw/Genomics/`.

## Full PDF

- [Open local PDF](../../raw/Genomics/Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf)
- Local-only: raw PDFs are excluded from the public Git repo and GitHub Pages.

## Abstract

Rapid improvements in sequencing and array-based platforms are resulting in a flood of diverse genome-wide data, including data from exome and whole-genome sequencing, epigenetic surveys, expression profiling of coding and noncoding RNAs, single nucleotide polymorphism (SNP) and copy number profiling, and functional assays. Analysis of these large, diverse data sets holds the promise of a more comprehensive understanding of the genome and its relation to human disease. Experienced and knowledgeable human review is an essential component of this process, complementing computational approaches. This calls for efficient and intuitive visualization tools able to scale to very large data sets and to flexibly integrate multiple data types, including clinical data. However, the sheer volume and scope of data pose a significant challenge to the development of such tools. To address this challenge, we have developed the Integrative Genomics Viewer (IGV), a lightweight visualization tool that enables intuitive real-time exploration of diverse, large-scale genomic data sets on standard desktop computers. It supports flexible integration of a wide range of genomic data types including aligned sequence reads, mutations, copy number, RNA interference screens, expression, methylation and genomic annotations. The IGV makes use of efficient, multi-resolution file formats to enable real-time exploration of arbitrarily large data sets over all resolution scales, while consuming minimal resources on the client computer. Data sets can be loaded from local or remote sources, including cloud-based resources, enabling investigators to view their own genomic data sets alongside publicly available data from, for example, The Cancer Genome Atlas, 1000 Genomes, and ENCODE projects. In addition, IGV allows collaborators to load and share data locally or remotely over the internet. IGV supports concurrent visualization of diverse data types across hundreds, and up to thousands, of samples and correlation of these integrated data sets with clinical and phenotypic variables.

## Methods

- This is a correspondence (letter) in Nature Biotechnology, not a primary research article with a formal Methods section.
- The authors describe the design and architecture of the IGV software tool, including its scalable rendering engine, multi-resolution file format support, and client-side data integration model.
- Key technical features highlighted: coverage plots, aligned read visualization, copy number heatmaps, sample-level metadata annotations, real-time pan/zoom (similar to Google Maps), and support for NGS data (BAM), ChIP-Seq, RNA-Seq, SNP arrays, and expression arrays.
- The tool is demonstrated using TCGA glioblastoma data (202 samples with copy number, expression, and mutation data) and paired tumor/normal sequencing data.

## Key Points

- Introduces IGV as a lightweight, desktop-based genome browser for diverse large-scale genomic data.
- Supports NGS alignments, copy number, expression, methylation, mutations, and clinical annotations in a single integrated view.
- Enables visual inspection for variant validation, structural rearrangement detection, and cross-sample comparison.
- Open source, freely available from the Broad Institute.

## Relevance To Wiki

- Foundational bioinformatics tool used widely in genomics research and clinical variant interpretation.
- Directly relevant to variant visualization workflows in ALS, ASD, Dementia, and Genomics projects.

## Sources

- Raw PDF: `raw/Genomics/Robinson_2011_21221095_igv_genome_browser_visualization_ngs_alignment.pdf`
