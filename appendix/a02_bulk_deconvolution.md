# Appendix A2 — Bulk Deconvolution

## When to use

Bulk RNA-seq (or pseudo-bulk spatial spots) where cell-type proportions are needed. Requires a matched single-cell reference signature.

## Decisions

- **Reference**: matched tissue/condition scRNA-seq, pseudobulked per cell type; check marker overlap before deconvolution.
- **Methods**: MuSiC / Bisque (R), CIBERSORTx (web/container), AutoGeneS for signature selection; Tangram/cell2location for spatial.
- Validate with simulated mixtures and independent proportions.
- Cell-type signatures are condition-dependent: a disease reference may not fit healthy bulk.

## R template (MuSiC)

```r
library(MuSiC); library(SingleCellExperiment)

# reference: SingleCellExperiment with cellType + subject columns
# bulk: ExpressionSet with samples x genes
props <- music_prop(bulk.mtx = bulk, sc.sce = sce,
                    clusters = "cellType", samples = "subject")
```

## Python template (AutoGeneS + NNLS)

```python
import autogenes as ag
import pandas as pd

ag.init(reference_df)                    # genes x cell types (pseudobulk)
ag.optimize(ngen=500, seed=0)
signature = ag.select(index=0)           # reduced gene signature
# deconvolve with NNLS / MuSiC port
```

## Pitfalls & checks

- Signatures from one platform rarely transfer cleanly to another (10x vs Smart-seq).
- Proportions are relative and compositional; do not interpret absolute abundance.
- Validate on held-out mixtures; report residuals.

## API quick reference

R: `MuSiC::music_prop`, `Bisque`, `CIBERSORT`, `DWLS`.
Python: `autogenes`, `tangram`, `cell2location`.

## Connects to

- m12 spatial (spot deconvolution), m08 composition.
