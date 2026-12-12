# Appendix A3 — Atlases, Benchmarks & Troubleshooting

## Atlases & references

| Need | Resource |
|---|---|
| Immune cell types | CellTypist `Immune_All_Low/High` |
| Cross-tissue human | Tabula Sapiens; Human Cell Atlas |
| Cross-study census | CZ CELLxGENE Census (via `cellxgene-census`) |
| Brain | Allen Brain Cell Atlas |
| Reference mapping | Azimuth references (Seurat); scArches models |

## Benchmarks (choose before adopting a method)

| Task | Benchmark |
|---|---|
| Integration | scIB (Bio 0.6 / Batch 0.4), scib-metrics |
| Preprocessing | pipeComp |
| DE | Squair 2021 / Crowell 2020 (pseudobulk wins) |
| ATAC | scATAC-benchmarking |

## Troubleshooting map

| Symptom | Likely cause | Fix |
|---|---|---|
| Clusters track donor | No integration / over-integration | m07; check batch entropy |
| All clusters express one gene set | Ambient RNA | CellBender/SoupX (m02) |
| Tiny "doublet" clusters | Doublets not removed | scDblFinder/Scrublet (m02) |
| PCA dominated by PC1 | Depth/chemistry | regress or normalize correctly (m03/04) |
| DE p-values ~1e-300 | Pseudoreplication | pseudobulk (m08) |
| Annotation all "Unknown" | Ontology mismatch | marker-based + manual (m06) |
| Trajectory disconnected | Graph components | re-check neighbors/root (m10) |
| CCC only housekeeping L-R | Expressed filter missing | filter ≥10% cells (m11) |
| OOM on >1M cells | In-memory workflow | zarr/dask/BPCells/sketch (m15) |
| Seurat DE error after merge | Layers not joined | `JoinLayers()` (m01/m07) |
| ADT clusters donor-driven | No ADT batch correction | Harmony on ADT PCA (m13) |

## Data-hygiene rules

- Record versions (scanpy/anndata/Seurat, reference DBs) in `uns`/`misc`.
- Keep raw counts immutable; every transform is a new layer.
- Fixed seeds for Leiden/UMAP/DE.
- One notebook per stage, outputs saved to disk (`.h5ad`/`.rds`), not only in memory.

## Connects to

- All modules; m15 ecosystem choice.
