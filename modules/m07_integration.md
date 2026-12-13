# Module 07 — Batch Integration

## When to use

When donor/site/chemistry drives clusters or embeddings. Integrate **before** clustering and DE; never integrate away biological condition.

## Decisions

| Situation | Python | R |
|---|---|---|
| Fast, PCA-level correction | Harmony (`sc.external.pp.harmony_integrate`) | `HarmonyIntegration` |
| Raw counts, deep generative, GPU | scVI / scANVI (scvi-tools) | `scVIIntegration` (reticulate) |
| Graph-only, minimal assumptions | BBKNN | — |
| Reference → query label transfer | `sc.tl.ingest` / scArches | `MapQuery` / Azimuth |
| Strong batch, many datasets | scANVI with labels | `CCAIntegration` / `RPCAIntegration` |

- Choose based on **what must be preserved** (cell types/states) vs **what must be removed** (batch), and validate.
- Benchmark with scIB (Bio conservation + batch correction, 0.6/0.4) if comparing methods.
- Keep raw counts; integration operates in latent/embedding space.
- Do not integrate across **conditions** unless required — it can erase the effect you want to test.

## Python template (scanpy)

```python
import scanpy as sc

# Harmony (fast, on PCA)
sc.external.pp.harmony_integrate(adata, key="sample")      # -> obsm["X_pca_harmony"]
sc.pp.neighbors(adata, use_rep="X_pca_harmony", n_pcs=30)

# scVI (raw counts, GPU recommended)
import scvi
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="sample")
model = scvi.model.SCVI(adata, n_latent=30)
model.train(max_epochs=200)
adata.obsm["X_scVI"] = model.get_latent_representation()
sc.pp.neighbors(adata, use_rep="X_scVI")

# reference → query mapping (ingest)
sc.tl.ingest(adata_query, adata_ref, obs="cell_type")
```

## R template (Seurat v6)

```r
# split layers by batch, then integrate
obj[["RNA"]] <- split(obj[["RNA"]], f = obj$sample)
obj <- NormalizeData(obj) |> FindVariableFeatures() |> ScaleData() |> RunPCA()

obj <- IntegrateLayers(object = obj, method = HarmonyIntegration,
                       orig.reduction = "pca", new.reduction = "harmony",
                       verbose = FALSE)
# alternatives: CCAIntegration, RPCAIntegration, JointPCAIntegration,
#               scVIIntegration, FastMNNIntegration

obj[["RNA"]] <- JoinLayers(obj[["RNA"]])
obj <- FindNeighbors(obj, reduction = "harmony", dims = 1:30)
obj <- FindClusters(obj, resolution = 0.5, algorithm = 4)
obj <- RunUMAP(obj, reduction = "harmony", dims = 1:30)
```

## Data experience / pitfalls

- Over-integration: rare populations collapse into neighbours. Check per-cell-type marker expression after integration.
- Under-integration: batch still visible in UMAP and in cluster composition. Check `DimPlot(split.by=)` / batch entropy.
- scVI needs raw counts and a discrete `batch_key`; continuous covariates go in `continuous_covariate_keys`.
- In Seurat v5+, `IntegrateLayers` requires split layers; forgetting `JoinLayers()` afterwards breaks downstream DE.
- Harmony modifies `X_pca`; keep the uncorrected PCA for comparison.
- `ingest` is asymmetric: reference must cover query cell types; absent types map incorrectly.

## Acceptance checks

- [ ] UMAP colored by batch shows mixing; colored by cell type shows separation.
- [ ] Cluster composition per batch inspected (no donor-only clusters).
- [ ] Marker genes for key populations still detectable post-integration.
- [ ] Method + parameters recorded; uncorrected embedding retained.
- [ ] If benchmarked: Bio vs Batch scores reported (scIB).

## Parameter reference (source-level)

### `sc.pp.harmony_integrate` (Scanpy 1.13 signature)

`harmony_integrate(adata, batch, *, use=None, out=False, dtype=float64, flavor='harmony2', n_clusters=None, max_iter_harmony=10, max_iter_clustering=None, tol_harmony=None, tol_clustering=None, sigma=0.1, theta=2.0, tau=0, ridge_lambda=1.0, alpha=0.2, batch_prune_threshold=1e-05, correction_method='fast', block_proportion=0.05, stop_rule='reference_record', seeding=None, seeding_lloyd_steps=0, seeding_cells_per_cluster=None, penalty_combine='product', recompute_counts=True, low_memory=False, rng=None)`

| Param | Default | Effect / guidance |
|---|---|---|
| `batch` | — | obs column name (required) |
| `flavor` | `'harmony2'` | legacy code expected `"harmony"`; behavior differs |
| `theta` | `2.0` | diversity penalty; higher = more mixing (2–4 typical) |
| `sigma` | `0.1` | soft-clustering width |
| `max_iter_harmony` | `10` | iterations; raise to 20 if not converged |
| `n_clusters` | `None` | auto; set for very heterogeneous batches |
| `correction_method` | `'fast'` | `"fast"` vs `"original"`; fast scales better |
| `block_proportion` | `0.05` | block size fraction; memory/speed trade-off |
| `low_memory` | `False` | `True` for many batches / low RAM |
| `rng` | `None` | pass a seed for reproducibility |

Output: `obsm["X_pca_harmony"]` (or `key_added`-style name in newer versions). Old PCA retained.

### `sc.pp.neighbors`

`neighbors(adata, n_neighbors=15, n_pcs=None, *, distances=None, use=None, use_rep=None, knn=True, method='umap', transformer=None, metric=None, metric_kwds={}, rng=None, key_added=None, copy=False)`

| Param | Default | Guidance |
|---|---|---|
| `n_neighbors` | `15` | 10–30; larger = smoother graph |
| `n_pcs` | `None` | usually 30–50; ignored if `use_rep` set |
| `use_rep` | `None` | `"X_pca"`, `"X_pca_harmony"`, `"X_scVI"` |
| `knn` | `True` | build exact kNN (False = approximate graph only) |
| `method` | `'umap'` | `"umap"` or `"gauss"` connectivity |
| `transformer` | `None` | e.g. `AnnoyTransformer(15)`, `"pynndescent"` |
| `metric` | `None` | default `"euclidean"`; `"cosine"` for scaled embeddings |
| `key_added` | `None` | store under `uns[key_added]` for multiple graphs |

### `sc.tl.ingest` (asymmetric mapping)

`ingest(adata, adata_ref, *, obs=None, embedding_method=('umap','pca'), labeling_method='knn', neighbors_key=None, inplace=True, **kwargs)`

| Param | Default | Guidance |
|---|---|---|
| `adata` | — | query object (modified in place) |
| `adata_ref` | — | annotated reference |
| `obs` | `None` | label column(s) to transfer |
| `embedding_method` | `('umap','pca')` | embeddings to project |
| `labeling_method` | `'knn'` | kNN label transfer |
| `neighbors_key` | `None` | reuse an existing neighbor graph |

### `sc.external.pp.bbknn`

`bbknn(adata, *, batch_key='batch', use_rep='X_pca', approx=True, use_annoy=True, metric='euclidean', neighbors_within_batch=3, n_pcs=50, trim=None, annoy_n_trees=10, pynndescent_n_neighbors=30, use_faiss=True, set_op_mix_ratio=1.0, local_connectivity=1, **kwargs)`

| Param | Default | Guidance |
|---|---|---|
| `batch_key` | `'batch'` | obs column |
| `use_rep` | `'X_pca'` | uncorrected PCA is expected |
| `neighbors_within_batch` | `3` | 3–5; higher = stronger mixing |
| `n_pcs` | `50` | match PCA |
| `approx` / `use_annoy` / `use_faiss` | `True` | speed settings for large data |
| `trim` | `None` | trim batch edges (e.g. `10`) for very unbalanced batches |

### `IntegrateLayers` (Seurat v5/v6)

`IntegrateLayers(object, method, orig.reduction = "pca", new.reduction = "integrated", normalization.method = "LogNormalize", features = NULL, layers = NULL, verbose = TRUE, ...)`

| Param | Default | Guidance |
|---|---|---|
| `method` | — | `CCAIntegration`, `RPCAIntegration`, `HarmonyIntegration`, `JointPCAIntegration`, `scVIIntegration`, `FastMNNIntegration` |
| `orig.reduction` | `"pca"` | pre-integration reduction |
| `new.reduction` | `"integrated"` | name used by `FindNeighbors(reduction=)` |
| `normalization.method` | `"LogNormalize"` | set `"SCT"` when integrating `SCT` assay |
| `features` | `NULL` | subset of features; default variable features |
| `layers` | `NULL` | layers to integrate; after `split()` |
| method-specific | — | e.g. Harmony `theta`, CCA `k.anchor` |

Post-step: `JoinLayers(obj[["RNA"]])`; then `FindNeighbors(reduction = new.reduction)`, `FindClusters`, `RunUMAP(reduction = new.reduction)`.

### scVI / scANVI (scvi-tools)

```python
scvi.model.SCVI.setup_anndata(adata, layer="counts", batch_key="sample")
model = scvi.model.SCVI(adata, n_latent=30, n_layers=2, gene_likelihood="zinb")
model.train(max_epochs=300, batch_size=256, early_stopping=True, validation_size=0.1)
adata.obsm["X_scVI"] = model.get_latent_representation()

# semi-supervised: inherit weights, add labels
scvi.model.SCANVI.setup_anndata(adata, labels_key="cell_type",
                                unlabeled_category="Unknown", batch_key="sample")
scanvi = scvi.model.SCANVI.from_scvi_model(model, unlabeled_category="Unknown")
scanvi.train(max_epochs=200)
adata.obs["scvi_label"] = scanvi.predict()
```

| Step | Key args | Guidance |
|---|---|---|
| `setup_anndata` | `layer="counts"`, `batch_key`, `categorical_covariate_keys`, `continuous_covariate_keys` | must be the same AnnData passed to the model |
| constructor | `n_latent=10`, `n_layers=1`, `gene_likelihood="zinb"`, `dropout_rate=0.1` | `n_latent` 20–30 for atlases; `nb` for totalVI/MultiVI |
| `train` | `max_epochs`, `batch_size=128`, `early_stopping`, `validation_size`, `plan_kwargs={"lr":1e-3}`, `accelerator="gpu"` | 200–500 epochs; use `get_max_epochs_heuristic(n_cells)` |
| `get_latent_representation` | `give_mean=True`, `mc_samples=5000` | feed to `sc.pp.neighbors(use_rep="X_scVI")` |
| `differential_expression` | `groupby`, `group1`, `group2`, `mode="vanilla"`, `delta=0.25`, `fdr_target=0.05`, `batch_correction` | still needs biological replicates |
| `save` / `load` | `model.save(dir)`, `SCVI.load(dir, adata)` | version-locked; record `scvi.__version__` |
| scArches | `SCVI.load_query_data(query, reference_model)` | same gene set as reference |

scANVI specifics: `setup_anndata(..., labels_key, unlabeled_category)`; `from_scvi_model(scvi_model, unlabeled_category)`; `predict(soft=True)` for probabilities. Use for label transfer and semi-supervised integration with partial annotations.

Anti-patterns: setup on one object, model on another; normalized input; scVI DE treated as a replacement for replicate-aware pseudobulk.

### Decision thresholds

- Harmony `theta` 2 → 4 when batch mixing is insufficient; stop increasing once marker expression collapses.
- `neighbors_within_batch` 3 → 5 when one batch dominates composition.
- Integration is only warranted if batch explains a large share of variance; test with `DimPlot(split.by=)` before paying the cost.

## API quick reference

Python: `sc.external.pp.harmony_integrate`, `sc.pp.bbknn`, `scvi.model.SCVI/SCANVI`, `sc.tl.ingest`, `sca.models.SCVI`.
R: `IntegrateLayers`, `HarmonyIntegration`, `CCAIntegration`, `RPCAIntegration`, `scVIIntegration`, `JoinLayers`, `MapQuery`, `RunAzimuth`.

## Connects to

- m05 clustering, m06 annotation, m15 scale (scVI on large data), reference/seurat_api.md.
