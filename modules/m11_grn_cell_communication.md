# Module 11 — Gene Regulatory Networks & Cell–Cell Communication

## When to use

Mechanistic hypotheses: which TFs drive a state (GRN), which ligand–receptor pairs plausibly connect cell types (CCC).

## Decisions

- **GRN**: SCENIC 3-step (co-expression → motif pruning → AUCell activity). Run **per condition/sample** or on integrated data with batch as covariate — never across confounded batches.
- Multiome (RNA+ATAC): SCENIC+ / FigR for enhancer-driven regulons.
- **CCC**: ligand–receptor methods answer *plausibility* (LIANA consensus, CellPhoneDB); NicheNet answers *functional activity* (ligand predicts receiver DE). Run both and intersect.
- Filter to expressed genes per cell type (e.g. ≥10% cells) before CCC.
- Spatial CCC needs distance-aware methods (squidpy `lr`, NicheNet + spatial filter).
- Treat outputs as ranked hypotheses; validate with perturbation/orthogonal data.

## Python template (LIANA + NicheNet)

```python
import liana as li
import scanpy as sc

# consensus ligand-receptor
li.mt.rank_aggregate(adata, groupby="cell_type", expr_prop=0.1,
                     use_raw=False, verbose=True)
res = adata.uns["liana_res"].sort_values("aggregate_rank").head(30)

# NicheNet: does a ligand explain the receiver response?
from nichenetpy import NicheNet  # or use the R nichenetr via rpy2
# 1) receiver DE genes (pseudobulk) 2) ligand-target prior
# 3) predict_ligand_activities(geneset_oi=de_genes, background=expressed)
```

## R template (SCENIC + NicheNet)

```r
library(SCENIC); library(nichenetr)

# SCENIC (run per sample/condition; motifs via RcisTarget DBs)
scenicOptions <- initializeScenic(org = "hgnc", db = "hg38")
genesKept <- geneFiltering(exprMat, scenicOptions)
runSCENIC_1_coexNetwork2modules(scenicOptions)
runSCENIC_2_createRegulons(scenicOptions)
runSCENIC_3_scoreCells(scenicOptions, exprMat)

# NicheNet
ligand_target_matrix <- readRDS("ligand_target_matrix_nsga2r_final.rds")
lr_network <- readRDS("lr_network_human_21122021.rds")
background <- expressed_genes_receiver
ligand_activities <- predict_ligand_activities(
  geneset_oi = receiver_de, background_expressed_genes = background,
  ligand_target_matrix = ligand_target_matrix)
```

## Data experience / pitfalls

- Co-expression is confounded by cell type and batch: SCENIC on all cells recovers lineage markers as "regulons".
- Regulon activity (AUCell) is relative; compare within a run, and check regulon size.
- LIANA aggregate ranks are not p-values; use `specificity`/`magnitude` and expression filters.
- CellPhoneDB permutation needs enough cells per group (≥10) and shuffled labels.
- NicheNet needs a **contrast** (DE genes in receiver); without it, "activity" is meaningless.
- CCC methods disagree; consensus + intersection is the robust default.

## Acceptance checks

- [ ] SCENIC run per condition/batch; regulons size-filtered and listed.
- [ ] Regulon activity validated against known TF targets.
- [ ] CCC: expressed-gene filter applied; consensus across ≥2 methods.
- [ ] NicheNet: receiver DE from pseudobulk, ligands filtered to expressed.
- [ ] Top candidates reported with method, score, and caveats.

## API quick reference

Python: `li.mt.rank_aggregate`, `li.pl.dotplot`, `pyscenic grn/ctx/aucell`, `scenicplus`, `squidpy.gr.ligrec`.
R: `SCENIC::runSCENIC_*`, `AUCell`, `nichenetr::predict_ligand_activities`, `CellChat`, `FigR`.

## Connects to

- m08 DE (receiver genes), m09 gene sets, m12 spatial CCC, appendix/a01 ATAC (SCENIC+).
