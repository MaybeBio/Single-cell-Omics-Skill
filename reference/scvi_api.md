# scvi-tools API Quick Reference

Workflow for every model: **`Model.setup_anndata(adata, ...)` → `model = Model(adata, ...)` → `model.train(...)` → latent / DE / save**. `setup_anndata` must be called on the exact object passed to the model; AnnData must carry raw counts in `X` or a layer.

## Model selection

| Data | Model | Class | Key setup args |
|---|---|---|---|
| scRNA counts, integration | scVI | `scvi.model.SCVI` | `layer`, `batch_key`, covariates |
| scRNA + labels (semi-supervised) | scANVI | `scvi.model.SCANVI` | `labels_key`, `unlabeled_category` |
| RNA + ADT | totalVI | `scvi.model.TOTALVI` | `protein_expression_obsm_key`, `batch_key` |
| RNA + ATAC (paired or unpaired) | MultiVI | `scvi.model.MULTIVI` | `modality` handled internally; `batch_key` |
| ATAC only | PeakVI | `scvi.model.PEAKVI` | `batch_key` |
| Spatial deconvolution | DestVI | `scvi.external.DestVI` | spatial AnnData + scRNA reference |
| Label transfer / cell typing | CellAssign | `scvi.external.CellAssign` | marker matrix, `size_factor_key` |
| Doublets | SOLO | `scvi.external.SOLO` | `batch_key` |
| Reference mapping | scArches | `model.load_query_data(query, reference_model)` | — |
| Multi-sample abundance | scVI DA | `model.differential_abundance(...)` | `sample_key` |

## Constructors (verified defaults)

```python
SCVI(adata=None, registry=None, n_hidden=128, n_latent=10, n_layers=1,
     dropout_rate=0.1, dispersion="gene", gene_likelihood="zinb",
     use_observed_lib_size=True, latent_distribution="normal", **kwargs)

SCANVI(adata=None, ..., n_latent=10, n_layers=1, dropout_rate=0.1,
       dispersion="gene", gene_likelihood="zinb", linear_classifier=False,
       datamodule=None, **model_kwargs)

TOTALVI(adata, n_latent=20, gene_dispersion="gene", protein_dispersion="protein",
        gene_likelihood="nb", latent_distribution="normal",
        empirical_protein_background_prior=None, override_missing_proteins=False,
        **model_kwargs)

MULTIVI(adata, n_genes=None, n_regions=None, modality_weights="equal",
        modality_penalty="Jeffreys", n_layers_encoder=2, n_layers_decoder=2,
        dropout_rate=0.1, region_factors=True, gene_likelihood="zinb", ...)

PEAKVI(adata=None, n_hidden=None, n_latent=None, n_layers_encoder=2,
       n_layers_decoder=2, dropout_rate=0.1, model_depth=True,
       region_factors=True, ...)
```

`n_latent`: 10 default for scVI; use 20–30 for large heterogeneous atlases. `gene_likelihood="nb"` for totalVI/MultiVI; `"zinb"` for scVI.

## setup_anndata signatures

```python
scvi.model.SCVI.setup_anndata(adata, layer=None, batch_key=None, labels_key=None,
    size_factor_key=None, categorical_covariate_keys=None,
    continuous_covariate_keys=None, **kwargs)

scvi.model.SCANVI.setup_anndata(adata, labels_key, unlabeled_category,
    layer=None, batch_key=None, size_factor_key=None, ...)

scvi.model.TOTALVI.setup_anndata(adata, protein_expression_obsm_key,
    protein_names_uns_key=None, batch_key=None, panel_key=None, layer=None, ...)

scvi.model.MULTIVI.setup_anndata(adata, layer=None, batch_key=None, ...)
scvi.model.PEAKVI.setup_anndata(adata, batch_key=None, labels_key=None, layer=None, ...)
```

## Training

```python
model.train(max_epochs=None, accelerator="auto", devices="auto", train_size=None,
    validation_size=None, shuffle_set_split=True, load_sparse_tensor=False,
    batch_size=128, early_stopping=False, datasplitter_kwargs=None,
    plan_config=None, plan_kwargs=None, datamodule=None,
    trainer_config=None, **trainer_kwargs)
```

| Param | Default | Guidance |
|---|---|---|
| `max_epochs` | model heuristic | 200–500 typical; use `get_max_epochs_heuristic(n_cells)` |
| `batch_size` | `128` | 128–1024; larger for big atlases |
| `early_stopping` | `False` | `True` for large data |
| `validation_size` | auto | 0.1 when early stopping |
| `accelerator`/`devices` | `"auto"` | `"gpu"`, `devices=1` |
| `plan_kwargs` | `None` | e.g. `{"lr": 1e-3}` |
| `load_sparse_tensor` | `False` | `True` for very sparse/large data |

## Outputs

```python
model.get_latent_representation(adata=None, indices=None, give_mean=True,
    mc_samples=5000, batch_size=None, return_dist=False, ...)   # → ndarray

model.get_normalized_expression(adata=None, indices=None, transform_batch=None,
    gene_list=None, library_size=1, n_samples=1, n_samples_overall=None,
    weights=None, batch_size=None, return_mean=True, return_numpy=None, ...)

model.get_latent_library_size(...); model.get_elbo(...); model.history
```

## Differential expression / abundance

```python
model.differential_expression(adata=None, groupby=None, group1=None, group2=None,
    idx1=None, idx2=None, mode="vanilla", delta=0.25, batch_size=None,
    all_stats=True, batch_correction=False, batchid1=None, batchid2=None,
    fdr_target=0.05, silent=False, weights="uniform", filter_outlier_cells=False,
    importance_weighting_kwargs=None, dataloader=None, **kwargs)

model.differential_abundance(adata=None, adata_sub=None, sample_key=None,
    batch_size=128, num_cells_posterior=None, dof=None, dataloader=None)
```

| Param | Guidance |
|---|---|
| `mode` | `"vanilla"` (typical), `"change"` (per-cell change probability) |
| `delta` | 0.25; effect-size threshold for change mode |
| `groupby` | obs column; `group1`/`group2` define the contrast |
| `fdr_target` | 0.05 (used to report `is_de_fdr_0.05`) |
| `batch_correction` | `True` when batches are confounded with groups |

## Save / load / reference mapping

```python
model.save(dir_path, prefix=None, overwrite=False, save_anndata=False)
scvi.model.SCVI.load(dir_path, adata=None, accelerator="auto", device="auto",
                     prefix=None, backup_url=None, datamodule=None)

# scArches surgery: map query onto reference
query_model = scvi.model.SCVI.load_query_data(adata_query, reference_model)
query_model.train(max_epochs=200, plan_kwargs={"weight_decay": 0.0})
```

## SCANVI specifics

```python
scvi.model.SCANVI.setup_anndata(adata, labels_key="cell_type",
                                unlabeled_category="Unknown", batch_key="batch")
scanvi = scvi.model.SCANVI.from_scvi_model(scvi_model, unlabeled_category="Unknown")
scanvi.train(max_epochs=200)
labels = scanvi.predict()
proba = scanvi.predict(soft=True)
```

## Version / reproducibility

- Record `scvi.__version__`; model saves embed the version — reload with the same major version.
- Set `scvi.settings.seed = 0` before setup/train for reproducibility.
- `scvi.settings.dl_num_workers`, `scvi.settings.progress_bar_style` control runtime/UI only.

## Pitfalls

- Calling a model on an AnnData that was **not** the one passed to `setup_anndata` → registry key errors; re-run setup or use `model.adata`.
- Passing normalized data: models expect **raw counts** (except `TOTALVI` protein counts in `obsm`, also raw).
- `n_latent` too small collapses fine structure; too large slows training and dilutes neighbors.
- Using scVI DE for condition tests still requires biological replicates in the design; scVI DE is not a substitute for pseudobulk replication.
- `model.save()` without `save_anndata=True` requires the AnnData at load time.
- Query mapping with scArches needs the same gene set as the reference.

## Database / utilities

`scvi.data.pbmcs_10x_cite_seq`, `scvi.data.heart_cell_atlas_subsampled`, `scvi.data.pbmc_seurat_v4_cite_seq`, `scvi.data.cellxgene` (dataset loaders); `scvi.autotune.run_autotune` for hyperparameter search; `scvi.criticism.PosteriorPredictiveCheck`.
