# Module 10 — Trajectory Inference & RNA Velocity

## When to use

Developmental/transitional systems where ordering cells matters: differentiation, activation, cell-fate branching. Pseudotime is a **hypothesis about order**, not measured time.

## Decisions

- **Linear/one-fate** → DPT (diffusion pseudotime) on the neighbor graph.
- **Branching/multi-fate** → Palantir (needs terminal states) or Slingshot/Monocle3; PAGA for coarse topology.
- **Directionality from splicing** → scVelo (dynamical mode preferred); needs spliced/unspliced counts (velocyto/alevin-fry/kb-python).
- **Root choice** drives everything: pick a biologically justified root (stem/progenitor marker) and state it.
- Validate trajectory against markers along pseudotime; a pretty embedding is not evidence.
- Cyclic processes are not well handled by DPT; use RNA velocity or specialized methods.

## Python template (scanpy + scVelo)

```python
import scanpy as sc, numpy as np

# PAGA topology
sc.tl.paga(adata, groups="cell_type")
sc.pl.paga(adata, threshold=0.03)

# DPT
adata.uns["iroot"] = np.flatnonzero(adata.obs["cell_type"] == "HSC")[0]
sc.tl.dpt(adata)                                  # -> obs["dpt_pseudotime"]

# RNA velocity
import scvelo as scv
scv.pp.filter_and_normalize(adata, min_shared_counts=20)
scv.pp.moments(adata, n_pcs=30, n_neighbors=30)
scv.tl.recover_dynamics(adata)
scv.tl.velocity(adata, mode="dynamical")
scv.tl.velocity_graph(adata)
scv.pl.velocity_embedding_stream(adata, color="cell_type")
```

## R template (Seurat + Monocle3)

```r
library(monocle3); library(SeuratWrappers)

cds <- as.cell_data_set(obj)
cds <- cluster_cells(cds, reduction_method = "UMAP")
cds <- learn_graph(cds)

# choose root: cells of the progenitor population
root_cells <- colnames(obj)[obj$cell_type == "HSC"]
cds <- order_cells(cds, root_cells = root_cells)
plot_cells(cds, color_cells_by = "pseudotime", label_cell_groups = FALSE)
```

## Data experience / pitfalls

- Pseudotime is scale-free: values are only meaningful relative to the chosen root and graph.
- UMAP geometry ≠ trajectory; compute on the graph/reduction used for neighbors.
- DPT with a wrong root produces plausible-looking nonsense — justify the root.
- scVelo velocities can be noise-dominated; check `velocity_confidence` and gene-level fits.
- Trajectory on integrated data can create artificial bridges between batches.
- Disconnected graph components produce undefined pseudotime (infinite values).

## Acceptance checks

- [ ] Root cells explicitly defined and biologically justified.
- [ ] Pseudotime correlates with known marker progression.
- [ ] Branch points align with detectable fate markers.
- [ ] Velocity: confidence checked; direction agrees with marker ordering at key genes.
- [ ] Batch contribution to trajectory inspected.

## API quick reference

Python: `sc.tl.paga`, `sc.pl.paga`, `sc.tl.dpt`, `sc.tl.diffmap`, `scv.pp.moments`, `scv.tl.recover_dynamics`, `scv.tl.velocity`, `scv.pl.velocity_embedding_stream`.
R: `monocle3::learn_graph`, `order_cells`, `plot_cells`, `slingshot`, `SeuratWrappers::as.cell_data_set`.

## Connects to

- m05 clustering, m06 annotation, m11 GRN, m15 scale.
