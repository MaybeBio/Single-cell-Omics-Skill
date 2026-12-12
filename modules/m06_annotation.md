# Module 06 — Cell-Type Annotation

## When to use

After clustering. Label clusters with marker genes, automated reference classifiers, or reference mapping — then validate agreement.

## Decisions

- Run **at least two independent approaches**: (a) marker dotplot/manual, (b) automated (CellTypist / SingleR / Azimuth), and compare. Agreement = confidence; disagreement = investigate.
- **CellTypist** (immune/general atlases) for Python; **SingleR** (Bioconductor) or **Azimuth** (Seurat) for R.
- **scArches / reference mapping** when a matched scVI/Azimuth reference exists — gives labels + uncertainty.
- Never annotate at one resolution only; coarse lineages first, then sub-types.
- Markers must be checked **within the dataset** (dotplot), not assumed from literature.
- Remove doublet-like clusters and low-quality clusters before naming.

## Python template (scanpy + CellTypist)

```python
import scanpy as sc
import celltypist
from celltypist import models

# 1) data-driven markers
sc.tl.rank_genes_groups(adata, "leiden_0.6", method="wilcoxon")
sc.pl.rank_genes_groups_dotplot(adata, n_genes=3, standard_scale="var")

# 2) curated marker panel
markers = {"T": ["CD3D","CD3E"], "B": ["MS4A1","CD79A"],
           "NK": ["GNLY","NKG7"], "Mono": ["LYZ","CD14"],
           "DC": ["FCER1A","CST3"], "Plasma": ["MZB1","JCHAIN"]}
sc.pl.dotplot(adata, markers, groupby="leiden_0.6", standard_scale="var")

# 3) automated annotation
models.download_models(model="Immune_All_Low.pkl")
pred = celltypist.annotate(adata, model="Immune_All_Low.pkl", majority_voting=True)
adata.obs["celltypist"] = pred.predicted_labels["majority_voting"]
```

## R template (Seurat + SingleR)

```r
markers <- list(T = c("CD3D","CD3E"), B = c("MS4A1","CD79A"),
                NK = c("GNLY","NKG7"), Mono = c("LYZ","CD14"))
DotPlot(obj, features = markers, group.by = "seurat_clusters") + RotatedAxis()

all.markers <- FindAllMarkers(obj, only.pos = TRUE, min.pct = 0.25,
                              logfc.threshold = 0.25)
top <- all.markers %>% group_by(cluster) %>% slice_max(avg_log2FC, n = 5)

library(SingleR); library(celldex)
ref <- HumanPrimaryCellAtlasData()
pred <- SingleR(test = GetAssayData(obj, layer = "data"),
                ref = ref, labels = ref$label.main)
obj$singler <- pred$labels

# Azimuth (reference-based; needs Azimuth + reference)
# obj <- RunAzimuth(obj, reference = "pbmcref")
```

## Data experience / pitfalls

- Automated models fail on tissues/ontologies they never saw: always inspect `conf_score`/`pruned.labels`.
- CellTypist `majority_voting=True` smooths labels within over-clusters — good for naming, bad for detecting rare states.
- Marker genes can be ambient: check co-expression with canonical markers and `pct` expressing.
- "Unknown"/"Low-quality" clusters should be reported, not force-labelled.
- Annotation labels belong in `obs["cell_type"]` (categorical), never overwrite `leiden`.

## Acceptance checks

- [ ] At least one marker dotplot supports each label.
- [ ] ≥2 annotation methods compared; disagreements listed.
- [ ] Automated confidence scores inspected; low-confidence clusters flagged.
- [ ] Doublet/low-quality clusters removed or labelled.
- [ ] Final `cell_type` column is categorical and covers all cells.

## API quick reference

Python: `sc.tl.rank_genes_groups`, `sc.get.rank_genes_groups_df`, `sc.pl.dotplot`, `sc.pl.rank_genes_groups_dotplot`, `celltypist.annotate`, `sc.tl.ingest`.
R: `FindAllMarkers`, `FindMarkers`, `DotPlot`, `VlnPlot`, `SingleR`, `RunAzimuth`, `RenameIdents`, `Idents<-`.

## Connects to

- m05 clustering, m07 integration (reference mapping), m08 DE.
