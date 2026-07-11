# topic04_team05
ATAC-ing Myeloid Cell Identity
Jordan, E., Karlein, J., Reisert, M., Schreiber, J.
Topic 4.5: Gene Regulation of Immune Cells; Supervisor: Dr. Alexander Sasse
Bachelor Molecular Biotechnology - IPMB, Data Analysis Project - Summer Semester 2026

## Table of Contents

## Introduction
Although immune cells share the same genomic sequence within an organism, they differ strongly in morphology and function. In mice, as in humans, this diversity includes lymphoid and myeloid lineages with distinct cellular identities [1]. These identities are shaped by gene expression, which is controlled by upstream regulatory mechanisms. To investigate these mechanisms,ATAC-seq enables genome-wide profiling of open chromatin regions (OCRs) [2]. Using the mouse immune-cell regulatory atlas by Yoshida et al. [3], we integrated chromatin accessibility, transcription factor (TF) activity, and gene expression to better understand the regulatory basis of myeloid differentiation and possible discover edges and nodes of a gene regulatory network, driving myeloid differentiation.

## Methods


## Results

### PC-based clustering captures consistent cell lineages
Our goal of identifying OCRs and Genes important in myeloid differentiation hinges on a central hypothesis: That myeloid cells - or more broadly all immune cell types are close by to other related cells in OCR and gene expression space. To test this hypothesis we conducted unsupervised clustering of our cell types and later on labelled them to qualitatively compare the clusters to actual biological lineages and evaluate the plausibility of our central hypothesis. As a form of dimensionality reduction, we used principle component analysis (PCA) and only clustered according to OCRs/genes with the highest variance. Across k-Means Clustering with different starting seeds, UMAPs and hierarchical, agglomerative clustering with different distance metrics and linkage methods, the clusters remained remarkeably stable, with most cells initially assigned to us as "myeloid" clustering together. Also noteable, within both OCR accesibility analysis and gene expression analysis myeloid cells formed similar clusters, largely seperated from all other cell types.

<p align="center">
  <img src="data/figures/both_cell_clustering_heatmaps.png" alt="Heatmaps for OCR and gene-expression based cell clustering">
</p>

<details>
<summary><strong>Show entire heatmap</strong></summary>

<p align="center">
  <img src="data/figures/corr-average_OCR_heatmap.svg" alt="OCR-based cell clustering" width="48%">
  <img src="data/figures/corr-average_gene_heatmap.svg" alt="Gene-expression based cell clustering" width="48%">
</p>

</details>

The same pipepline was applied to cluster cells based on their gene expression profile.

### Variable enhancers dominate myeloid-specific OCRs over promoters
#### Analysis of OCRs Driving Myeloid Cell Differentiation

In this part of the analysis, we aimed to determine which type of OCRs drive the differentiation into myeloid cells. 

### 1. Signal Variability of Promoters and Enhancers

We defined **Promoters** as OCRs located within a distance of $< 1\text{ kb}$ to their closest gene, while **Enhancers** represent distal regulatory elements. 

To quantify accessibility variability across the cell types, we used the **Gini Coefficient** (following the approach by *Yoshida et al.* [3]). The Gini coefficient is a highly effective metric for this analysis because it measures the inequality of a distribution better than standard deviation:

<p align="center">
  <img src="data/figures/Gini_Density_Plot_Enhancer_Promotors_Poster_final.png" alt="Cool plot I wanna talk about" width="700">
</p>

As shown in this density plot (which reads like a histogram), the average Gini coefficient is significantly higher in **Enhancer OCRs** compared to **Promoter OCRs** ($0.465 \text{ vs. } 0.302, \ p < 0.0001$). This indicates that enhancer OCRs are highly variable and play a more critical role in cell-type-specific regulation compared to promoters.

### 2. Myeloid-Specific OCR Enrichment

To link this variability directly to lineage commitment, we performed a PC-based cell clustering to identify genes uniquely expressed in the myeloid cell cluster by using a [mean-based approach](#myeloid-specific_gene_identification).

Using these myeloid-specific genes, we identified the specific OCRs that correlate significantly with them via **Spearman rank correlation** within a genomic distance window of $< 100\text{ kb}$. These elements were classified as myeloid-specific OCRs.

<p align="center">
  <img src="data/figures/Fraction_of_myeloid_specific_OCRs_Promotors_vs_Enhancers_recreation_ReadMe.png" alt="Cool plot I wanna talk about" width="700">
</p>

As visualized in the bar graph, the vast majority of these myeloid-specific OCRs are distal enhancers:
* **Distal Enhancers:** 98.5%
* **Promoters:** 1.5%

To ensure this finding was not an artifact of the fact that enhancers are generally overrepresented in the entire global OCR background set, we performed a **Chi-squared ($\chi^2$) test**. The test proved that this massive enrichment in the myeloid cluster is highly significant ($p < 0.0001$), even when compensating for the background distribution. 

Ultimately, this analysis proves that myeloid differentiation is primarily driven by the selective opening of distal enhancers rather than changes at proximal promoters.


### Cell-type-derived gene clusters reflect lineage-specfic functions

Previous results have confirmed that cell types can be clustered based on their gene expression. We therefore assumed that clustering is also possible the other way around. By grouping genes based on their cell-type specific expression, we aimed to determine a myeloid-specific gene set.

We tried different methods to perform cell-type-derived gene clustering, including clustering all genes based on their expression profile across cell types, clustering the top 100 most variable genes based on all cell types, and clustering genes based on cell-type-derived principal components. However, these methods did not result in good clustering. The clusters contained highly different numbers of genes. Bigger clusters did not show enrichment for specific biological functions at all, whereas small clusters were only enriched in genes related with protein biosynthesis.

Therefore, we decided to only use the top 10 percentile of most variable genes based on the gini coefficient. Subsequently, we aggregated the cell types into cell groups which had been determined by gene-derived cell clustering. The aggregation was performed by calculating the mean gene expression across cell groups and z-transform the expression per gene. Next, we performed k-means clustering and determined the optimal number of clusters by using the silhouette score. We visualized the mean gene expression across cell groups in the different centroids for k=10 and k=11 because this cluster amounts showed promising results. 

<p align="center">
  <img src="data/figures/2.2 gene expression across clusters.png" alt="Gene expression across clusters" width="700">
</p>

To validate the gene clustering, we used gene ontology enrichment and determined the biological function of the different clusters. For k=11, the enriched GO terms matched the cell groups with the highest gene expression for this centroid. Only cluster 5, which was related to dendritic and epithelial cells, and cluster 4, related to mature T-cells, did not show significant enrichment in GO terms. The cluster related to monocytes and macrophages is enriched in lysosomal pathways and the cluster of granulocytes exhibits genes associated with granules.

<p align="center">
  <img src="data/figures/2.2 GO enrichment across clusters original.png" alt="GO enrichment across clusters" width="700">
</p>

<a id="myeloid-specific_gene_identification"></a>
Our second approach to identify meyloid-specific genes was to calculate the mean gene expression of myeloid cells and the other cell types after z-transformation. The 250 genes with the highest difference in mean between both groups were analysed by gene ontology enrichment. 

<p align="center">
  <img src="data/figures/2.2 GO enrichment of top 250 myeloid genes.png" alt="GO enrichment across clusters" width="700">
</p>

The enrichment of biological functions related to phagosome maturation, lysosomal degradation, and innate immune effector functions. Therefore, we concluded that the gene set is characteristic for myeloid cells and used it for downstream analysis.

### Myeloid-specfic OCR accessibility drives Alox5ap expression

### Myeloid-associated TF motifs link to immune functions

Using the previously determined cell-line specific OCRs we were able to filter for TF, which are the most significantly enriched in myleoid-specific OCRs. These TFs can then be used to discover OCR-clusters, which are linked to myleoid specific TFs. The "Gene Ontology" database can then be used to determine effects of the TF 

## 🚀 Key Highlights & Findings

* **Lineage-Consistent Clustering:** Successfully generated gene- and OCR-based cell clusterings using Principal Component Analysis (PCA) that align with established cell lineages.
* **Myeloid-Specific Genes:** Identified a distinct set of myeloid-specific genes uniquely expressed within the targeted cell groups.
* **Regulatory Element Mapping:** Linked these cell-type-specific genes to their corresponding regulatory OCRs using correlation and regression analyses, confirming lineage-specific regulation.
* **Genomic Validation:** Verified regulatory interactions visually via genomic track plots for key myeloid-specific genes.
* **Transcription Factor (TF) Profiling:** Identified unique TF-binding motifs within the myeloid-specific OCRs that correlate significantly with innate immune functions.

## 🔮 Future Directions

* **Non-Linear Modeling:** Implement machine learning approaches, such as **Random Forests**, to uncover complex, non-linear regulatory relationships.
* **Network Refinement:** Integrate TF motif data with cell-type-specific TF expression profiles to construct and refine gene regulatory networks in myeloid cells.


## References
[1] Weiskopf et al. (2016). Myeloid Cell Origins, Differentiation, and Clinical Implications. Microbiology Spectrum, 4(5), 1-17.

[2] Buenrostro et al. (2013). Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position. Nature Methods, 10(12), 1213–1218.

[3] Yoshida et al. (2019). The cis-Regulatory Atlas of the Mouse Immune System. Cell, 176(4), 897-912.

[4] Feinberg et al. (2007). The Kruppel‐like factor KLF4 is a critical regulator of monocyte differentiation. EMBO J, 26(18), 4138-4148.