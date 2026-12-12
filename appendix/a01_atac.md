# Appendix A1 — Chromatin Accessibility (scATAC-seq)

## When to use

10x Multiome ATAC, scATAC-seq, or paired RNA+ATAC. Different QC signals and normalization than RNA — do not reuse RNA thresholds.

## Decisions

- **QC**: fragments/cell (1k–100k), TSS enrichment >2, nucleosome signal <4, FRiP >0.15, blacklist fraction <0.05.
- **Doublets**: AMULET + scDblFinder (orthogonal).
- **Normalization**: TF-IDF → LSI; use components **2:30** (LSI-1 correlates with depth).
- **Peaks vs bins**: peaks for interpretable regions; bins for uniform coverage (SnapATAC2).
- **GRN**: chromVAR TF activity; FigR / SCENIC+ for RNA+ATAC regulons.
- Suite choice: ArchR (R, >1M cells, most features), Signac (R, Seurat-native), SnapATAC2 (Python/Rust, very large).

## Python template (SnapATAC2 / scanpy-style)

```python
import snapatac2 as snap

adata = snap.pp.import_data("fragments.tsv.gz", chrom_sizes=snap.genome.hg38,
                            sorted_by_barcode=False)
snap.metrics.tsse(adata, snap.genome.hg38)
snap.pp.filter_cells(adata, min_counts=1000)
snap.pp.add_tile_matrix(adata, bin_size=5000)
snap.pp.select_features(adata, n_features=250000)
snap.tl.spectral(adata)            # LSI-like embedding
snap.pp.knn(adata); snap.tl.leiden(adata)
```

## R template (Signac)

```r
library(Signac); library(Seurat)
counts <- Read10X_h5("atac_fragments.h5")
obj <- CreateSeuratObject(counts = counts, assay = "peaks")
obj <- RunTFIDF(obj)
obj <- FindTopFeatures(obj, min.cutoff = "q0")
obj <- RunSVD(obj)                 # LSI
obj <- FindNeighbors(obj, reduction = "lsi", dims = 2:30)
obj <- FindClusters(obj, algorithm = 4)
obj <- RunUMAP(obj, reduction = "lsi", dims = 2:30)
```

## Pitfalls & checks

- Using LSI-1 puts depth on the first axis — always drop it.
- RNA mito% is irrelevant to ATAC; use TSS enrichment/nucleosome signal.
- Peak sets differ between samples; merge/reduce peaks before integration.
- Fragment files are large: use tabix-indexed access, don't load raw fragments into RAM.

## API quick reference

Python: `snapatac2.pp.import_data`, `snap.metrics.tsse`, `snap.pp.add_tile_matrix`, `snap.tl.spectral`, `pycisTopic`, `chromVAR` (R).
R: `Read10X_h5`, `RunTFIDF`, `RunSVD`, `FindTopFeatures`, `ArchR::createArrowFiles`, `addReproduciblePeakSet`, `addMotifAnnotations`, `chromVAR`.

## Connects to

- m13 multimodal, m11 GRN, m02 QC.
