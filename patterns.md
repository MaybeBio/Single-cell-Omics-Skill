# Patterns — Reusable Analysis Recipes

## Per-sample QC then merge

- **When**: multi-sample / multi-donor.

- **How**: compute QC metrics and MAD flags per sample; subset each; merge/split layers; never apply one global MAD threshold to a merged object.

- **Trade-off**: more bookkeeping, but avoids depth-driven cell loss.

## Keep raw counts immutable

- **When**: always.

- **How**: `layers["counts"]` (scanpy) / `counts` layer (Seurat) written once after loading; every normalization writes elsewhere.

- **Trade-off**: memory ×2–3, but enables scVI, DESeq2, re-analysis.

## Multi-resolution clustering + marker dotplot

- **When**: annotation without a trusted reference.

- **How**: Leiden at 0.1/0.4–0.6/1.0+; dotplot of canonical markers per resolution; pick the level that separates marker-defined types; subcluster mixed groups.

- **Trade-off**: manual, but the only reliable route for novel tissues.

## Reference-first annotation

- **When**: immune/PBMC/brain or an atlas exists.

- **How**: CellTypist/SingleR/Azimuth → compare with marker dotplot → keep labels only where methods agree; flag disagreements.

- **Trade-off**: fast and reproducible, but ontology-bound.

## Asymmetric label transfer

- **When**: new batch must inherit labels/embedding.

- **How**: build PCA+neighbors+UMAP on annotated reference; `ingest`/`MapQuery`; check that query cell types exist in reference.

- **Trade-off**: preserves reference structure; fails for unseen types.

## Pseudobulk condition DE

- **When**: treatment/genotype comparisons.

- **How**: sum counts per `sample × cell type`; filter groups (<10 cells); DESeq2 with `~ condition + donor`; FDR + log2FC.

- **Trade-off**: loses single-cell resolution; gains valid inference.

## Composition with a compositional model

- **When**: proportion shifts across conditions.

- **How**: scCODA (reference cell type) or propeller (log-ratio); never t-test percentages.

- **Trade-off**: model assumptions (reference type unchanged), but avoids compositional artifacts.

## Regulon activity per condition

- **When**: mechanistic hypotheses from TF activity.

- **How**: SCENIC per sample/condition; AUCell scores; compare regulon activity distributions.

- **Trade-off**: co-expression confounding; run per batch.

## L-R consensus CCC

- **When**: cell–cell communication hypotheses.

- **How**: filter expressed genes (≥10%); LIANA aggregate + CellPhoneDB; intersect top pairs; NicheNet for functional ligands with receiver DE.

- **Trade-off**: methods disagree; consensus + intersection is robust.

## Spot deconvolution

- **When**: Visium/Slide-seq.

- **How**: matched scRNA reference → cell2location (Bayesian) or RCTD (fast); validate proportions on synthetic spots.

- **Trade-off**: reference dependence; not per-cell truth.

## Sketch-then-project

- **When**: >1M cells, integration/clustering too slow.

- **How**: Seurat `SketchData(LeverageScore)` → analyse sketch → `ProjectData` back.

- **Trade-off**: resolution re-tuning needed on the sketch.

## Lazy/out-of-core IO

- **When**: data > RAM or remote.

- **How**: zarr + `read_lazy`, `AnnCollection.iterate_axis`, IncrementalPCA; materialize `obs/var` first.

- **Trade-off**: API coverage gaps; dask+sparse fragility.

## Two-ecosystem exchange

- **When**: Python preprocessing + R specialised method (or vice versa).

- **How**: h5ad ⇄ anndataR/zellkonverter; preserve raw counts + metadata; verify gene/cell order after round-trip.

- **Trade-off**: conversion friction; test early.
