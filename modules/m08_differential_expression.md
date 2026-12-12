# Module 08 — Differential Expression & Composition

## When to use

Comparing conditions, genotypes, or cell types. The unit of analysis decides validity: **pseudobulk per sample** for condition effects, per-cell tests only for cell-type identity questions.

## Decisions

- **Condition comparison** → pseudobulk counts per `sample × cell type`, then DESeq2/edgeR/limma-voom. Per-cell tests cause pseudoreplication and inflated significance.
- **Cell-type markers** → per-cell tests are acceptable (Wilcoxon), because cells within one donor are the natural unit for "is this gene higher in this type".
- **Composition** → scCODA (Python) / `speckle`/`propeller` (R); proportions are compositional, don't use t-tests on percentages.
- **Design**: include covariates (`~ condition + donor`); for cell-type-specific effects use `~ condition * cell_type` and contrasts.
- Minimum **≥3 biological replicates per condition**; below that report descriptively.
- Multiple testing: BH-FDR; report effect size (`log2FC`) and `pct.1/pct.2`, not just p.

## Python template (scanpy + decoupler + PyDESeq2)

```python
import scanpy as sc, decoupler as dc
from pydeseq2.dds import DeseqDataSet
from pydeseq2.dft import DeseqStats

# per-cell markers (cell identity)
sc.tl.rank_genes_groups(adata, "cell_type", method="wilcoxon")
sc.get.rank_genes_groups_df(adata, group="CD4 T").head()

# pseudobulk for condition effects
pb = dc.pp.pseudobulk(adata, sample_col="sample", groups_col="cell_type",
                      layer="counts", mode="sum")
pb = pb[:, pb.var["n_cells"] > 10].copy()          # drop sparse cell types

dds = DeseqDataSet(counts=pb.X, metadata=pb.obs,
                   design="~condition + donor")
dds.deseq2()
stat = DeseqStats(dds, contrast=["condition", "stim", "ctrl"])
stat.summary()
res = stat.results_df.sort_values("padj")

# composition (scCODA)
import sccoda.util.cell_composition_data as ccd
import sccoda.model as model
```

## R template (Seurat + DESeq2)

```r
# per-cell markers
all.markers <- FindAllMarkers(obj, only.pos = TRUE, min.pct = 0.25,
                              logfc.threshold = 0.25)
top5 <- all.markers %>% group_by(cluster) %>% slice_max(avg_log2FC, n = 5)

# pseudobulk: one profile per sample x cell type
pseudo <- AggregateExpression(obj, assays = "RNA", return.seurat = TRUE,
                              group.by = c("condition", "donor_id", "cell_type"))
# then keep one cell type and run DESeq2 on the pseudobulk object
library(DESeq2)
de <- FindMarkers(pseudo, ident.1 = "stim", ident.2 = "ctrl",
                  group.by = "condition", test.use = "DESeq2")
```

## Data experience / pitfalls

- `FindMarkers` default `test.use="wilcox"` treats cells as replicates — fine for identity, wrong for condition.
- Pseudobulk with <10 cells per sample × type is noise; filter or merge.
- Batch and condition confounded (each donor one condition) ⇒ no valid condition test; report this.
- Compositional data: percentages sum to 1; one population rising forces others down. Use scCODA/speckle.
- Seurat `FindMarkers` on split layers may error; `JoinLayers` first.
- Report `avg_log2FC` sign conventions: Seurat = group1 vs group2; scanpy = group vs rest.

## Acceptance checks

- [ ] Unit of analysis stated (cell vs sample) and matches the question.
- [ ] ≥3 replicates per condition, or limitation documented.
- [ ] Design formula includes donor/covariates; confounders checked.
- [ ] FDR-controlled results with effect sizes; top genes visualized (VlnPlot/dotplot).
- [ ] Composition analyzed with a compositional method, not % t-tests.

## Parameter reference (source-level)

### `sc.tl.rank_genes_groups` (Scanpy 1.13 signature)

`rank_genes_groups(adata, groupby, *, mask=None, use_raw=None, groups='all', reference='rest', n_genes=None, rankby_abs=False, pts=False, method='t-test', corr_method='benjamini-hochberg', tie_correct=False, use=None, mean_in_log_space=True, out=False, key_added=None, layer=None, mask_var=None, copy=False, **kwds)`

| Param | Default | Effect / guidance |
|---|---|---|
| `groupby` | — | obs column defining groups |
| `groups` | `'all'` | subset of groups to test |
| `reference` | `'rest'` | one-vs-rest; set a group name for one-vs-one |
| `method` | `'t-test'` | use `"wilcoxon"` for robust marker ranking; `"logreg"` for classification |
| `corr_method` | `'benjamini-hochberg'` | FDR; `"bonferroni"` stricter |
| `n_genes` | `None` | limit stored genes |
| `pts` | `False` | adds `pct_nz_group` / `pct_nz_reference` |
| `layer` | `None` | test on a layer (e.g. `"counts"` after pseudobulk) |
| `use_raw` | `None` | legacy; explicit `layers["lognorm"]` is clearer |
| `rankby_abs` | `False` | rank by absolute score |
| `tie_correct` | `False` | variance correction for ties |

Note: default `method` is `t-test`; the book's recommended marker test is `wilcoxon`. For condition DE do **not** use this function on per-cell data.

### `sc.get.rank_genes_groups_df`

`get.rank_genes_groups_df(adata, group, *, key='rank_genes_groups', pval_cutoff=None, log2fc_min=None, log2fc_max=None, gene_symbols=None)`
Returns columns `names, scores, logfoldchanges, pvals, pvals_adj` (plus `pct_nz_*` when `pts=True`).

### `sc.pp.pseudobulk` (decoupler)

`pseudobulk(adata, sample_col, groups_col=None, layer='counts', mode='sum', min_cells=10, min_counts=1000, ...)`

| Param | Default | Guidance |
|---|---|---|
| `sample_col` | — | biological replicate column |
| `groups_col` | `None` | cell-type column; sum within each combination |
| `layer` | `'counts'` | raw counts, never normalized |
| `mode` | `'sum'` | `"sum"` for counts; `"mean"` only for descriptive |
| `min_cells` | `10` | drop sample×type profiles below this |
| `min_counts` | `1000` | drop low-depth profiles |

### `FindMarkers` (Seurat v6, default method)

`FindMarkers(object, slot='data', cells.1=NULL, cells.2=NULL, features=NULL, logfc.threshold=0.1, test.use='wilcox', min.pct=0.01, min.diff.pct=-Inf, verbose=TRUE, only.pos=FALSE, max.cells.per.ident=Inf, random.seed=1, latent.vars=NULL, min.cells.feature=3, min.cells.group=3, fc.results=NULL, densify=FALSE, ...)`

| Param | Default | Effect / guidance |
|---|---|---|
| `slot` | `'data'` | data layer; use `"counts"` with `test.use="DESeq2"` |
| `ident.1` / `ident.2` | — | groups; `ident.2=NULL` → vs rest |
| `test.use` | `'wilcox'` | `"wilcox"`, `"t"`, `"negbinom"`, `"poisson"`, `"LR"`, `"MAST"`, `"DESeq2"` |
| `logfc.threshold` | `0.1` | pre-filter; raise to 0.25 for markers |
| `min.pct` | `0.01` | expression prevalence filter; markers 0.1–0.25 |
| `min.diff.pct` | `-Inf` | minimum difference in detected fraction |
| `only.pos` | `FALSE` | markers only (up-regulated) |
| `max.cells.per.ident` | `Inf` | downsample large groups (speed) |
| `latent.vars` | `NULL` | covariates for `negbinom`/`MAST`/`LR` |
| `min.cells.feature` / `min.cells.group` | `3` / `3` | gene/group detection minimums |
| `pseudocount.use` | `1` | (Assay method) log-FC pseudocount |
| `base` | `2` | log base for fold changes |

### `FindAllMarkers`

Same core parameters plus `group.by = NULL` (metadata column) and `node = NULL` (cluster tree node); default `only.pos = FALSE`, so set `only.pos = TRUE` for markers.

### `AggregateExpression` (Seurat pseudobulk)

`AggregateExpression(object, assays=NULL, features=NULL, return.seurat=FALSE, group.by='ident', add.ident=NULL, normalization.method='LogNormalize', scale.factor=10000, margin=1, verbose=TRUE, ...)`

| Param | Default | Guidance |
|---|---|---|
| `assays` | `NULL` (all) | restrict to `"RNA"` for DE |
| `group.by` | `'ident'` | use `c(condition, sample, cell_type)` |
| `return.seurat` | `FALSE` | `TRUE` makes a pseudobulk Seurat object |
| `normalization.method` | `'LogNormalize'` | pseudobulk DE reads `counts` layer, so normalization is cosmetic |
| `margin` | `1` | aggregate over cells (rows) |

### PyDESeq2 (`DeseqDataSet` / `DeseqStats`)

| Arg | Guidance |
|---|---|
| `counts` | samples × genes integer matrix (transpose AnnData if needed) |
| `metadata` | DataFrame with `condition`, `donor`, covariates |
| `design` | formula string, e.g. `"~condition + donor"` or `"~condition * cell_type"` |
| `refit_cooks` | `True` by default; keep |
| `DeseqStats(dds, contrast=[factor, test, ref])` | explicit contrast; `summary()` then `results_df` |

### Thresholds

- Markers: `|log2FC| ≥ 0.25–0.5`, `pct.1 ≥ 0.1–0.25`, FDR < 0.05.
- Condition DE: FDR < 0.05, `|log2FC| ≥ 0.5–1` (effect size first).
- Replicates: ≥3 per condition; <3 → report descriptively.

## API quick reference

Python: `sc.tl.rank_genes_groups`, `sc.get.rank_genes_groups_df`, `dc.pp.pseudobulk`, `DeseqDataSet`, `DeseqStats`, `sccoda`.
R: `FindMarkers`, `FindAllMarkers`, `AggregateExpression`, `FindMarkers(test.use="DESeq2")`, `DESeq2`, `speckle::propeller`.

## Connects to

- m03 normalization (counts for pseudobulk), m09 gene sets, m15 scale.
