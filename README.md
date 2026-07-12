# topic04_team05
ATAC-ing Myeloid Cell Identity

Jordan, E., Karlein, J., Reisert, M., Schreiber, J.

Topic 4.5: Gene Regulation of Immune Cells; Supervisor: Dr. Alexander Sasse

Bachelor Molecular Biotechnology - IPMB, Data Analysis Project - Summer Semester 2026

## Table of Contents

## Introduction
Although immune cells share the same genomic sequence within an organism, they differ strongly in morphology and function. In mice, as in humans, this diversity includes lymphoid and myeloid lineages with distinct cellular identities [1]. Despite the vital importance of a functional immune system for the organism, critical gaps remain in our understanding of the differentiation cascade from hematopoietic stem cells into mature immune cells. Traditionally, cellular identities have been characterized by analyzing the transcriptome via RNA sequencing. However, transcriptomics alone captures only the output of cellular decision-making and misses the upstream regulatory mechanisms. With the development of ATAC-sequencing, it has become possible to investigate the epigenome by genome-wide profiling of open chromatin regions [2]. A major milestone was achieved by Yoshida et al. who systemically paired ATAC-seq with RNA-seq data across 86 immune cell populations from mice [3]. Using the mouse immune-cell regulatory atlas by Yoshida et al., we integrated chromatin accessibility, transcription factor (TF) activity, and gene expression to better understand the regulatory basis of myeloid differentiation and possible discover edges and nodes of a gene regulatory network, driving myeloid differentiation.

## Methods


## Results

### PC-based clustering captures consistent cell lineages
Our goal of identifying OCRs and genes involved in myeloid differentiation relies on the central assumption that myeloid cells — and, more broadly, related immune cell types — occupy similar regions in OCR accessibility and gene-expression space. To test this assumption, we first performed unsupervised clustering of cell types and qualitatively compared the resulting clusters with known biological lineages.

As an initial dimensionality-reduction approach, we used principal component analysis (PCA) on OCR accessibility and gene-expression profiles. Across KMeans clustering with different initializations, UMAP visualizations, and hierarchical agglomerative clustering with different distance metrics and linkage methods, the resulting cell-type clusters were remarkably stable. Most cell types initially assigned to the myeloid group clustered together, and both OCR accessibility and gene-expression analyses recovered a largely coherent myeloid cluster separated from most other immune cell types.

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

This supports the central assumption that myeloid-associated OCR and gene-expression patterns capture biologically meaningful lineage structure. At the same time, differences between OCR-based and gene-expression-based clustering, such as the positioning of stem/progenitor-like and dendritic-cell-associated populations, suggest that chromatin accessibility and transcriptional state capture related but non-identical aspects of cell identity.

### Variable enhancers dominate myeloid-specific OCRs over promoters
#### Analysis of OCRs Driving Myeloid Cell Differentiation

In this part of the analysis, we aimed to determine which type of OCRs drive the differentiation into myeloid cells. 

#### 1. Signal Variability of Promoters and Enhancers

We defined **Promoters** as OCRs located within a distance of $< 1\text{ kb}$ to the closest gene, while **Enhancers** represent distal regulatory elements which exceed a distance of  $ 1\text{ kb}$ to the next gene. 

To quantify accessibility variability across the cell types, we used the **Gini Coefficient** (following the approach of *Yoshida et al.* [3]). The Gini coefficient is a highly effective metric for this analysis because it measures the inequality of a distribution better than standard deviation:

<p align="center">
  <img src="data/figures/Gini_Density_Plot_Enhancer_Promotors_Poster_final.png" alt="Cool plot I wanna talk about" width="700">
</p>

As shown in this density plot (which reads like a histogram), the average Gini coefficient in **Enhancer OCRs** is significantly higher compared to **Promoter OCRs** ($0.465 \text{ vs. } 0.302, \ p < 0.0001$). This indicates that enhancer OCRs are highly variable and play a more critical role in cell-type-specific regulation compared to promoters.

#### 2. Myeloid-Specific OCR Enrichment

To link this variability directly to lineage commitment, we performed a PC-based cell clustering to identify genes uniquely expressed in the myeloid cell cluster by using a [mean-based approach](#myeloid-specific_gene_identification).

Using these myeloid-specific genes, we identified the specific OCRs that correlate significantly with them via **Spearman rank correlation** within a genomic distance window of $< 100\text{ kb}$. These elements were classified as myeloid-specific OCRs.

<p align="center">
  <img src="data/figures/Fraction_of_myeloid_specific_OCRs_Promotors_vs_Enhancers_recreation_ReadMe.png" alt="Cool plot I wanna talk about" width="700">
</p>

As visualized in the bar graph, the vast majority of these myeloid-specific OCRs are distal enhancers:
* **Distal Enhancers:** 98.5%
* **Promoters:** 1.5%

To ensure that this finding was not an artifact of the fact that enhancers are generally overrepresented in the entire global OCR background set, we performed a **Chi-squared ($\chi^2$) test**. The test proved that this massive enrichment in the myeloid cluster is highly significant ($p < 0.0001$), even when compensating for the background distribution. 

Ultimately, this analysis proves that myeloid differentiation is primarily driven by the selective opening of distal enhancers rather than changes at proximal promoters.


### Cell-type-derived gene clusters reflect lineage-specfic functions

Previous results have confirmed that cell types can be clustered based on their gene expression. We therefore assumed that clustering is also possible the other way around. By grouping genes based on their cell-type specific expression, we aimed to determine a myeloid-specific gene set.

We tried different methods to perform cell-type-derived gene clustering, including clustering all genes based on their expression profile across cell types, clustering the top 100 most variable genes based on all cell types, and clustering genes based on cell-type-derived principal components. However, these methods did not result in good clustering. The clusters contained highly different numbers of genes. Bigger clusters did not show enrichment for specific biological functions at all, whereas small clusters were only enriched in genes related with protein biosynthesis.

Therefore, we decided to only use the top 10 percentile of most variable genes based on the gini coefficient. Subsequently, we aggregated the cell types into cell groups which had been determined by gene-derived cell clustering. The aggregation was performed by calculating the mean gene expression within cell groups and z-transform the expression per gene. Next, we performed k-means clustering and determined the optimal number of clusters by using the silhouette score. We visualized the mean gene expression across cell groups in the different centroids for k=10 and k=11 because this cluster amounts showed promising results. 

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

The enrichment of biological functions relates to phagosome maturation, lysosomal degradation, and innate immune effector functions. Therefore, we concluded that the gene set is characteristic for myeloid cells and used it for downstream analysis.

### Myeloid-specfic OCR accessibility drives Alox5ap expression

To connect myeloid-enriched OCRs with potential target genes and infer candidate regulatory relationships, we combined correlation-based filtering with Elastic Net regression. Elastic Net coefficients were used to estimate how strongly individual OCRs contributed to the prediction of gene expression. To qualitatively evaluate selected OCR–gene relationships, we visualized candidate loci using genomic track plots.

<details>
<summary><strong>Details on our choice of Elastic Net</strong></summary>

We decided to use Elastic Net for because of its two main advantages over ordinary least squares (OLS) regression. Firstly, OLS tends to be fairly unstable within it's asignment of coefficients, especially for correlated input variables. E.g. if two OCRs are heavily correlated and also correlated with gene expression, this "effect" could be split between them or one could be positive by a factor of two, the other negative with a factor of one. Secondly, OLS has no mechanism which enforced a selection of important features, often leading to $R^2$ values of 100% because we often had more OCRs (input variables) than cell types (samples to predict), therefore the pseudo-inverse could (almost perfectly) predict gene expression, which is biologically highly implausible. OLS was therefore solely used as a statistical upper estimate of the explainatory possibilities of linear regression models in general.

The loss function of Elastic Net adds two additional regularization terms: Ridge and Lasso. Ideally, Ridge regularization spreads out the influence of correlated variables, leading to more stable coefficients with more evenly distributed signal. Meanhwile, Lasso regularization enforces a feature selection, eleviating the problem of perfect $R^2$ scores partly. Since the strength of these regularizations and their magnitude relative to each other are hyperparameters, we tested for ideal parameters beforehand.

That being said, our utilization of these techniques still lead to unrealisitcially high $R^2$ values of 100% especially when limiting our sammples to be predicted to only the myeloid cells. We also still had the problem, that especially negative coefficients still largely showed positive correlations, which are probably still artefacts from correlated OCRs.

</details>

As a preselection criterion we trained Elastic Net Models on all cells, only myeloid cells and only non-myeloid cells and looked at the genes whose gene-OCR pairs had the biggest difference between myeloid coefficient and non-myeloid coffiecinet, suggesting that the corresponding OCR is more important for myeloid gene expression than non-myeloid gene expression.
<p align="center">
  <img src="data/figures/Alox5ap_short.png" alt="genomic track plot for Alox5Ap" width="700">
</p>
The Alox5ap locus provides an example of a candidate OCR–gene relationship recovered by our filtering strategy. Several OCRs near Alox5ap showed increased accessibility in myeloid cell types, particularly in granulocytes, macrophages, monocytes, and dendritic-cell-associated populations. This accessibility pattern broadly matched the scaled Alox5ap RNA-expression profile, supporting a potential regulatory link between myeloid-accessible OCRs and Alox5ap expression.

Alox5ap encodes a key component of the leukotriene synthesis pathway and is therefore functionally connected to myeloid inflammatory responses. This locus illustrates how myeloid-specific chromatin accessibility, OCR–gene regression coefficients, and gene-expression patterns can be integrated to identify candidate regulatory relationships. However, comparable OCR–RNA agreement was not observed across all candidate loci, indicating that Alox5ap represents a particularly clear example rather than a generalizable pattern across the full candidate set.

Thus, robust identification of gene regulatory network edges and nodes will require further refinement of both the initial candidate selection and the downstream OCR–gene filtering strategy.
<details>
<summary><strong>Genomic track plot of Alox5ap for all cell types</strong></summary>

<p align="center">
  <img src="data/figures/Alox5Ap_complete.png" alt="genomic track plot for Alox5Ap with all cell types" width="700">
</p>

</details>

### Myeloid-associated TF motifs link to immune functions

Using the previously determined cell-line specific OCRs we were able to filter for TF, which are the most significantly enriched in myleoid-specific OCRs. These TFs can then be used to discover OCR-clusters, which are linked to myleoid specific TFs. The "Gene Ontology" database can then be used to determine effects of the TF 

## Key Highlights & Findings

* **Lineage-Consistent Clustering:** Successfully generated gene- and OCR-based cell clusterings using Principal Component Analysis (PCA) that align with established cell lineages.
* **Myeloid-Specific Genes:** Identified a distinct set of myeloid-specific genes uniquely expressed within the targeted cell groups.
* **Regulatory Element Mapping:** Linked these cell-type-specific genes to their corresponding regulatory OCRs using correlation and regression analyses, confirming lineage-specific regulation.
* **Genomic Validation:** Verified regulatory interactions visually via genomic track plots for key myeloid-specific genes.
* **Transcription Factor (TF) Profiling:** Identified unique TF-binding motifs within the myeloid-specific OCRs that correlate significantly with innate immune functions.

## Future Directions

* **Non-Linear Modeling:** Implement machine learning approaches, such as **Random Forests**, to uncover complex, non-linear regulatory relationships.
* **Network Refinement:** Integrate TF motif data with cell-type-specific TF expression profiles to construct and refine gene regulatory networks in myeloid cells.


## References

[1] Weiskopf et al. (2016). Myeloid Cell Origins, Differentiation, and Clinical Implications. Microbiology Spectrum, 4(5), 1-17.

[2] Buenrostro et al. (2013). Transposition of native chromatin for fast and sensitive epigenomic profiling of open chromatin, DNA-binding proteins and nucleosome position. Nature Methods, 10(12), 1213–1218.

[3] Yoshida et al. (2019). The cis-Regulatory Atlas of the Mouse Immune System. Cell, 176(4), 897-912.

[4] Feinberg et al. (2007). The Kruppel‐like factor KLF4 is a critical regulator of monocyte differentiation. EMBO J, 26(18), 4138-4148.