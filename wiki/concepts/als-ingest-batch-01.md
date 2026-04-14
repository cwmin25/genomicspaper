# ALS Ingest Batch 01

This page summarizes the first manually reviewed ingest batch from `raw/ALS/`.

The batch combined classical ALS genetics, repeat expansion studies, imaging, iPSC resources, therapeutic models, and a review of iPSC-enabled drug discovery. It also exposed an important curation issue: some PDF filenames follow the house pattern syntactically but do not match the actual paper content semantically.

## Cross-source themes

- Genotype-phenotype specificity remains central in ALS. [Abe_1996_8815157_progression_phenotype_fals_als_genetics.md](../sources/Abe_1996_8815157_progression_phenotype_fals_als_genetics.md) shows mutation-specific familial ALS patterns for SOD1 variants.
- Repeat expansions are gene- and cohort-specific rather than universally explanatory. [Abramycheva_2015_26254955_c9orf72_wes_repeat_expansion_als_genetics.md](../sources/Abramycheva_2015_26254955_c9orf72_wes_repeat_expansion_als_genetics.md) supports a measurable role for C9ORF72 expansion in a Russian ALS cohort, while [Abramzon_2021_34537679_rfc1_repeat_expansion_sporadic_als_genetics.md](../sources/Abramzon_2021_34537679_rfc1_repeat_expansion_sporadic_als_genetics.md) argues that homozygous RFC1 AAGGG expansion is not a common sporadic ALS cause.
- Disease modeling spans multiple layers. [Agosta_2017_28666709_als_c9orf72_motor_neuron_repeat_expansion_genetics.md](../sources/Agosta_2017_28666709_als_c9orf72_motor_neuron_repeat_expansion_genetics.md) captures in vivo imaging signatures of C9orf72 MND, [Ahmad_2022_36055117_kif5a_single_cell_ipsc_phenotype_als.md](../sources/Ahmad_2022_36055117_kif5a_single_cell_ipsc_phenotype_als.md) provides a patient-derived iPSC resource, and [Ahn_2014_24680562_als_sod1_gsk3b_mouse_therapy.md](../sources/Ahn_2014_24680562_als_sod1_gsk3b_mouse_therapy.md) reports a preclinical therapeutic experiment in SOD1 mice.
- iPSC work is increasingly linked to translational pipelines. [Adachi_2026_review_41213329_ipsc_als_ftd_als_genetics_neurodegeneration.md](../sources/Adachi_2026_review_41213329_ipsc_als_ftd_als_genetics_neurodegeneration.md) ties patient-derived models to drug screening and early clinical translation in ALS and ALS/FTD.

## Curation lesson

Several files in this batch initially did not match their filenames closely enough to trust filename metadata alone. Those filenames were corrected during curation:

- [Adams_2015_25916564_mci_dementia_polygenic_risk_ftld_als.md](../sources/Adams_2015_25916564_mci_dementia_polygenic_risk_ftld_als.md) for the dementia/MCI genetics paper.
- [Shefner_2020_33500476_als_diagnostic_criteria_motor_neuron_clinical.md](../sources/Shefner_2020_33500476_als_diagnostic_criteria_motor_neuron_clinical.md) for the ALS diagnostic criteria opinion paper.
- [Zhang_2019_38175301_part_tdp43_tauopathy_staging_hippocampus.md](../sources/Zhang_2019_38175301_part_tdp43_tauopathy_staging_hippocampus.md) for the tauopathy staging paper.

Future ingest should therefore verify each PDF first and then rename raw/source files when the stored filename is misleading.

## Related pages

- [overview.md](../overview.md)
- [llm-wiki-pattern.md](./llm-wiki-pattern.md)

## Sources

- [Abe_1996_8815157_progression_phenotype_fals_als_genetics.md](../sources/Abe_1996_8815157_progression_phenotype_fals_als_genetics.md)
- [Abramycheva_2015_26254955_c9orf72_wes_repeat_expansion_als_genetics.md](../sources/Abramycheva_2015_26254955_c9orf72_wes_repeat_expansion_als_genetics.md)
- [Abramzon_2021_34537679_rfc1_repeat_expansion_sporadic_als_genetics.md](../sources/Abramzon_2021_34537679_rfc1_repeat_expansion_sporadic_als_genetics.md)
- [Adachi_2026_review_41213329_ipsc_als_ftd_als_genetics_neurodegeneration.md](../sources/Adachi_2026_review_41213329_ipsc_als_ftd_als_genetics_neurodegeneration.md)
- [Adams_2015_25916564_mci_dementia_polygenic_risk_ftld_als.md](../sources/Adams_2015_25916564_mci_dementia_polygenic_risk_ftld_als.md)
- [Shefner_2020_33500476_als_diagnostic_criteria_motor_neuron_clinical.md](../sources/Shefner_2020_33500476_als_diagnostic_criteria_motor_neuron_clinical.md)
- [Agosta_2017_28666709_als_c9orf72_motor_neuron_repeat_expansion_genetics.md](../sources/Agosta_2017_28666709_als_c9orf72_motor_neuron_repeat_expansion_genetics.md)
- [Zhang_2019_38175301_part_tdp43_tauopathy_staging_hippocampus.md](../sources/Zhang_2019_38175301_part_tdp43_tauopathy_staging_hippocampus.md)
- [Ahmad_2022_36055117_kif5a_single_cell_ipsc_phenotype_als.md](../sources/Ahmad_2022_36055117_kif5a_single_cell_ipsc_phenotype_als.md)
- [Ahn_2014_24680562_als_sod1_gsk3b_mouse_therapy.md](../sources/Ahn_2014_24680562_als_sod1_gsk3b_mouse_therapy.md)
