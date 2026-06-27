# topic04_team05
## Quality Control
## Signal Variability across CREs
## Cell Type Clustering
Driven by the assumption that OCR accessibility should be similar across closely related cell-types, we performed clustering of our cell types based on their specific ATAC-seq readouts. 
As a form of dimensionality reduction we utilized principle component analysis (PCA). Qualitative visual inspection showed that preselection of only the 90% quantile of OCR variance yieled clusters more congruent with cellular lineage families.
<p align="center">
  <img src="data/figures/1.3_PCA_Scatterplot_no_variance_threshold.png" alt="Scatterplot of Cell Types clustered along PC1- and PC2-axes before tresholding" width="700">
</p>
<p align="center">
  <img src="data/figures/1.3_PCA_Scatterplot_with_variance_threshold.png" alt="Scatterplot of Cell Types clustered along PC1- and PC2-axes after thresholding" width="700">
</p>

K-means clustering is already able to construct clusters, distinguishing myeloid cells, stem and progenitor cells, B-cells, and T-cells with fairly high accuracy. 
<p align="center">
  <img src="data/figures/1.3_PCA_Scatterplot_k-Means.png" alt="Scatterplot of Cell Types clustered along PC1- and PC2-axes after thresholding with k-Means clustering shown. Separate figures for all cells and only myeloid cells" width="700">
</p>
With the exception of plasmacytoid dendric cells (DC.pDC.Sp), multipotent progenitors of the myeloid line (MPP3.48+.BM) and short-term hematopoietic stem cells (STHSC.150-.BM) all cells we initially included in our category of "Myeloid Cells" are part of a single cluster with no other cells present. 

Hierarchical clustering allows for a more fine-grained clustering approach and visualization of the multidimensional PC-space. After extensive comparison of linkage methods, distance metrics and number of clusters via silhouette-score analysis and qualitative comparison with k-Means clustering, correlation distance with average linkage was chosen to generate the shown clusters. It should be noted, that clustering remained fairly similar across different metrics and linkage methods, especially with low cluster numbers. 
<p align="center">
  <img src="data/figures/1.3_Heatmap_with_cell_clusters.png" alt="Heatmap of Cell Types clustered acording to PCs 1 through 15. Average linkage with correlation distance as its metric was chosen to generate 12 clusters." width="700">
</p>

Remarkably, most of the clusters correspond to meaningful biologically distinct groups of cells. With the exception of pericytes (IAP.SLN) all differentiated myeloid cells are sorted into three subclusters, corresponding to dendritic cells (DCs), granulocytes (GNs), and macrophages (MFs) and monocytes (Mos). 

## CRE Classification
## Constistency between Modalitites
## Gene Expression Patterns
## CRE–Gene Association via Correlation
## CRE–Gene Association via Regression
### Upper estimate using Ordinary Linear Regression
<!--  -->