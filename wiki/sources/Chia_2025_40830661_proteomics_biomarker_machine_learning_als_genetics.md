# A plasma proteomics-based candidate biomarker panel predictive of amyotrophic lateral sclerosis

## Source Metadata
- PDF path: `raw/ALS/Chia_2025_40830661_proteomics_biomarker_machine_learning_als_genetics.pdf`
- PDF link: [Chia_2025_40830661_proteomics_biomarker_machine_learning_als_genetics.pdf](../../raw/ALS/Chia_2025_40830661_proteomics_biomarker_machine_learning_als_genetics.pdf)
- Filename convention check: matches the standard non-review pattern.
- Content check: filename and PDF content match at a high level.

## Full PDF
![[../../raw/ALS/Chia_2025_40830661_proteomics_biomarker_machine_learning_als_genetics.pdf]]

## Abstract
Identifying a reliable biomarker for amyotrophic lateral sclerosis (ALS) is crucial for clinical practice. Here, in this cross-sectional study, we used the Olink Explore 3072 platform to investigate plasma proteomics as a biomarker tool for this neurodegenerative condition. Thirty-three proteins were differentially abundant in the plasma of patients with ALS (n = 183) versus controls (n = 309). We replicated our findings in an independent cohort (n = 48 patients with ALS and n = 75 controls). We then applied machine learning to create a model that diagnosed ALS with high accuracy (area under the curve, 98.3%). By analyzing plasma samples from individuals before ALS symptoms emerged, we estimated the age of clinical onset and showed that the disease process--impacting skeletal muscle, nerves and energy metabolism--occurs years before symptoms appear. Our research suggests that plasma proteins can be a biomarker for this fatal disease and offers molecular insights into its prodromal phase.

## Methods
- Cross-sectional study using Olink Explore 3072 platform measuring 2,886 plasma proteins
- Discovery Cohort: 183 ALS cases vs 172 healthy controls + 137 other neurological disease controls
- Replication Cohort: 48 ALS cases vs 42 healthy controls + 33 other neurological disease controls
- Differential expression analysis using generalized linear regression with FDR correction
- Random forest machine learning classifier with 20 features (17 proteins + sex, age at sample collection, blood collection tube type)
- Secondary feature selection retaining the most predictive features
- External Validation Set 1: 46 samples from NIH; External Validation Set 2: UK Biobank (13 ALS, 23,601 controls)
- Mendelian randomization and cis-protein QTL analyses to assess causal relationships
- Pathway analysis using clusterProfiler for GO and KEGG enrichment
- SHAP (Shapley additive explanations) for feature importance interpretation
- Presymptomatic analysis using UK Biobank samples collected before ALS diagnosis

## Key Points
- Identified 33 differentially abundant plasma proteins in ALS, with NEFL, ALDH3A1, and ART3 as top discriminators
- Random forest model achieved AUC of 98.3% (average across testing and validation sets) for ALS diagnosis using 20 features
- The model detects ALS-related protein changes up to 10 years before symptom onset, suggesting a prolonged prodromal phase
- Three main biological processes affected: muscle development/assembly, hormonal/homeostatic regulation, and cell signaling/neuronal transmission
- A web tool was created for clinical researchers to analyze their own proteomic data for ALS risk assessment

## Relevance To Wiki
- Establishes a plasma proteomics-based biomarker panel for ALS diagnosis and presymptomatic detection using machine learning, highly relevant to biomarker discovery efforts
- Provides evidence that ALS disease processes (muscle, nerve, metabolic changes) begin years before clinical onset, with implications for early intervention strategies

## Sources
- Raw PDF: `raw/ALS/Chia_2025_40830661_proteomics_biomarker_machine_learning_als_genetics.pdf`
