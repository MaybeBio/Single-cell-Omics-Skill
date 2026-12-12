# Module 09 — Gene Sets, Pathway Activity & Perturbation

## When to use

After DE or instead of it: is a pathway/regulon shifted, which cell types respond to a perturbation, what would a perturbation do to an unseen cell type.

## Decisions

- **Gene-set enrichment**: `decoupler` (Python) with GSEA/ORA/MLM; `fgsea`/`limma-fry` (R). Prefer fgsea for ranked lists; limma-fry for self-contained tests with inter-gene correlation.
- **Per-cell pathway/regulon activity**: AUCell (both ecosystems); `decoupler` AUCell/mlm for continuous scores.
- **Perturbation prioritization**: Augur (which cell types respond) → then DE within responding types.
- **Perturbation prediction**: scGen / Mixscape for in-silico forecasts; validate against held-out perturbations.
- Do not run gene-set tests on HVG-only matrices (bias); use the full expressed gene set.
- Always filter gene sets to genes present in the dataset and report coverage.

## Python template (scanpy + decoupler)

```python
import decoupler as dc

# collectri / MSigDB gene sets as a long DataFrame (source, target)
net = dc.get_collectri(organism="human", split_complexes=False)

# GSEA on DE rankings
dc.run_gsea(adata, net=net, source="source", target="target",
            weight="weight", min_n=5, verbose=True)
acts = dc.get_acts(adata, obsm_key="gsea_estimate")

# compare activity between conditions (pseudobulk)
import statsmodels.api as sm
# ... or use dc.run_mlm on the pseudobulk object

# perturbation prioritization
import augur
# augur.run(...) computes per-cell-type AUC of perturbation separability
```

## R template (Seurat + fgsea/AUCell)

```r
library(fgsea); library(msigdbr); library(AUCell)

de <- FindMarkers(obj, ident.1 = "stim", ident.2 = "ctrl")
ranks <- setNames(de$avg_log2FC, rownames(de))
ranks <- sort(ranks, decreasing = TRUE)

paths <- msigdbr(species = "Homo sapiens", category = "H") %>%
  split(x = .$gene_symbol, f = .$gs_name)
fg <- fgsea(paths, ranks, minSize = 15, maxSize = 500)

# per-cell signature score
cells_rankings <- AUCell_buildRankings(GetAssayData(obj, layer = "data"))
cells_AUC <- AUCell_calcAUC(paths[1:20], cells_rankings)
obj$HALLMARK_score <- getAUC(cells_AUC)["HALLMARK_INFLAMMATORY_RESPONSE", ]
```

## Data experience / pitfalls

- GSEA needs a **ranked full gene list** (all genes), not a filtered top-N.
- Gene-set databases differ (MSigDB H/C2, Collectri, PROGENy): state the source and version.
- AUCell scores depend on the number of genes; compare within a run, not across runs.
- Perturbation prediction models assume the perturbation acts similarly across cell types; report uncertainty and validate.
- Mixscape needs a control + perturbed population and guide/cell-level assignment.
- Augur AUC near 0.5 = no response; compare deltas, not raw values across datasets.

## Acceptance checks

- [ ] Gene sets filtered to expressed genes; coverage reported.
- [ ] Ranked-list method uses all genes; FDR + NES/score reported.
- [ ] Pathway scores stored in `obsm`/`obs` with method and database version.
- [ ] Perturbation results validated on held-out data or flagged as predictions.
- [ ] Cell-type response ranking (Augur) computed before gene-level claims.

## API quick reference

Python: `dc.get_collectri`, `dc.run_gsea`, `dc.run_mlm`, `dc.run_aucell`, `dc.get_acts`, `augur.run`, `scgen`.
R: `fgsea`, `msigdbr`, `AUCell_buildRankings`, `AUCell_calcAUC`, `limma::fry`, `Mixscape`, `Augur::calculate_auc`.

## Connects to

- m08 DE, m11 GRN (regulon activity), m13 multimodal.
