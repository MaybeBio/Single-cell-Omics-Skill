# Appendix A4 — Tool Catalog (from six community lists)

Full texts live in `manuals/`; use them for exhaustive lists, citations, and alternatives. This page is the navigable map: where to look, and what is best-in-class per stage.

## Catalog index

| Catalog | File (in `manuals/`) | Best for |
|---|---|---|
| awesome-single-cell (seandavi) | `seandavi_awesome-single-cell_README.md` | cross-cutting catalog: software by task, tutorials, databases, atlases |
| scRNA-seq notes (mdozmorov) | `scRNA-seq/mdozmorov_scRNA-seq_notes_README.md` | exhaustive scRNA-seq tool + paper list by pipeline stage |
| scRNAseq analysis notes (crazyhottommy) | `scRNA-seq/crazyhottommy_scRNAseq-analysis-notes_README.md` | practical recipes, pitfalls, commentary |
| scATAC-seq notes (mdozmorov) | `scATAC-seq/mdozmorov_scATAC-seq_notes_README.md` | ATAC preprocessing, imputation, multi-omics, data sets |
| scHi-C notes (mdozmorov) | `scHiC/mdozmorov_scHiC_notes_README.md` | normalization, clustering, compartments/loops/TADs, 3D |
| awesome spatial omics (crazyhottommy) | `spatial_omics/crazyhottommy_awesome_spatial_omics_README.md` | spatial methods, benchmarks, databases, tutorials |

## scRNA-seq: stage → tool

| Stage | Python | R | Notes |
|---|---|---|---|
| FASTQ→counts | kb-python, alevin-fry, STARsolo | Cell Ranger, scPipe | kb fastest; Cell Ranger standard |
| ambient RNA | CellBender | SoupX, DecontX | CellBender if GPU |
| doublets | Scrublet | scDblFinder, DoubletFinder | scDblFinder default |
| QC | `calculate_qc_metrics` | scater | per sample |
| normalization | scanpy, scran | scran, scater, sctransform | m03 |
| HVG | seurat_v3, cell_ranger, deviance | Seurat vst, M3Drop | m04 |
| integration | scVI, Harmony, BBKNN | Harmony, Seurat anchors | m07 |
| clustering | Leiden (igraph) | Leiden/Louvain | m05 |
| annotation | CellTypist, scArches | SingleR, scPred | m06 |
| DE | PyDESeq2 (pseudobulk) | DESeq2, edgeR, muscat | m08 |
| trajectory | scVelo, Palantir, CellRank | Monocle3, Slingshot | m10 |
| CCC | LIANA, CellPhoneDB, NicheNet | CellChat, NATMI | m11 |
| GRN | pySCENIC, celloracle | SCENIC, GENIE3 | m11 |
| CNV | infercnvpy, Numbat | inferCNV, HoneyBADGER | tumor use |
| deep generative | scVI, scANVI, totalVI, MultiVI, PeakVI (scvi-tools) | — | m07/m13/m15; API: `reference/scvi_api.md` |
| large data | rapids-singlecell, dask/zarr | BPCells, sketching | m15 |

## scATAC-seq: task → tool

ArchR (default, R, >1M cells) · Signac (Seurat-native) · SnapATAC2 (Rust/Python, very large) · cisTopic (topic models) · chromVAR (TF activity) · FigR / SCENIC+ (RNA+ATAC GRN) · AMULET + scDblFinder (doublets) · scOpen (imputation). Preprocessing: TF-IDF + LSI, drop LSI-1.

## scHi-C: task → tool

BandNorm (normalization) · Higashi / Fast-Higashi (imputation, clustering) · scHiCluster (imputation+clustering) · scGHOST (subcompartments) · SnapHiC2 / scGSLoop (loops) · DeDoc2 (TAD-like domains) · hickit (diploid 3D) · SimpleDiff (differential contacts). Sparse modality: impute before clustering.

## Spatial: task → tool

Segmentation: Baysor, Cellpose. Domains: SpaGCN (histology-aware), STAGATE, BANKSY, PRECAST. SVG: Moran's I (`squidpy`), nnSVG, SpatialDE. Deconvolution: cell2location (best), RCTD (fast), Tangram (imputation). Neighbourhoods: `squidpy.gr.*`. Multi-section alignment: PASTE.

## How to use a catalog without drowning

1. Start from the stage table above; open the catalog only when you need alternatives.
2. In `seandavi`, search by task keyword (`doublet`, `trajectory`, `spatial`) — entries include paper links and language.
3. In `mdozmorov` notes, use the Table of Contents; entries are grouped by pipeline stage and benchmark.
4. Cross-check any candidate with `appendix/a03` benchmarks (scIB / pipeComp / scATAC-benchmarking) before adopting.

## Connects to

- m01–m15 (stage modules), `appendix/a01` (ATAC), `appendix/a03` (benchmarks).
