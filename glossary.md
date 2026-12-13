# Glossary

- **ADT** — Antibody-derived tag; protein counts in CITE-seq (m13).

- **Ambient RNA** — Free transcripts contaminating droplets; correct with SoupX/CellBender (m02).

- **AnnData** — Python annotated matrix: `X`, `obs`, `var`, `obsm`, `layers`, `uns` (m01, reference/anndata_io.md).

- **AnnCollection** — Lazy joint index over multiple AnnData without copying `X` (m15).

- **AUCell** — Per-cell activity score from gene-set rankings (m09, m11).

- **Augur** — Prioritizes cell types by perturbation responsiveness (AUC) (m09).

- **Azimuth** — Seurat reference-mapping framework/atlas (m06, m07).

- **Baysor** — Transcript-density cell segmentation for subcellular spatial data (m12).

- **BBKNN** — Batch-balanced kNN; graph-level integration (m07).

- **BPCells** — On-disk, compressed matrix backend for Seurat (m15).

- **Cell2location** — Bayesian spatial deconvolution (m12).

- **CellChat** — L-R communication method (m11).

- **CellTypist** — Logistic-regression cell-type annotation with pretrained atlases (m06).

- **CITE-seq** — RNA + antibody-derived tags measured in the same cells (m13).

- **CLR** — Centered log-ratio ADT normalization (m03, m13).

- **Clonotype** — Cells sharing a V(D)J rearrangement (m14).

- **scCODA** — Bayesian compositional analysis of cell-type proportions (m08).

- **CDR3** — Hypervariable receptor region used for clonotype definition (m14).

- **Dandelion** — SHM-aware BCR pipeline (m14).

- **Dask** — Chunked out-of-core arrays; lazy AnnData (m15).

- **DESeq2** — Negative-binomial bulk/de pseudobulk DE (m08).

- **DGE / DE** — Differential gene expression (m08).

- **DPT** — Diffusion pseudotime (m10).

- **dsb** — Denoised-and-scaled-by-background ADT normalization (m03, m13).

- **HVG** — Highly variable genes (m04).

- **Harmony** — Fast PCA-level batch integration (m07).

- **Ingest** — Asymmetric reference→query label/embedding transfer (m07).

- **KNN graph** — Cell neighborhood graph used for clustering/embedding (m05).

- **Leiden** — Graph community detection with resolution parameter (m05).

- **LIANA** — Consensus ligand–receptor framework (m11).

- **LSI** — Latent semantic indexing (TF-IDF + SVD) for ATAC (m04, a01).

- **MAD** — Median absolute deviation; robust QC thresholding (m02).

- **Moran's I** — Spatial autocorrelation for SVGs (m12).

- **MuData** — Multimodal container (`muon`) (m13).

- **NicheNet** — Ligand-activity inference from target regulatory potential (m11).

- **Normalization** — Depth correction (+log or residuals) (m03).

- **PAGA** — Coarse-grained cluster connectivity graph (m10).

- **Palantir** — Multi-fate trajectory inference (m10).

- **Pearson residuals** — Analytic variance-stabilized normalization (m03).

- **Pseudobulk** — Sum counts per sample × cell type before DE (m08).

- **Pseudotime** — Inferred ordering of cells along a process (m10).

- **SCENIC** — 3-step GRN: co-expression → motif → AUCell (m11).

- **scIB** — Integration benchmark (Bio 0.6 / Batch 0.4) (m07, a03).

- **scirpy** — AIRR analysis for scverse (m14).

- **scVI / scANVI** — Variational models for counts integration (scVI) and semi-supervised label transfer (scANVI), via scvi-tools (m07).

- **scvi-tools** — Library of probabilistic single-cell models (scVI, scANVI, totalVI, MultiVI, PeakVI, DestVI, CellAssign, SOLO, scArches); workflow = `setup_anndata` → model → `train` (reference/scvi_api.md).

- **Seurat** — R single-cell framework; v5+ uses layers (m01, reference/seurat_api.md).

- **Sketching** — Leverage-score subsampling for large data (m15).

- **SoupX** — Ambient RNA estimation from empty droplets (m02).

- **Spatial domain** — Spatially coherent tissue region (m12).

- **Squidpy** — Spatial statistics/graphs for AnnData (m12).

- **STAGATE / SpaGCN / BANKSY** — Spatial domain methods (m12).

- **SVG** — Spatially variable gene (m12).

- **TCRdist** — Distance metric over TCR CDRs; cutoff ~120 (m14).

- **TotalVI** — Joint RNA+ADT VAE; raw protein counts in `obsm` (m13).

- **MultiVI** — Joint RNA+ATAC model for paired or unpaired data (m13).

- **PeakVI** — ATAC-only variational model for binary accessibility (m13).

- **DestVI** — Spatial deconvolution model with an scRNA reference (m12).

- **CellAssign** — Marker-matrix probabilistic cell-type assignment (m06).

- **SOLO** — Doublet detection using a scVI-derived model (m02).

- **scArches** — Reference-mapping surgery (`load_query_data`) for scVI-family models (m07).

- **UMAP** — 2-D embedding for visualization only (m05).

- **WNN** — Weighted nearest neighbors for multimodal data (m13).

- **Zarr** — Chunked cloud-native store; preferred AnnData format (m01, m15).
