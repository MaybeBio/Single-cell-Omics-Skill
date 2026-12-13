# Release notes

> Source: https://docs.scvi-tools.org/en/stable/changelog.html

# Release notes

Starting from version 0.20.1, this format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html). The full commit history is available in the [commit logs](https://github.com/scverse/scvi-tools/commits/).

## Version 1.5

### 1.5.3 (2026-12-08)

#### Added

- Add `method="quantile_minmax"` to `scvi.external.cytovi.scale`, an outlier-robust alternative to min–max scaling that maps each feature’s `1 - quantile` and `quantile` quantiles to 0 and 1, with optional clipping to `[0, 1]` via `clip_quantile`, [\#4115](https://github.com/scverse/scvi-tools/pull/4115).

#### Changed

- The documentation is built with `scverse-doc` on Sphinx 9 and uses its sidebar layout: Getting started, Guides (tutorials, user guide, developer documentation, FAQ), Reference (API, models) and Project, with a new citation page. `sphinx-hoverxref`, which does not support Sphinx 9, and its tooltips are gone. The Colab launch button on tutorial pages, the download and full screen buttons, and the tutorial filters are kept [\#4091](https://github.com/scverse/scvi-tools/pull/4091).

- The “Data loading and preparation” tutorial moved from the “Quick start” section to the top of “Common Modelling Use Cases”, and the single-tutorial “Quick start” section was removed [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

#### Fixed

- Fix float32 loss of precision in the gradient of the negative binomial log-likelihood with respect to `mu` in `log_nb_positive`, `log_zinb_positive` and `log_mixture_nb` (and hence [`scvi.distributions.NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial"), [`scvi.distributions.ZeroInflatedNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial "scvi.distributions.ZeroInflatedNegativeBinomial") and [`scvi.distributions.NegativeBinomialMixture`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html#scvi.distributions.NegativeBinomialMixture "scvi.distributions.NegativeBinomialMixture")). The terms `log(theta / (theta + mu))` and `log(mu / (theta + mu))` were formed by subtracting two nearly equal logarithms, which made the gradient 6% off at `x / theta = 1e5`, 28% off at `1e6` and exactly zero beyond; they are now computed as `-log1p(mu / (theta + eps))` and `-log1p(theta / (mu + eps))`, which keeps the previous values (including when `theta` or `mu` is below `eps`) without the cancellation. With a shared `theta`, `log_mixture_nb` now also adds the `lgamma` normalizer after the `logsumexp`, so the mixture weights no longer collapse for large counts. `log_mixture_nb` also now forwards `eps`, `log_fn` and `lgamma_fn` when `theta_2` is given, [\#4087](https://github.com/scverse/scvi-tools/pull/4087).

- Add `include_protein_efficiency` to [`scvi.model.TOTALVI.get_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI.get_normalized_expression "scvi.model.TOTALVI.get_normalized_expression") to optionally include it in the normalized protein expression (default unchanged), [\#4033](https://github.com/scverse/scvi-tools/pull/4033).

- Fix [`scvi.hub.HubModel.model`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.model "scvi.hub.HubModel.model") for models in `scvi.external`, such as the [`scvi.external.RNAStereoscope`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RNAStereoscope.html#scvi.external.RNAStereoscope "scvi.external.RNAStereoscope") references on the scvi-tools Hugging Face Hub, which failed with `AttributeError: module 'scvi.model' has no attribute 'RNAStereoscope'`. [`scvi.hub.HubMetadata.from_dir()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata.from_dir "scvi.hub.HubMetadata.from_dir") and [`scvi.hub.HubModelCardHelper.from_dir()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html#scvi.hub.HubModelCardHelper.from_dir "scvi.hub.HubModelCardHelper.from_dir") now infer `model_parent_module` from the model class when it is not given, and loading falls back to `scvi.external` for models already uploaded with `scvi.model` recorded as parent [\#4122](https://github.com/scverse/scvi-tools/pull/4122).

- Fix [`scvi.external.VIVS.get_gene_groupings()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VIVS.html#scvi.external.VIVS.get_gene_groupings "scvi.external.VIVS.get_gene_groupings") and [`scvi.external.VIVS.get_hier_importance()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VIVS.html#scvi.external.VIVS.get_hier_importance "scvi.external.VIVS.get_hier_importance") failing with `ModuleNotFoundError: Please install ['fastcluster'] to use this functionality` unless `fastcluster`, which is only part of the `optional` extra, was installed. The linkage now falls back to [`scipy.cluster.hierarchy.linkage()`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.cluster.hierarchy.linkage.html#scipy.cluster.hierarchy.linkage "(in SciPy v1.18.0)"), which gives the same clustering up to the order of tied merges; `fastcluster` is still used when it is installed. [\#4124](https://github.com/scverse/scvi-tools/pull/4124).

- [`scvi.data.pbmc_dataset()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.pbmc_dataset.html#scvi.data.pbmc_dataset "scvi.data.pbmc_dataset") keeps `adata.var["gene_symbols"]` again; it was dropped since 1.5.1 when the two 10x runs were joined with [`anndata.concat()`](https://anndata.scverse.org/en/stable/generated/anndata.concat.html#anndata.concat "(in anndata v0.14.0)") [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.model.TOTALVI.get_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI.get_normalized_expression "scvi.model.TOTALVI.get_normalized_expression") applied `library_size` once per transform batch instead of once [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- `get_marginal_ll` with `return_mean=True` now weights each minibatch by its size [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.criticism.PosteriorPredictiveCheck`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html#scvi.criticism.PosteriorPredictiveCheck "scvi.criticism.PosteriorPredictiveCheck"): `calibration_error` used the first model’s quantiles for every model, and `coefficient_of_variation` overwrote the stored samples [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI"): sampled and normalised sample distances with `use_vmap=False` failed, and local sample representations and distances with `use_vmap=True` failed on CUDA; any `RuntimeError` was reported as out of memory; string-typed covariates failed in the design matrix; `get_outlier_cell_sample_pairs` failed when `batch_size` exceeded the number of cells; and the expired deprecation warning on initialisation was removed [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.external.METHYLVI.get_specific_normalized_methylation()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.METHYLVI.html#scvi.external.METHYLVI.get_specific_normalized_methylation "scvi.external.METHYLVI.get_specific_normalized_methylation") ignored `transform_batch`, so batch correction in differential methylation had no effect; a `None` entry in `transform_batch` now decodes with the observed batch [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.external.VELOVI.get_velocity()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VELOVI.html#scvi.external.VELOVI.get_velocity "scvi.external.VELOVI.get_velocity") (and hence `get_directional_uncertainty`) failed with `gene_list`, and [`scvi.external.ContrastiveVI.get_specific_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.ContrastiveVI.html#scvi.external.ContrastiveVI.get_specific_normalized_expression "scvi.external.ContrastiveVI.get_specific_normalized_expression") failed with `adata=None` [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- The [`scvi.model.AUTOZI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AUTOZI.html#scvi.model.AUTOZI "scvi.model.AUTOZI") summary was never shown, and `scvi.module.base.VampPrior.get_prior` failed with more than one categorical covariate [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- `AnnTorchDataset` silently reused the previous key’s data for an unsupported data type when dask was installed; it now raises [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.hub.HubModel.read_mudata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.read_mudata "scvi.hub.HubModel.read_mudata") now reads the `.h5mu` file with [`mudata.read_h5mu()`](https://mudata.scverse.org/stable/generated/mudata.read_h5mu.html#mudata.read_h5mu "(in mudata v0.4.2)"); it used `anndata.read_h5ad` and failed [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- [`scvi.model.MULTIVI.setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI.setup_anndata "scvi.model.MULTIVI.setup_anndata"), deprecated since 1.4, raises a `NotImplementedError` pointing to [`scvi.model.MULTIVI.setup_mudata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI.setup_mudata "scvi.model.MULTIVI.setup_mudata") instead of warning and registering nothing [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

#### Deprecated

- `scvi.module.base.Prior`, `GaussianPrior`, `MogPrior` and `VampPrior` are not used by any model and emit a `DeprecationWarning` on instantiation; they will be removed in 1.6 [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

- The `log_fn` argument of `log_nb_positive`, `log_zinb_positive` and `log_mixture_nb`, the `pseudocount` argument of `scvi.external.cytovi._utils.clip_lfc_factory`, and the `**importance_weighting_kwargs` of [`scvi.external.METHYLVI.get_normalized_methylation()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.METHYLVI.html#scvi.external.METHYLVI.get_normalized_methylation "scvi.external.METHYLVI.get_normalized_methylation") and `get_specific_normalized_methylation` never had an effect. Passing them now emits a `FutureWarning`; they will be removed in 1.6 [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

#### Removed

- `TOTALVAE.get_sample_dispersion`, which could not run, and unused private helpers, constants (`METRIC_KEYS.TRAINING_KEY`, `VALIDATION_KEY`, `AUROC_KEY`, `TRUE_LABELS_KEY`, `LOGITS_KEY`), commented-out code and unreferenced test artifacts [\#4139](https://github.com/scverse/scvi-tools/pull/4139).

### 1.5.2 (2026-10-28)

#### Added

- Add a `residual` option to [`scvi.nn.FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers") that wraps every block except the first in a skip connection, whenever that block’s input and output widths match. The first block is always excluded, so the flag needs `n_layers >= 2` to have any effect, [\#4019](https://github.com/scverse/scvi-tools/pull/4019).

- Add a `residual` option to [`scvi.external.DRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.DRVI.html#scvi.external.DRVI "scvi.external.DRVI") that turns on skip connections in the encoder and decoder, [\#4020](https://github.com/scverse/scvi-tools/pull/4020).

#### Fixed

- Fix `get_likelihood_parameters` with `gene_likelihood="zinb"` re-concatenating the dropout probabilities on every minibatch, which made its runtime quadratic in the number of cells, [\#4049](https://github.com/scverse/scvi-tools/pull/4049).

- Fix `get_normalized_expression(n_samples_overall=..., return_numpy=False)` crashing with a shape mismatch in [`scvi.model.base.RNASeqMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin"), [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI") and [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI"). The returned DataFrame is now indexed by the cell each sampled row was drawn from, [\#4049](https://github.com/scverse/scvi-tools/pull/4049).

- Fix [`scvi.model.SCANVI.from_scvi_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.from_scvi_model "scvi.model.SCANVI.from_scvi_model") ignoring the `registry` argument and always using the scVI model’s registry, which broke the datamodule (`adata=None`) workflow, [\#4026](https://github.com/scverse/scvi-tools/pull/4026). The resulting model now registers itself as `SCANVI` in that registry, so it can be saved and reloaded with [`scvi.model.SCANVI.load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load "scvi.model.SCANVI.load") even when the datamodule was built for scVI.

- Fix [`scvi.distributions.NegativeBinomialMixture`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html#scvi.distributions.NegativeBinomialMixture "scvi.distributions.NegativeBinomialMixture") `sample` drawing the mixture component once per batch element and reusing it across `sample_shape`, so all draws in a call came from the same component, [\#4027](https://github.com/scverse/scvi-tools/pull/4027).

- Fix [`scvi.distributions.NegativeBinomialMixture`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html#scvi.distributions.NegativeBinomialMixture "scvi.distributions.NegativeBinomialMixture") storing `theta2` as a tuple, which made `sample` and `log_prob` fail whenever `theta2` was passed, [\#4028](https://github.com/scverse/scvi-tools/pull/4028).

- Fix [`scvi.model.MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI")’s protein decoder ignoring `deeply_inject_covariates` and always injecting covariates into its hidden layers. With the default (`deeply_inject_covariates=False`) the protein decoder now has fewer parameters, so MULTIVI models with protein data saved with earlier versions cannot be loaded, [\#4025](https://github.com/scverse/scvi-tools/pull/4025).

- Fix [`pbmc_dataset()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.pbmc_dataset.html#scvi.data.pbmc_dataset "scvi.data.pbmc_dataset") pairing 48 pbmc8k cells’ labels and metadata with the counts of unrelated pbmc4k cells that share their barcode, and dropping 49 pbmc4k cells. The dataset now has the documented 12,039 cells instead of 11,990, [\#4058](https://github.com/scverse/scvi-tools/pull/4058).

- Fix [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI")’s `get_aggregated_posterior` passing the latent posterior variance instead of the standard deviation as the scale of its Normal/Student-t components. This changes the results of `get_aggregated_posterior`, `get_sample_logprobs` and `differential_abundance` compared with earlier versions, [\#4048](https://github.com/scverse/scvi-tools/pull/4048).

- Fix [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI")’s `differential_expression` ignoring `test_mode` when `lfc_clipping=False`, [\#4048](https://github.com/scverse/scvi-tools/pull/4048).

- Fix numerical underflow/overflow in [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI")’s differential-abundance aggregation by computing the log-median of probabilities in log space, [\#4048](https://github.com/scverse/scvi-tools/pull/4048).

- Fix [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI")’s `get_aggregated_posterior` and `get_sample_logprobs` using the training AnnData instead of the supplied `adata` for default indices and query latent representations, [\#4048](https://github.com/scverse/scvi-tools/pull/4048).

- Fix [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI")’s `differential_abundance` dropping cell names from the result index and matching conditions to sample columns by position instead of by sample identifier. `groupby` may now equal the sample key, and invalid designs (missing labels, a sample with multiple conditions, or fewer than two conditions) raise a `ValueError`, [\#4048](https://github.com/scverse/scvi-tools/pull/4048).

- Fix [`scvi.external.SCBASSET`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCBASSET.html#scvi.external.SCBASSET "scvi.external.SCBASSET") training crashing or logging a wrong `auroc_train` on MPS once a batch has 65,536 or more logits, caused by an upstream bug in torchmetrics’ binary AUROC on MPS. The metric is now computed on CPU when the model is on MPS, [\#4075](https://github.com/scverse/scvi-tools/pull/4075).

#### Changed

- [`scvi.nn.FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers")’s `forward` now accepts arbitrary `**kwargs` and threads them to the `_apply_layer` and `_apply_batch_norm` hooks, so subclasses can branch on per-call context. The base layers ignore them, [\#4019](https://github.com/scverse/scvi-tools/pull/4019).

- Break the DRVI module, decoder, split layers and interpretability mixin into overridable seams so downstream models can subclass them without copying `generative`. Behaviour is unchanged, [\#4020](https://github.com/scverse/scvi-tools/pull/4020).

- Speed up `differential_expression` and `differential_abundance`, with identical outputs: `auto_move_data` and `BaseModuleClass.device` read the device from the first parameter instead of collecting every parameter’s device on each call, and `scrna_raw_counts_properties` takes column means on CSR instead of COO, [\#4049](https://github.com/scverse/scvi-tools/pull/4049).

- Point the tutorial links in the user guide model pages and docstrings to their maintained versions in scVIVA-Tools, [\#4077](https://github.com/scverse/scvi-tools/pull/4077).

#### Removed

### 1.5.1 (2026-09-10)

#### Added

- Extend native `mps` support across the rest of scvi-tools’ gamma/Poisson/Dirichlet/Binomial sampling and `lgamma` call sites, on top of [`scvi.distributions.NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial"), [`scvi.distributions.ZeroInflatedNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial "scvi.distributions.ZeroInflatedNegativeBinomial")and [`scvi.distributions.NegativeBinomialMixture`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html#scvi.distributions.NegativeBinomialMixture "scvi.distributions.NegativeBinomialMixture"). Also drops the .clone()`workaround for   3D`BatchNorm1d`on`mps` in {class}`scvi.nn.FCLayers` and the .contiguous()` workaround for `torch.lgamma` on non-contiguous `mps` tensors once the kernel is available, [\#3981](https://github.com/scverse/scvi-tools/pull/3981).

- Add [`scvi.external.VIVS`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VIVS.html#scvi.external.VIVS "scvi.external.VIVS"), a conditional-randomization-test model for gene-level variable selection against niche composition or other `obsm` responses, ported from the original [VIVS](https://github.com/YosefLab/VIVS) JAX implementation, [\#3954](https://github.com/scverse/scvi-tools/pull/3954).

#### Fixed

- Fix [`scvi.module.MULTIVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.MULTIVAE.html#scvi.module.MULTIVAE "scvi.module.MULTIVAE")’s accessibility reconstruction loss crashing on `mps` for RNA+protein-only `MULTIVI` configurations (`n_input_regions=0`), [\#3989](https://github.com/scverse/scvi-tools/pull/3989).

- Fix unsubstituted `%(de_silent)s` docstring template placeholders being rendered literally in several public model methods by applying the missing `de_dsp` docstring processor, [\#3921](https://github.com/scverse/scvi-tools/pull/3921).

- Fix how mudata object is saved with AutotuneExperiment, [\#3927](https://github.com/scverse/scvi-tools/pull/3927).

- Fix `scvi.hub` eagerly requiring `huggingface_hub` at package-import time [\#3950](https://github.com/scverse/scvi-tools/pull/3950).

- Fix `load_query_data` crashing when extending batch categories for query data whose batch column contains missing values, [\#3962](https://github.com/scverse/scvi-tools/pull/3962).

- Fix [`purified_pbmc_dataset()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.purified_pbmc_dataset.html#scvi.data.purified_pbmc_dataset "scvi.data.purified_pbmc_dataset") returning a duplicated `cd4_t_helper` batch [\#3985](https://github.com/scverse/scvi-tools/pull/3985).

- Fix builtin datasets downloads failing outright on a single transient, [\#3987](https://github.com/scverse/scvi-tools/pull/3987).

- Fix `setup_annbatch` crashing when reading `var` names from h5ad files written by `anndata>=0.13` with `pandas>=3.0`, [\#3993](https://github.com/scverse/scvi-tools/pull/3993).

- Fix [`scvi.model.base.BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass")’s `view_registry` and `update_setup_method_args`, [\#3995](https://github.com/scverse/scvi-tools/pull/3995).

- Fix [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI") producing a `nan` ELBO with `protein_likelihood="beta"`when overlapping antibody panels are merged with `merge_batches()`. Masked entries are now substituted with a likelihood-safe value before scoring, see [\#4007](https://github.com/scverse/scvi-tools/pull/4007).

- Fix `cytovi.subsample()`’s `groupby` argument crashing on `pandas>=3.0`, Per-group sampling no longer depends on that internal index shape, [\#4012](https://github.com/scverse/scvi-tools/pull/4012).

#### Changed

- Use the fused implementation of `Adam` and `AdamW` in [`scvi.train.TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan") when the backend supports it. Pass `plan_kwargs={"fused_optimizer": False}` to restore the previous behaviour, [\#3998](https://github.com/scverse/scvi-tools/pull/3998).

- Restore `torch._dynamo.config.suppress_errors` once training ends instead of leaving it enabled for the rest of the process, and warn when `compile=True` silently fell back to eager, so a failed compilation is no longer indistinguishable from a successful one, [\#3998](https://github.com/scverse/scvi-tools/pull/3998).

- Updated dockerfile to py3.13, [\#3920](https://github.com/scverse/scvi-tools/pull/3920).

- Updated several github workflows with recent github actions modules, [\#3916](https://github.com/scverse/scvi-tools/pull/3916).

- Align the repository with the [scverse cookiecutter template](https://github.com/scverse/cookiecutter-scverse) v0.8.0 and track it via `.cruft.json`, so template updates arrive as automated pull requests, [\#3607](https://github.com/scverse/scvi-tools/pull/3607). Development, test and documentation dependencies moved from extras to [dependency groups](https://packaging.python.org/en/latest/specifications/dependency-groups/) (`dev`, `test`, `doc`), and every test suite is now defined as a `hatch` environment in `pyproject.toml` and invoked from CI through `hatch`.

#### Removed

- Removed the `tests`, `test`, `editing`, `dev`, `docs` and `docsbuild` extras in favour of the `dev`, `test` and `doc` dependency groups, [\#3607](https://github.com/scverse/scvi-tools/pull/3607).

### 1.5.0 (2026-07-08)

#### Added

- Add [scvi-tools MCP](https://scvi-tools-mcp.readthedocs.io/en/latest/index.html) package that gives any MCP-compatible LLM access to scvi-tools knowledge.

- Add [`AnnbatchDataModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnbatchDataModule.html#scvi.dataloaders.AnnbatchDataModule "scvi.dataloaders.AnnbatchDataModule") for out-of-core dataloading via `annbatch`, enabling memory-efficient training on large-scale datasets stored as sharded Zarr collections, with support for batch covariates, [\#3620](https://github.com/scverse/scvi-tools/pull/3620).

- Add support for rapids-singlecell, [\#3811](https://github.com/scverse/scvi-tools/pull/3811).

- Add [`scvi.external.DRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.DRVI.html#scvi.external.DRVI "scvi.external.DRVI") for unsupervised disentangled representation learning of single-cell omics, [\#3866](https://github.com/scverse/scvi-tools/pull/3866).

- Add [`scvi.external.JointEmbeddingSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.JointEmbeddingSCVI.html#scvi.external.JointEmbeddingSCVI "scvi.external.JointEmbeddingSCVI"), a self-supervised SCVI variant using binomial thinning and a cross-correlation objective (CCO) for robust embeddings, [\#3883](https://github.com/scverse/scvi-tools/pull/3883).

- Add [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI") KNN imputation backend option to be cuML, [\#3821](https://github.com/scverse/scvi-tools/pull/3821).

#### Fixed

- Fix list of metrics to be recorded in [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment"), [\#3816](https://github.com/scverse/scvi-tools/pull/3816).

- Fix [`scvi.external.RESOLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI "scvi.external.RESOLVI") preparing data for every load, [\#3887](https://github.com/scverse/scvi-tools/pull/3887).

- Fix scArches query mapping for models using a batch embedding, [\#3879](https://github.com/scverse/scvi-tools/pull/3879).

- Fix autotune CI installing a `setuptools` version that removed `pkg_resources`, breaking `hyperopt` imports; pin `setuptools>=77.0.3,<82`, [\#3909](https://github.com/scverse/scvi-tools/pull/3909).

#### Changed

- Changed [`scvi.external.Tangram`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.Tangram.html#scvi.external.Tangram "scvi.external.Tangram") backend to be in Pytorch, [\#3786](https://github.com/scverse/scvi-tools/pull/3786).

- Consolidate parts of the training and data loading between [`GIMVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI "scvi.external.GIMVI") and [`scvi.external.DIAGVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.DIAGVI.html#scvi.external.DIAGVI "scvi.external.DIAGVI"), [\#3830](https://github.com/scverse/scvi-tools/pull/3830).

- Support validation set in [`scvi.model.DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") training and raise clear errors for unsupported validation in [`scvi.external.RESOLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI "scvi.external.RESOLVI"), [\#3881](https://github.com/scverse/scvi-tools/pull/3881).

- Extract `_build_layer`, `_is_linear_layer`, `_apply_batch_norm`, and `_apply_layer` from [`FCLayers`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.FCLayers.html#scvi.nn.FCLayers "scvi.nn.FCLayers") as overridable methods for easier inheritance, [\#3880](https://github.com/scverse/scvi-tools/pull/3880).

#### Removed

- Removed Jax support from SCVI-Tools, [\#3786](https://github.com/scverse/scvi-tools/pull/3786).

## Version 1.4

### 1.4.3 (2026-05-12)

#### Added

- Add support for Python 3.14, [\#3563](https://github.com/scverse/scvi-tools/pull/3563).

- Add support for Pandas3, [\#3638](https://github.com/scverse/scvi-tools/pull/3638).

- Add [`scvi.external.DIAGVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.DIAGVI.html#scvi.external.DIAGVI "scvi.external.DIAGVI") for integrating unpaired single-cell datasets, [\#3575](https://github.com/scverse/scvi-tools/pull/3575).

- Add MuData support to [`scvi.external.TOTALANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.TOTALANVI.html#scvi.external.TOTALANVI "scvi.external.TOTALANVI") [\#3797](https://github.com/scverse/scvi-tools/pull/3797).

#### Fixed

- Fix PyTorch [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") to match JAX implementation architecture and work on GPU, [\#3749](https://github.com/scverse/scvi-tools/pull/3749).

- Fix [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") modality reordering in [`setup_mudata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI.setup_mudata "scvi.model.MULTIVI.setup_mudata") to avoid `AttributeError` when using mudata\>=0.3, where `MuData.mod` is read-only [\#3776](https://github.com/scverse/scvi-tools/pull/3776).

- Fix DE functionality in [`scvi.external.SysVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SysVI.html#scvi.external.SysVI "scvi.external.SysVI") [\#3783](https://github.com/scverse/scvi-tools/pull/3783).

#### Changed

- Update SCVI-Tools Hub models, [\#3733](https://github.com/scverse/scvi-tools/pull/3733).

#### Removed

- Removed grouped-label classification legacy code in [`scvi.model.SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), [`scvi.external.TOTALANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.TOTALANVI.html#scvi.external.TOTALANVI "scvi.external.TOTALANVI"), and [`scvi.external.METHYLANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.METHYLANVI.html#scvi.external.METHYLANVI "scvi.external.METHYLANVI"), [\#3805](https://github.com/scverse/scvi-tools/pull/3805).

### 1.4.2 (2026-02-26)

#### Added

- Add [`differential_abundance()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.differential_abundance "scvi.model.base.VAEMixin.differential_abundance") and [`get_aggregated_posterior()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.get_aggregated_posterior "scvi.model.base.VAEMixin.get_aggregated_posterior") functions to [`scvi.model.base.VAEMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin "scvi.model.base.VAEMixin"), [\#3618](https://github.com/scverse/scvi-tools/pull/3618)

- Added a flag to turn on or off Importance Sampling in [`scvi.external.RESOLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI "scvi.external.RESOLVI") [`differential_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI.differential_expression "scvi.external.RESOLVI.differential_expression"), [\#3708](https://github.com/scverse/scvi-tools/pull/3708).

- Add dispersion tests, including support for [`scvi.external.SCVIVA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCVIVA.html#scvi.external.SCVIVA "scvi.external.SCVIVA"), [\#3677](https://github.com/scverse/scvi-tools/pull/3677).

- Add support for running scVI-Tools on TPU, [\#3690](https://github.com/scverse/scvi-tools/pull/3690).

- Add support for logging validation metrics in MultiGPU, [\#3712](https://github.com/scverse/scvi-tools/pull/3712).

- Add Support for MLX backend for Apple silicon with model `scvi.model.mlxSCVI` [\#3598](https://github.com/scverse/scvi-tools/pull/3598).

- Add support for covariates and multiGPU in `scvi.model.JaxSCVI`, [\#3717](https://github.com/scverse/scvi-tools/pull/3717).

- Add support for size_factor in [`scvi.external.RESOLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI "scvi.external.RESOLVI"), [\#3701](https://github.com/scverse/scvi-tools/pull/3701).

#### Fixed

- Fix checkpointing for [`scvi.model.TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI"), [\#3651](https://github.com/scverse/scvi-tools/pull/3651).

- Fix Integrated Gradients gets cont and categ covs in the reverse order, [\#3660](https://github.com/scverse/scvi-tools/pull/3660).

- Fix minified adata load into non-minified model, [\#3691](https://github.com/scverse/scvi-tools/pull/3691).

#### Changed

- Change the use of Figshare as storage to SCVERSE S3, [\#3667](https://github.com/scverse/scvi-tools/pull/3667).

- Change explicit training configuration objects for scvi-tools, reducing reliance on loose kwargs and improving clarity across training APIs, [\#3666](https://github.com/scverse/scvi-tools/pull/3666).

- Change the default backend of [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") to torch instead of jax, [\#3717](https://github.com/scverse/scvi-tools/pull/3717).

#### Removed

- Removed all Jax tests from mandatory tests and put them under a special tag, [\#3703](https://github.com/scverse/scvi-tools/pull/3703).

### 1.4.1 (2025-12-10)

#### Added

- Add MLFlow support, [\#3573](https://github.com/scverse/scvi-tools/pull/3573).

- Add support for MuData during Ray autotune [\#3545](https://github.com/scverse/scvi-tools/pull/3545).

- Add `get_normalized_expression` function to `scvi.external.TorchMRVI`, [\#3579](https://github.com/scverse/scvi-tools/pull/3579).

- Add modality auto-ordering for mudata in [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#3622](https://github.com/scverse/scvi-tools/pull/3622) and fix DE.

#### Fixed

- Fix [`scvi.model.TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") convert_legacy_save function with updated model parameters [\#3561](https://github.com/scverse/scvi-tools/pull/3561).

- Fix configurable mdata filename for [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment"), [\#3580](https://github.com/scverse/scvi-tools/pull/3580).

- Fix inference on GPU for PyTorch implementation of [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI"), [\#3586](https://github.com/scverse/scvi-tools/pull/3586).

- Fix model loading and DE with labels in PyTorch implementation of [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI"), [\#3615](https://github.com/scverse/scvi-tools/pull/3615).

- Fix in non-multi-GPU training to have history in memory, and not on disk by default [\#3543](https://github.com/scverse/scvi-tools/pull/3543).

- Fix missing model history for multi-GPU training, and add an option to log on step [\#3516](https://github.com/scverse/scvi-tools/pull/3516).

- Fix external indices validation in [`scvi.dataloaders.SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders.SemiSupervisedDataSplitter") [\#3601](https://github.com/scverse/scvi-tools/pull/3601).

- Fix issues with hub model loaded from path during scarches query and model loaded with adata=None while adata not exists [\#3628](https://github.com/scverse/scvi-tools/pull/3628).

- Fix `batch_size` in [`scvi.external.ContrastiveVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.ContrastiveVI.html#scvi.external.ContrastiveVI "scvi.external.ContrastiveVI") data loader [\#3629](https://github.com/scverse/scvi-tools/pull/3629).

#### Changed

- Update model [`scvi.model.DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") with fine cell-type classifier [\#3380](https://github.com/scverse/scvi-tools/pull/3380).

#### Removed

- Removed graceful shutdown from Jupyter notebook, [\#3556](https://github.com/scverse/scvi-tools/pull/3556).

- Removed several [`SCBASSET`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCBASSET.html#scvi.external.SCBASSET "scvi.external.SCBASSET") tests that caused failure on GitHub actions, [\#3632](https://github.com/scverse/scvi-tools/pull/3632).

### 1.4.0 (2025-09-14)

#### Added

- Add a PyTorch implementation of [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") [\#3304](https://github.com/scverse/scvi-tools/pull/3304).

- Add checkpointing with [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment") [\#3452](https://github.com/scverse/scvi-tools/pull/3452).

- Add downstream analysis functions multi-GPU support [\#3443](https://github.com/scverse/scvi-tools/pull/3443).

- Add [`scvi.external.CYTOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CYTOVI.html#scvi.external.CYTOVI "scvi.external.CYTOVI") for dealing with cytometry data [\#3456](https://github.com/scverse/scvi-tools/pull/3456).

- Add scArches support for [`scvi.external.SCVIVA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCVIVA.html#scvi.external.SCVIVA "scvi.external.SCVIVA") [\#3494](https://github.com/scverse/scvi-tools/pull/3494).

- Add a backend parameter and make the class [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") a wrapper to the Jax or Torch implementations [\#3498](https://github.com/scverse/scvi-tools/pull/3498).

- Add Lightning checkpointing to trainer fit [\#3501](https://github.com/scverse/scvi-tools/pull/3501).

- Add MuData minification option to [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#3039](https://github.com/scverse/scvi-tools/pull/3039).

- Add solver parameter for SVD stability in [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment") [\#3524](https://github.com/scverse/scvi-tools/pull/3524).

#### Fixed

- Fix library size calculation in [`scvi.model.TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") [\#3452](https://github.com/scverse/scvi-tools/pull/3452).

- Fix scArches surgery in [`scvi.external.SysVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SysVI.html#scvi.external.SysVI "scvi.external.SysVI") [\#3466](https://github.com/scverse/scvi-tools/pull/3466).

- Fix VAE load size mismatch when using extra covariates with custom datamodule [\#3461](https://github.com/scverse/scvi-tools/pull/3461).

- Fix [`POISSONVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.POISSONVI.html#scvi.external.POISSONVI "scvi.external.POISSONVI") differential_accessibility [\#3473](https://github.com/scverse/scvi-tools/pull/3473).

#### Changed

- Made the Jax dependency optional in scvi-tools [\#3426](https://github.com/scverse/scvi-tools/pull/3426).

#### Removed

- Remove the support for Python 3.10, [\#3441](https://github.com/scverse/scvi-tools/pull/3441).

- Remove the support for setup_anndata in [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI"), [\#3486](https://github.com/scverse/scvi-tools/pull/3486).

## Version 1.3

### 1.3.3 (2025-07-23)

#### Added

- Add support for using AnnCollection [`scvi.dataloaders.CollectionAdapter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.CollectionAdapter.html#scvi.dataloaders.CollectionAdapter "scvi.dataloaders.CollectionAdapter") dataloader for [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") and [`scvi.model.SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), [\#3362](https://github.com/scverse/scvi-tools/pull/3362).

#### Fixed

- Add a fix to [`differential_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.differential_expression "scvi.model.SCVI.differential_expression"), [\#3418](https://github.com/scverse/scvi-tools/pull/3418).

- Add [`scvi.module.base.SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base.SupervisedModuleClass") to the classifier, [\#3430](https://github.com/scverse/scvi-tools/pull/3430).

#### Changed

- Temporarily pinned the Jax version to \<0.7.0 to be able to install numpyro.

#### Removed

- Removed a bad legacy code in [`scvi.model.base.ArchesMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.ArchesMixin.html#scvi.model.base.ArchesMixin "scvi.model.base.ArchesMixin"), [\#3417](https://github.com/scverse/scvi-tools/pull/3417).

- Removed Deprecated `scvi.train.SaveBestState` from code [\#3420](https://github.com/scverse/scvi-tools/pull/3420).

### 1.3.2 (2025-06-22)

#### Added

- Added posterior predictive samples batch projection. [\#3369](https://github.com/scverse/scvi-tools/pull/3369).

- Added getting protein probabilities in [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#3341](https://github.com/scverse/scvi-tools/pull/3341).

- Add [`scvi.external.SCVIVA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCVIVA.html#scvi.external.SCVIVA "scvi.external.SCVIVA") for representation of cells and their environments in spatial transcriptomics [\#3172](https://github.com/scverse/scvi-tools/pull/3172).

- Add support for Python 3.13 [\#3247](https://github.com/scverse/scvi-tools/pull/3247).

#### Fixed

- Fix bug in [`scvi.external.TOTALANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.TOTALANVI.html#scvi.external.TOTALANVI "scvi.external.TOTALANVI") scArches [\#3355](https://github.com/scverse/scvi-tools/pull/3355).

- Fix bug in [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") downstream analysis use of external adata [\#3324](https://github.com/scverse/scvi-tools/pull/3324).

- Fix bug in perplexity calculation in [`scvi.model.AmortizedLDA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AmortizedLDA.html#scvi.model.AmortizedLDA "scvi.model.AmortizedLDA") [\#3373](https://github.com/scverse/scvi-tools/pull/3373).

#### Changed

- Update Read the Docs tutorials with one main preprocessing tutorial [\#3363](https://github.com/scverse/scvi-tools/pull/3363).

#### Removed

- Removed default arguments from test function parameters due to ruff pre-commit v0.12.0 with PT028 rule [\#3393](https://github.com/scverse/scvi-tools/pull/3393).

### 1.3.1 (2025-05-15)

#### Added

- Add [`scvi.external.METHYLANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.METHYLANVI.html#scvi.external.METHYLANVI "scvi.external.METHYLANVI") for modeling methylation-labeled data from single-cell bisulfite sequencing (scBS-seq) [\#3066](https://github.com/scverse/scvi-tools/pull/3066).

- Add supervised module class [`scvi.module.base.SupervisedModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.SupervisedModuleClass.html#scvi.module.base.SupervisedModuleClass "scvi.module.base.SupervisedModuleClass") [\#3237](https://github.com/scverse/scvi-tools/pull/3237).

- Add `get_normalized` model property for any generative model, and change `get_accessibility_estimates` to `get_normalized_accessibility` where needed [\#3238](https://github.com/scverse/scvi-tools/pull/3238)

- Add [`scvi.external.TOTALANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.TOTALANVI.html#scvi.external.TOTALANVI "scvi.external.TOTALANVI") for modeling single-cell RNA and CITE-seq protein data that integrates semi-supervised cell type annotations to jointly infer both protein expression and cell states [\#3259](https://github.com/scverse/scvi-tools/pull/3259)

- Add Custom Dataloaders registry support [\#2932](https://github.com/scverse/scvi-tools/pull/2932)

- Add support for using Census and LaminAI custom dataloaders for [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") and [`scvi.model.SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") [\#2932](https://github.com/scverse/scvi-tools/pull/2932)

- Add early stopping KL warmup steps [\#3262](https://github.com/scverse/scvi-tools/pull/3262)

- Add a minification option to [`LinearSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.LinearSCVI.html#scvi.model.LinearSCVI "scvi.model.LinearSCVI") [\#3294](https://github.com/scverse/scvi-tools/pull/3294)

- Update the Read the Docs tutorials index page with interactive, filterable options [\#3276](https://github.com/scverse/scvi-tools/pull/3276)

#### Fixed

- Handle missing `monitor` during early stopping [\#3226](https://github.com/scverse/scvi-tools/pull/3226)

- Fix a bug in [`scvi.external.SysVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SysVI.html#scvi.external.SysVI "scvi.external.SysVI") `get_normalized_expression` [\#3255](https://github.com/scverse/scvi-tools/pull/3255)

- Add support for Integrated Gradients for multimodal models [\#3264](https://github.com/scverse/scvi-tools/pull/3264)

- Fix a bug in resolVI `get_normalized_expression` [\#3308](https://github.com/scverse/scvi-tools/pull/3308)

- Fix a bug in resolVI gene-assay dispersion [\#3308](https://github.com/scverse/scvi-tools/pull/3308)

#### Changed

- Updated Scvi-Tools AWS hub to Weizmann instead of Berkeley. [\#3246](https://github.com/scverse/scvi-tools/pull/3246).

- Updated resolVI to use rapids-singlecell. [\#3308](https://github.com/scverse/scvi-tools/pull/3308).

#### Removed

- Removed Jax version constraint for mrVI training. [\#3309](https://github.com/scverse/scvi-tools/pull/3309).

### 1.3.0 (2025-02-28)

#### Added

- Add [`scvi.external.Decipher`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.Decipher.html#scvi.external.Decipher "scvi.external.Decipher") for dimensionality reduction and interpretable representation learning in single-cell RNA sequencing data [\#3015](https://github.com/scverse/scvi-tools/pull/3015), [\#3091](https://github.com/scverse/scvi-tools/pull/3091).

- Add multiGPU support for [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI"), [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), [`CondSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI "scvi.model.CondSCVI") and [`LinearSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.LinearSCVI.html#scvi.model.LinearSCVI "scvi.model.LinearSCVI"), [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI"), [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") and [`PEAKVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI "scvi.model.PEAKVI"). [\#3125](https://github.com/scverse/scvi-tools/pull/3125).

- Add an exception callback to [`scvi.train._callbacks.SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train._callbacks.SaveCheckpoint") in order to save optimal model during training, in case of failure because of Nan’s in gradients. [\#3159](https://github.com/scverse/scvi-tools/pull/3159).

- Add [`get_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.get_normalized_expression "scvi.model.SCVI.get_normalized_expression") for models: [`PEAKVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI "scvi.model.PEAKVI"), [`POISSONVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.POISSONVI.html#scvi.external.POISSONVI "scvi.external.POISSONVI"), [`CondSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI "scvi.model.CondSCVI"), [`AUTOZI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AUTOZI.html#scvi.model.AUTOZI "scvi.model.AUTOZI"), [`CellAssign`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CellAssign.html#scvi.external.CellAssign "scvi.external.CellAssign") and [`GIMVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI "scvi.external.GIMVI"). [\#3121](https://github.com/scverse/scvi-tools/pull/3121).

- Add [`scvi.external.RESOLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RESOLVI.html#scvi.external.RESOLVI "scvi.external.RESOLVI") for bias correction in single-cell resolved spatial transcriptomics [\#3144](https://github.com/scverse/scvi-tools/pull/3144).

- Add semisupervised training mixin class [`scvi.model.base.SemisupervisedTrainingMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.SemisupervisedTrainingMixin.html#scvi.model.base.SemisupervisedTrainingMixin "scvi.model.base.SemisupervisedTrainingMixin"). [\#3164](https://github.com/scverse/scvi-tools/pull/3164).

- Add scib-metrics support for [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment") and [`scvi.train._callbacks.ScibCallback`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ScibCallback.html#scvi.train.ScibCallback "scvi.train._callbacks.ScibCallback") for autotune for scib metrics [\#3168](https://github.com/scverse/scvi-tools/pull/3168).

- Add Support of dask arrays in AnnTorchDataset. [\#3193](https://github.com/scverse/scvi-tools/pull/3193).

- Add a common use cases section in the docs’ user guide. [\#3200](https://github.com/scverse/scvi-tools/pull/3200).

- Add [`scvi.external.SysVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SysVI.html#scvi.external.SysVI "scvi.external.SysVI") for cycle consistency loss and VampPrior [\#3195](https://github.com/scverse/scvi-tools/pull/3195).

#### Fixed

- Fixed bug in distributed [`scvi.dataloaders.ConcatDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.ConcatDataLoader.html#scvi.dataloaders.ConcatDataLoader "scvi.dataloaders.ConcatDataLoader") [\#3053](https://github.com/scverse/scvi-tools/pull/3053).

- Fixed bug when loading Pyro-based models and scArches support for Pyro [\#3138](https://github.com/scverse/scvi-tools/pull/3138)

- Fixed a disable vmap in [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") for large sample sizes to avoid out-of-memory errors. Store distance matrices as a numpy array in xarray to reduce memory usage [\#3146](https://github.com/scverse/scvi-tools/pull/3146).

- Fixed [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") MixtureSameFamily log probability calculation [\#3189](https://github.com/scverse/scvi-tools/pull/3189).

#### Changed

- Updated the CI workflow with multiGPU tests [\#3053](https://github.com/scverse/scvi-tools/pull/3053).

- Set `mode="change"` as default DE method. Compute positive and negative LFC separately by default (`test_mode="three"`). Corrected computation of pseudocounts and make if default to add a pseudocounts for genes not expressed (`pseudocount=None`). According to Eq. Ten of Boyeau *et al.*, *PNAS* 2023 [\#2826](https://github.com/scverse/scvi-tools/pull/2826)

#### Removed

## Version 1.2

### 1.2.2 (2024-12-31)

#### Added

- Add MuData Minification option to [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") [\#3061](https://github.com/scverse/scvi-tools/pull/3061).

- Add Support for MPS usage in Mac [\#3100](https://github.com/scverse/scvi-tools/pull/3100).

- Add support for torch compile before train (EXPERIMENTAL) [\#2931](https://github.com/scverse/scvi-tools/pull/2931).

- Add support for Numpy 2.0 [\#2842](https://github.com/scverse/scvi-tools/pull/2842).

- Changed scvi-hub ModelCard and add criticism metrics to the card [\#3078](https://github.com/scverse/scvi-tools/pull/3078).

- MuData support for [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") via the method [`setup_mudata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI.setup_mudata "scvi.model.MULTIVI.setup_mudata") [\#3038](https://github.com/scverse/scvi-tools/pull/3038).

#### Fixed

- Fixed batch_size pop to get in [`scvi.dataloaders.DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter") [\#3128](https://github.com/scverse/scvi-tools/pull/3128).

#### Changed

- Updated the CI workflow with internet, private and optional tests [\#3082](https://github.com/scverse/scvi-tools/pull/3082).

- Changed loompy stored files to anndata [\#2842](https://github.com/scverse/scvi-tools/pull/2842).

- Address AnnData \>= 0.11 deprecation warning for `anndata.experimental` by replacing instances to `anndata.abc` and `anndata.io` [\#3085](https://github.com/scverse/scvi-tools/pull/3085).

#### Removed

- Removed the support for loompy and local mde function [\#2842](https://github.com/scverse/scvi-tools/pull/2842).

### 1.2.1 (2024-12-04)

#### Added

- Added adaptive handling for last training minibatch of 1–2 cells in case of `datasplitter_kwargs={"drop_last": False}` and `train_size = None` by moving them into the validation set, if available. [\#3036](https://github.com/scverse/scvi-tools/pull/3036).

- Add `batch_key` and `labels_key` to [`scvi.external.SCAR.setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCAR.html#scvi.external.SCAR.setup_anndata "scvi.external.SCAR.setup_anndata"). [\#3045](https://github.com/scverse/scvi-tools/pull/3045).

- Implemented variance of ZINB distribution. [\#3044](https://github.com/scverse/scvi-tools/pull/3044).

- Support for minified mode while retaining counts to skip the encoder.

- New Training plan argument `update_only_decoder` to use stored latent codes and skip training of the encoder.

- Refactored code for minified models. [\#2883](https://github.com/scverse/scvi-tools/pull/2883).

- Add [`scvi.external.METHYLVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.METHYLVI.html#scvi.external.METHYLVI "scvi.external.METHYLVI") for modeling methylation data from single-cell bisulfite sequencing (scBS-seq) experiments [\#2834](https://github.com/scverse/scvi-tools/pull/2834).

#### Fixed

- Breaking Change: Fix `get_outlier_cell_sample_pairs` function in [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") to correctly compute the maximum log-density across in-sample cells rather than the aggregated posterior log-density [\#3007](https://github.com/scverse/scvi-tools/pull/3007).

- Fix references to `scvi.external` in [`scvi.external.SCAR.setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCAR.html#scvi.external.SCAR.setup_anndata "scvi.external.SCAR.setup_anndata").

- Fix gimVI to append mini batches first into CPU during get_imputed and get_latent operations [\#3058](https://github.com/scverse/scvi-tools/pull/3058).

#### Changed

#### Removed

### 1.2.0 (2024-09-26)

#### Added

- Add support for Python 3.12 [\#2966](https://github.com/scverse/scvi-tools/pull/2966).

- Add support for categorial covariates in scArches in [`scvi.model.base.ArchesMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.ArchesMixin.html#scvi.model.base.ArchesMixin "scvi.model.base.ArchesMixin") [\#2936](https://github.com/scverse/scvi-tools/pull/2936).

- Add assertion error in cellAssign for checking duplicates in celltype markers [\#2951](https://github.com/scverse/scvi-tools/pull/2951).

- Add [`scvi.external.POISSONVI.get_region_factors()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.POISSONVI.html#scvi.external.POISSONVI.get_region_factors "scvi.external.POISSONVI.get_region_factors") [\#2940](https://github.com/scverse/scvi-tools/pull/2940).

- `scvi.settings.dl_persistent_workers` allows using persistent workers in [`scvi.dataloaders.AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader") [\#2924](https://github.com/scverse/scvi-tools/pull/2924).

- Add option for using external indexes in data splitting classes that are under `scvi.dataloaders` by passing `external_indexing=list[train_idx,valid_idx,test_idx]` as well as in all models available [\#2902](https://github.com/scverse/scvi-tools/pull/2902).

- Add warning if creating data splits in `scvi.dataloaders` that create last batch with less than 3 cells [\#2916](https://github.com/scverse/scvi-tools/pull/2916).

- Add new experimental functional API for hyperparameter tuning with [`scvi.autotune.run_autotune()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.run_autotune.html#scvi.autotune.run_autotune "scvi.autotune.run_autotune") and [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment") to replace `scvi.autotune.ModelTuner`, `scvi.autotune.TunerManager`, and `scvi.autotune.TuneAnalysis` [\#2561](https://github.com/scverse/scvi-tools/pull/2561).

- Add experimental class [`scvi.nn.Embedding`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Embedding.html#scvi.nn.Embedding "scvi.nn.Embedding") implementing methods for extending embeddings [\#2574](https://github.com/scverse/scvi-tools/pull/2574).

- Add experimental support for representing batches with continuously valued embeddings by passing in `batch_representation="embedding"` to [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") [\#2576](https://github.com/scverse/scvi-tools/pull/2576).

- Add experimental mixin classes [`scvi.model.base.EmbeddingMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.EmbeddingMixin.html#scvi.model.base.EmbeddingMixin "scvi.model.base.EmbeddingMixin") and [`scvi.module.base.EmbeddingModuleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.EmbeddingModuleMixin.html#scvi.module.base.EmbeddingModuleMixin "scvi.module.base.EmbeddingModuleMixin") [\#2576](https://github.com/scverse/scvi-tools/pull/2576).

- Add the option to generate synthetic spatial coordinates in [`scvi.data.synthetic_iid()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html#scvi.data.synthetic_iid "scvi.data.synthetic_iid") with argument `generate_coordinates` [\#2603](https://github.com/scverse/scvi-tools/pull/2603).

- Add experimental support for using custom [`lightning.pytorch.core.LightningDataModule`](https://lightning.ai/docs/pytorch/stable/optional-api/api/lightning.pytorch.core.LightningDataModule#lightning.pytorch.core.LightningDataModule "(in PyTorch Lightning v2.6.6)")s in [`scvi.autotune.run_autotune()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.run_autotune.html#scvi.autotune.run_autotune "scvi.autotune.run_autotune") [\#2605](https://github.com/scverse/scvi-tools/pull/2605).

- Add [`scvi.external.VELOVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.VELOVI.html#scvi.external.VELOVI "scvi.external.VELOVI") for RNA velocity estimation using variational inference [\#2611](https://github.com/scverse/scvi-tools/pull/2611).

- Add `unsigned` argument to [`scvi.hub.HubModel.pull_from_s3()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.pull_from_s3 "scvi.hub.HubModel.pull_from_s3") to allow for unsigned downloads of models from AWS S3 [\#2615](https://github.com/scverse/scvi-tools/pull/2615).

- Add support for `batch_key` in [`scvi.model.CondSCVI.setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI.setup_anndata "scvi.model.CondSCVI.setup_anndata") [\#2626](https://github.com/scverse/scvi-tools/pull/2626).

- Add support for [`scvi.model.base.RNASeqMixin()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin") in [`scvi.model.CondSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI "scvi.model.CondSCVI") [\#2915](https://github.com/scverse/scvi-tools/pull/2915).

- Add `load_best_on_end` argument to [`scvi.train.SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") to load the best model state at the end of training [\#2672](https://github.com/scverse/scvi-tools/pull/2672).

- Add experimental class [`scvi.distributions.BetaBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.BetaBinomial.html#scvi.distributions.BetaBinomial "scvi.distributions.BetaBinomial") implementing the Beta-Binomial distribution with mean-dispersion parameterization for modeling scBS-seq methylation data [\#2692](https://github.com/scverse/scvi-tools/pull/2692).

- Add support for custom dataloaders in [`scvi.model.base.VAEMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin "scvi.model.base.VAEMixin") methods by specifying the `dataloader` argument [\#2748](https://github.com/scverse/scvi-tools/pull/2748).

- Add the option to use a normal distribution in the generative model of [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") by passing in `gene_likelihood="normal"` [\#2780](https://github.com/scverse/scvi-tools/pull/2780).

- Add [`scvi.external.MRVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI "scvi.external.MRVI") for modeling sample-level heterogeneity in single-cell RNA-seq data [\#2756](https://github.com/scverse/scvi-tools/pull/2756).

- Add support for reference mapping with [`mudata.MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") models to [`scvi.model.base.ArchesMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.ArchesMixin.html#scvi.model.base.ArchesMixin "scvi.model.base.ArchesMixin") [\#2578](https://github.com/scverse/scvi-tools/pull/2578).

- Add argument `return_mean` to [`scvi.model.base.VAEMixin.get_reconstruction_error()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.get_reconstruction_error "scvi.model.base.VAEMixin.get_reconstruction_error") and [`scvi.model.base.VAEMixin.get_elbo()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.get_elbo "scvi.model.base.VAEMixin.get_elbo") to allow computation without averaging across cells [\#2362](https://github.com/scverse/scvi-tools/pull/2362).

- Add support for setting `weights="importance"` in [`scvi.model.SCANVI.differential_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.differential_expression "scvi.model.SCANVI.differential_expression") [\#2362](https://github.com/scverse/scvi-tools/pull/2362).

#### Changed

- Deprecate [`scvi.data.cellxgene()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.cellxgene.html#scvi.data.cellxgene "scvi.data.cellxgene"), to be removed in v1.3. Please directly use the [cellxgene-census](https://chanzuckerberg.github.io/cellxgene-census/) instead [\#2542](https://github.com/scverse/scvi-tools/pull/2542).

- Deprecate [`scvi.nn.one_hot()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.one_hot.html#scvi.nn.one_hot "scvi.nn.one_hot"), to be removed in v1.3. Please directly use the `one_hot` function in PyTorch instead [\#2608](https://github.com/scverse/scvi-tools/pull/2608).

- Deprecate `scvi.train.SaveBestState`, to be removed in v1.3. Please use [`scvi.train.SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") instead [\#2673](https://github.com/scverse/scvi-tools/pull/2673).

- Deprecate `save_best` argument in [`scvi.model.PEAKVI.train()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI.train "scvi.model.PEAKVI.train") and [`scvi.model.MULTIVI.train()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI.train "scvi.model.MULTIVI.train"), to be removed in v1.3. Please pass in `enable_checkpointing` or specify a custom checkpointing procedure with [`scvi.train.SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") instead [\#2673](https://github.com/scverse/scvi-tools/pull/2673).

- Move `scvi.model.base._utils._load_legacy_saved_files` to `scvi.model.base._save_load._load_legacy_saved_files` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._load_saved_files` to `scvi.model.base._save_load._load_saved_files` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._initialize_model` to `scvi.model.base._save_load._initialize_model` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._validate_var_names` to `scvi.model.base._save_load._validate_var_names` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._prepare_obs` to `scvi.model.base._de_core._prepare_obs` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._de_core` to `scvi.model.base._de_core._de_core` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- Move `scvi.model.base._utils._fdr_de_prediction` to `scvi.model.base._de_core_._fdr_de_prediction` [\#2731](https://github.com/scverse/scvi-tools/pull/2731).

- [`scvi.data.synthetic_iid()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html#scvi.data.synthetic_iid "scvi.data.synthetic_iid") now generates unique variable names for protein and accessibility data [\#2739](https://github.com/scverse/scvi-tools/pull/2739).

- The `data_module` argument in [`scvi.model.base.UnsupervisedTrainingMixin.train()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.UnsupervisedTrainingMixin.html#scvi.model.base.UnsupervisedTrainingMixin.train "scvi.model.base.UnsupervisedTrainingMixin.train") has been renamed to `datamodule` for consistency [\#2749](https://github.com/scverse/scvi-tools/pull/2749).

- Change the default saving method of variable names for [`mudata.MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") based models (*e.g.* [`scvi.model.TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI")) to a dictionary of per-mod variable names instead of a concatenated array of all variable names. Users may replicate the previous behavior by passing in `legacy_mudata_format=True` to [`scvi.model.base.BaseModelClass.save()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.save "scvi.model.base.BaseModelClass.save") [\#2769](https://github.com/scverse/scvi-tools/pull/2769).

- Changed internal activation function in [`scvi.nn.DecoderTOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.DecoderTOTALVI.html#scvi.nn.DecoderTOTALVI "scvi.nn.DecoderTOTALVI") to Softplus to increase numerical stability. This is the new default for new models. Previously trained models will be loaded with exponential activation function [\#2913](https://github.com/scverse/scvi-tools/pull/2913).

#### Fixed

- Fix logging of accuracy for cases with one sample per class in scANVI [\#2938](https://github.com/scverse/scvi-tools/pull/2938).

- Disable adversarial classifier if training with a single batch. Previously this raised a None error [\#2914](https://github.com/scverse/scvi-tools/pull/2914).

- [`get_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.get_normalized_expression "scvi.model.SCVI.get_normalized_expression") fixed for Poisson distribution and Negative Binomial with latent_library_size [\#2915](https://github.com/scverse/scvi-tools/pull/2915).

- Fix [`scvi.module.VAE.marginal_ll()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.marginal_ll "scvi.module.VAE.marginal_ll") when `n_mc_samples_per_pass=1` [\#2362](https://github.com/scverse/scvi-tools/pull/2362).

- [`scvi.module.VAE.marginal_ll()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.marginal_ll "scvi.module.VAE.marginal_ll") when `n_mc_samples_per_pass=1` [\#2362](https://github.com/scverse/scvi-tools/pull/2362).

- Enable the option to drop_last minibatch during training by `datasplitter_kwargs={"drop_last": True}` [\#2926](https://github.com/scverse/scvi-tools/pull/2926).

- Fix JAX to be deterministic on CUDA when seed is manually set [\#2923](https://github.com/scverse/scvi-tools/pull/2923).

#### Removed

- Remove `scvi.autotune.ModelTuner`, `scvi.autotune.TunerManager`, and `scvi.autotune.TuneAnalysis` in favor of new experimental functional API with [`scvi.autotune.run_autotune()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.run_autotune.html#scvi.autotune.run_autotune "scvi.autotune.run_autotune") and [`scvi.autotune.AutotuneExperiment`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.autotune.AutotuneExperiment.html#scvi.autotune.AutotuneExperiment "scvi.autotune.AutotuneExperiment") [\#2561](https://github.com/scverse/scvi-tools/pull/2561).

- Remove `feed_labels` argument and corresponding code paths in [`scvi.module.SCANVAE.loss()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.SCANVAE.html#scvi.module.SCANVAE.loss "scvi.module.SCANVAE.loss") [\#2644](https://github.com/scverse/scvi-tools/pull/2644).

- Remove `scvi.train._callbacks.MetricsCallback` and argument `additional_val_metrics` in [`scvi.train.Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer") [\#2646](https://github.com/scverse/scvi-tools/pull/2646).

## Version 1.1

### 1.1.6 (2024-08-19)

#### Fixed

- Breaking change: In `scvi.autotune._manager` we changed the parameter in RunConfig from `local_dir` to `storage_path` see issue `2908` [\#2689](https://github.com/scverse/scvi-tools/pull/2689).

### 1.1.5 (2024-06-30)

### 1.1.4 (2024-06-30)

#### Added

- Add argument `return_logits` to [`scvi.external.SOLO.predict()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO.predict "scvi.external.SOLO.predict") that allows returning logits instead of probabilities when passing in `soft=True` to replicate the buggy behavior previous to v1.1.3 [\#2870](https://github.com/scverse/scvi-tools/pull/2870).

### 1.1.3 (2024-06-26)

#### Fixed

- Breaking change: Fix [`scvi.external.SOLO.predict()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO.predict "scvi.external.SOLO.predict") to correctly return probabilities instead of logits when passing in `soft=True` (the default option) [\#2689](https://github.com/scverse/scvi-tools/pull/2689).

- Breaking change: Fix [`scvi.dataloaders.SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders.SemiSupervisedDataSplitter") to properly sample unlabeled observations without replacement [\#2816](https://github.com/scverse/scvi-tools/pull/2816).

### 1.1.2 (2024-03-01)

#### Changed

- Address AnnData \>= 0.10 deprecation warning for `anndata.read` by replacing instances with `anndata.read_h5ad` [\#2531](https://github.com/scverse/scvi-tools/pull/2531).

- Address AnnData \>= 0.10 deprecation warning for `anndata._core.sparse_dataset.SparseDataset` by replacing instances with [`anndata.abc.CSCDataset`](https://anndata.scverse.org/en/stable/generated/anndata.abc.CSCDataset.html#anndata.abc.CSCDataset "(in anndata v0.14.0)") and [`anndata.abc.CSRDataset`](https://anndata.scverse.org/en/stable/generated/anndata.abc.CSRDataset.html#anndata.abc.CSRDataset "(in anndata v0.14.0)") [\#2531](https://github.com/scverse/scvi-tools/pull/2531).

### 1.1.1 (2024-02-19)

#### Fixed

- Correctly apply non-default user parameters in [`scvi.external.POISSONVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.POISSONVI.html#scvi.external.POISSONVI "scvi.external.POISSONVI") [\#2522](https://github.com/scverse/scvi-tools/pull/2522).

### 1.1.0 (2024-02-13)

#### Added

- Add [`scvi.external.ContrastiveVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.ContrastiveVI.html#scvi.external.ContrastiveVI "scvi.external.ContrastiveVI") for contrastiveVI [\#2242](https://github.com/scverse/scvi-tools/pull/2242).

- Add [`scvi.dataloaders.BatchDistributedSampler`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.BatchDistributedSampler.html#scvi.dataloaders.BatchDistributedSampler "scvi.dataloaders.BatchDistributedSampler") for distributed training [\#2102](https://github.com/scverse/scvi-tools/pull/2102).

- Add `additional_val_metrics` argument to [`scvi.train.Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer"), allowing to specify additional metrics to compute and log during the validation loop using `scvi.train._callbacks.MetricsCallback` [\#2136](https://github.com/scverse/scvi-tools/pull/2136).

- Expose `accelerator` and `device` arguments in [`scvi.hub.HubModel.load_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.load_model "scvi.hub.HubModel.load_model") `pr`{2166}.

- Add `load_sparse_tensor` argument in [`scvi.data.AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data.AnnTorchDataset") for directly loading SciPy CSR and CSC data structures to their PyTorch counterparts, leading to faster data loading depending on the sparsity of the data [\#2158](https://github.com/scverse/scvi-tools/pull/2158).

- Add per-group LFC information to [`scvi.criticism.PosteriorPredictiveCheck.differential_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html#scvi.criticism.PosteriorPredictiveCheck.differential_expression "scvi.criticism.PosteriorPredictiveCheck.differential_expression"). `metrics["diff_exp"]` is now a dictionary where `summary` stores the summary dataframe, and `lfc_per_model_per_group` stores the per-group LFC [\#2173](https://github.com/scverse/scvi-tools/pull/2173).

- Expose `torch.save` keyword arguments in [`scvi.model.base.BaseModelClass.save`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.save "scvi.model.base.BaseModelClass.save") and [`scvi.external.GIMVI.save`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI.save "scvi.external.GIMVI.save") [\#2200](https://github.com/scverse/scvi-tools/pull/2200).

- Add `model_kwargs` and `train_kwargs` arguments to `scvi.autotune.ModelTuner.fit` [\#2203](https://github.com/scverse/scvi-tools/pull/2203).

- Add `datasplitter_kwargs` to model `train` methods [\#2204](https://github.com/scverse/scvi-tools/pull/2204).

- Add `use_posterior_mean` argument to [`scvi.model.SCANVI.predict()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.predict "scvi.model.SCANVI.predict") for stochastic prediction of cell type labels [\#2224](https://github.com/scverse/scvi-tools/pull/2224).

- Add support for Python 3.10+ type annotations in `scvi.autotune.ModelTuner` [\#2239](https://github.com/scverse/scvi-tools/pull/2239).

- Add the option to log device statistics in `scvi.autotune.ModelTuner.fit` with argument `monitor_device_stats` [\#2260](https://github.com/scverse/scvi-tools/pull/2260).

- Add the option to pass in a random seed to `scvi.autotune.ModelTuner.fit` with argument `seed` [\#2260](https://github.com/scverse/scvi-tools/pull/2260).

- Automatically log the learning rate when `reduce_lr_on_plateau=True` in training plans [\#2280](https://github.com/scverse/scvi-tools/pull/2280).

- Add [`scvi.external.POISSONVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.POISSONVI.html#scvi.external.POISSONVI "scvi.external.POISSONVI") to model scATAC-seq fragment counts with a Poisson distribution [\#2249](https://github.com/scverse/scvi-tools/pull/2249)

- [`scvi.train.SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan") now logs the classifier calibration error [\#2299](https://github.com/scverse/scvi-tools/pull/2299).

- Passing `enable_checkpointing=True` into `train` methods is now compatible with our model saves. Additional options can be specified by initializing with [`scvi.train.SaveCheckpoint`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SaveCheckpoint.html#scvi.train.SaveCheckpoint "scvi.train.SaveCheckpoint") [\#2317](https://github.com/scverse/scvi-tools/pull/2317).

- `scvi.settings.dl_num_workers` is now correctly applied as the default `num_workers` in [`scvi.dataloaders.AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader") [\#2322](https://github.com/scverse/scvi-tools/pull/2322).

- Passing in `indices` to [`scvi.criticism.PosteriorPredictiveCheck`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html#scvi.criticism.PosteriorPredictiveCheck "scvi.criticism.PosteriorPredictiveCheck") allows for running metrics on a subset of the data [\#2361](https://github.com/scverse/scvi-tools/pull/2361).

- Add `seed` argument to `scvi.model.utils.mde` for reproducibility [\#2373](https://github.com/scverse/scvi-tools/pull/2373).

- Add [`scvi.hub.HubModel.save()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.save "scvi.hub.HubModel.save") and [`scvi.hub.HubMetadata.save()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata.save "scvi.hub.HubMetadata.save") [\#2382](https://github.com/scverse/scvi-tools/pull/2382).

- Add support for Optax 0.1.8 by renaming instances of `optax.additive_weight_decay` to `optax.add_weight_decay` [\#2396](https://github.com/scverse/scvi-tools/pull/2396).

- Add support for hosting [`scvi.hub.HubModel`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel "scvi.hub.HubModel") on AWS S3 via [`scvi.hub.HubModel.pull_from_s3()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.pull_from_s3 "scvi.hub.HubModel.pull_from_s3") and [`scvi.hub.HubModel.push_to_s3()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel.push_to_s3 "scvi.hub.HubModel.push_to_s3") [\#2378](https://github.com/scverse/scvi-tools/pull/2378).

- Add a clearer error message for [`scvi.data.poisson_gene_selection()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.poisson_gene_selection.html#scvi.data.poisson_gene_selection "scvi.data.poisson_gene_selection") when input data does not contain raw counts [\#2422](https://github.com/scverse/scvi-tools/pull/2422).

- Add API for using custom dataloaders with [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") by making `adata` argument optional on initialization and adding optional argument `data_module` to [`scvi.model.base.UnsupervisedTrainingMixin.train()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.UnsupervisedTrainingMixin.html#scvi.model.base.UnsupervisedTrainingMixin.train "scvi.model.base.UnsupervisedTrainingMixin.train") [\#2467](https://github.com/scverse/scvi-tools/pull/2467).

- Add support for Ray 2.8–2.9 in `scvi.autotune.ModelTuner` [\#2478](https://github.com/scverse/scvi-tools/pull/2478).

#### Fixed

- Fix bug where `n_hidden` was not being passed into [`scvi.nn.Encoder`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.nn.Encoder.html#scvi.nn.Encoder "scvi.nn.Encoder") in [`scvi.model.AmortizedLDA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AmortizedLDA.html#scvi.model.AmortizedLDA "scvi.model.AmortizedLDA") [\#2229](https://github.com/scverse/scvi-tools/pull/2229)

- Fix bug in [`scvi.module.SCANVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.SCANVAE.html#scvi.module.SCANVAE "scvi.module.SCANVAE") where classifier probabilities were interpreted as logits. This is backwards compatible as loading older models will use the old code path [\#2301](https://github.com/scverse/scvi-tools/pull/2301).

- Fix bug in [`scvi.external.GIMVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI "scvi.external.GIMVI") where `batch_size` was not properly used in inference methods [\#2366](https://github.com/scverse/scvi-tools/pull/2366).

- Fix error message formatting in [`scvi.data.fields.LayerField.transfer_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.LayerField.html#scvi.data.fields.LayerField.transfer_field "scvi.data.fields.LayerField.transfer_field") [\#2368](https://github.com/scverse/scvi-tools/pull/2368).

- Fix ambiguous error raised in [`scvi.distributions.NegativeBinomial.log_prob()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial.log_prob "scvi.distributions.NegativeBinomial.log_prob") and [`scvi.distributions.ZeroInflatedNegativeBinomial.log_prob()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial.log_prob "scvi.distributions.ZeroInflatedNegativeBinomial.log_prob") when `scale` not passed in and value not in support [\#2395](https://github.com/scverse/scvi-tools/pull/2395).

- Fix initialization of [`scvi.distributions.NegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomial.html#scvi.distributions.NegativeBinomial "scvi.distributions.NegativeBinomial") and [`scvi.distributions.ZeroInflatedNegativeBinomial`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial "scvi.distributions.ZeroInflatedNegativeBinomial") when `validate_args=True` and optional parameters not passed in [\#2395](https://github.com/scverse/scvi-tools/pull/2395).

- Fix error when re-initializing [`scvi.external.GIMVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI "scvi.external.GIMVI") with the same datasets [\#2446](https://github.com/scverse/scvi-tools/pull/2446).

#### Changed

- Replace `sparse` with `sparse_format` argument in [`scvi.data.synthetic_iid()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html#scvi.data.synthetic_iid "scvi.data.synthetic_iid") for increased flexibility over dataset format [\#2163](https://github.com/scverse/scvi-tools/pull/2163).

- Revalidate `devices` when automatically switching from MPS to CPU accelerator in `scvi.model._utils.parse_device_args` [\#2247](https://github.com/scverse/scvi-tools/pull/2247).

- Refactor [`scvi.data.AnnTorchDataset`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnTorchDataset.html#scvi.data.AnnTorchDataset "scvi.data.AnnTorchDataset"), now loads continuous data as `numpy.float32` and categorical data as `numpy.int64` by default [\#2250](https://github.com/scverse/scvi-tools/pull/2250).

- Support fractional GPU usage in `scvi.autotune.ModelTuner` `pr`{2252}.

- Tensorboard is now the default logger in `scvi.autotune.ModelTuner` `pr`{2260}.

- Match `momentum` and `epsilon` in `scvi.module.JaxVAE` to the default values in PyTorch [\#2309](https://github.com/scverse/scvi-tools/pull/2309).

- Change [`scvi.train.SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan") and [`scvi.train.ClassifierTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ClassifierTrainingPlan.html#scvi.train.ClassifierTrainingPlan "scvi.train.ClassifierTrainingPlan") accuracy and F1 score computations to use `"micro"` reduction rather than `"macro"` [\#2339](https://github.com/scverse/scvi-tools/pull/2339).

- Internal refactoring of [`scvi.module.VAE.sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.sample "scvi.module.VAE.sample") and [`scvi.model.base.RNASeqMixin.posterior_predictive_sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin.posterior_predictive_sample "scvi.model.base.RNASeqMixin.posterior_predictive_sample") [\#2377](https://github.com/scverse/scvi-tools/pull/2377).

- Change `xarray` and `sparse` from mandatory-to-optional dependencies [\#2480](https://github.com/scverse/scvi-tools/pull/2480).

- Use [`anndata.abc.CSCDataset`](https://anndata.scverse.org/en/stable/generated/anndata.abc.CSCDataset.html#anndata.abc.CSCDataset "(in anndata v0.14.0)") and [`anndata.abc.CSRDataset`](https://anndata.scverse.org/en/stable/generated/anndata.abc.CSRDataset.html#anndata.abc.CSRDataset "(in anndata v0.14.0)") instead of the deprecated `anndata._core.sparse_dataset.SparseDataset` for type checks [\#2485](https://github.com/scverse/scvi-tools/pull/2485).

- Make `use_observed_lib_size` argument adjustable in [`scvi.module.LDVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.LDVAE.html#scvi.module.LDVAE "scvi.module.LDVAE") `pr`{2494}.

#### Removed

- Remove deprecated `use_gpu` argument in favor of PyTorch Lightning arguments `accelerator` and `devices` [\#2114](https://github.com/scverse/scvi-tools/pull/2114).

- Remove deprecated `scvi._compat.Literal` class [\#2115](https://github.com/scverse/scvi-tools/pull/2115).

- Remove chex dependency [\#2482](https://github.com/scverse/scvi-tools/pull/2482).

## Version 1.0

### 1.0.4 (2023-10-13)

### Added

- Add support for AnnData 0.10.0 [\#2271](https://github.com/scverse/scvi-tools/pull/2271).

### 1.0.3 (2023-08-13)

#### Changed

- Disable the default selection of MPS when `accelerator="auto"` in Lightning [\#2167](https://github.com/scverse/scvi-tools/pull/2167).

- Change JAX models to use `dict` instead of `flax.core.FrozenDict` according to the Flax migration guide [google/flax#3191](https://github.com/google/flax/discussions/3191) [\#2222](https://github.com/scverse/scvi-tools/pull/2222).

#### Fixed

- Fix bug in [`scvi.model.base.PyroSviTrainMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroSviTrainMixin.html#scvi.model.base.PyroSviTrainMixin "scvi.model.base.PyroSviTrainMixin") where `training_plan` argument is ignored [\#2162](https://github.com/scverse/scvi-tools/pull/2162).

- Fix missing docstring for `unlabeled_category` in [`scvi.model.SCANVI.setup_anndata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.setup_anndata "scvi.model.SCANVI.setup_anndata") and reorder arguments [\#2189](https://github.com/scverse/scvi-tools/pull/2189). — Fix Pandas 2.0 unpickling error in [`scvi.model.base.BaseModelClass.convert_legacy_save()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.convert_legacy_save "scvi.model.base.BaseModelClass.convert_legacy_save") by switching to [`pandas.read_pickle()`](https://pandas.pydata.org/docs/reference/api/pandas.read_pickle.html#pandas.read_pickle "(in pandas v3.1)") for the setup dictionary [\#2212](https://github.com/scverse/scvi-tools/pull/2212).

### 1.0.2 (2023-07-05)

#### Fixed

- Fix link to Scanpy preprocessing in introduction tutorial [\#2154](https://github.com/scverse/scvi-tools/pull/2154).

- Fix link to Ray Tune search API in autotune tutorial [\#2154](https://github.com/scverse/scvi-tools/pull/2154).

### 1.0.1 (2023-07-04)

#### Added

- Add support for Python 3.11 [\#1977](https://github.com/scverse/scvi-tools/pull/1977).

#### Changed

- Upper bound Chex dependency to 0.1.8 due to NumPy installation conflicts [\#2132](https://github.com/scverse/scvi-tools/pull/2132).

### 1.0.0 (2023-06-02)

#### Added

- Add [`scvi.criticism.PosteriorPredictiveCheck`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html#scvi.criticism.PosteriorPredictiveCheck "scvi.criticism.PosteriorPredictiveCheck") for model evaluation [\#2058](https://github.com/scverse/scvi-tools/pull/2058).

- Add [`scvi.data.reads_to_fragments()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.reads_to_fragments.html#scvi.data.reads_to_fragments "scvi.data.reads_to_fragments") for scATAC data [\#1946](https://github.com/scverse/scvi-tools/pull/1946)

- Add default `stacklevel` for `warnings` in `scvi.settings` [\#1971](https://github.com/scverse/scvi-tools/pull/1971).

- Add scBasset motif injection procedure [\#2010](https://github.com/scverse/scvi-tools/pull/2010).

- Add importance-sampling-based differential expression procedure [\#1872](https://github.com/scverse/scvi-tools/pull/1872).

- Raise clearer error when initializing [`scvi.external.SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") from [`scvi.model.SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") with extra categorical or continuous covariates [\#2027](https://github.com/scverse/scvi-tools/pull/2027).

- Add the option to generate [`mudata.MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") in [`scvi.data.synthetic_iid()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html#scvi.data.synthetic_iid "scvi.data.synthetic_iid") [\#2028](https://github.com/scverse/scvi-tools/pull/2028).

- Add option for disabling shuffling prior to splitting data in [`scvi.dataloaders.DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter") [\#2037](https://github.com/scverse/scvi-tools/pull/2037).

- Add [`scvi.data.AnnDataManager.create_torch_dataset()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.create_torch_dataset "scvi.data.AnnDataManager.create_torch_dataset") and expose custom sampler ability [\#2036](https://github.com/scverse/scvi-tools/pull/2036).

- Log training loss through Lightning’s progress bar [\#2043](https://github.com/scverse/scvi-tools/pull/2043).

- Filter Jax undetected GPU warnings [\#2044](https://github.com/scverse/scvi-tools/pull/2044).

- Raise warning if MPS backend is selected for PyTorch, see [pytorch/pytorch#77764](https://github.com/pytorch/pytorch/issues/77764) [\#2045](https://github.com/scverse/scvi-tools/pull/2045).

- Add `deregister_manager` function to [`scvi.model.base.BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass"), allowing to clear [`scvi.data.AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") instances from memory [\#2060](https://github.com/scverse/scvi-tools/pull/2060).

- Add the option to use a linear classifier in [`scvi.model.SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") [\#2063](https://github.com/scverse/scvi-tools/pull/2063).

- Add lower bound 0.12.1 for Numpyro dependency [\#2078](https://github.com/scverse/scvi-tools/pull/2078).

- Add a new section in scBasset tutorial for motif scoring [\#2079](https://github.com/scverse/scvi-tools/pull/2079).

#### Fixed

- Fix creation of minified adata by copying original uns dict [\#2000](https://github.com/scverse/scvi-tools/pull/2000). This issue arises with anndata\>=0.9.0.

- Fix [`scvi.model.TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") [`scvi.model.MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") handling of missing protein values [\#2009](https://github.com/scverse/scvi-tools/pull/2009).

- Fix bug in [`scvi.distributions.NegativeBinomialMixture.sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.NegativeBinomialMixture.html#scvi.distributions.NegativeBinomialMixture.sample "scvi.distributions.NegativeBinomialMixture.sample") where `theta` and `mu` arguments were switched around [\#2024](https://github.com/scverse/scvi-tools/pull/2024).

- Fix bug in [`scvi.dataloaders.SemiSupervisedDataLoader.resample_labels()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html#scvi.dataloaders.SemiSupervisedDataLoader.resample_labels "scvi.dataloaders.SemiSupervisedDataLoader.resample_labels") where the labeled dataloader was not being reinitialized on subsample [\#2032](https://github.com/scverse/scvi-tools/pull/2032).

- Fix typo in `scvi.model.JaxSCVI` example snippet [\#2075](https://github.com/scverse/scvi-tools/pull/2075).

#### Changed

- Use sphinx book theme for documentation [\#1673](https://github.com/scverse/scvi-tools/pull/1673).

- [`scvi.model.base.RNASeqMixin.posterior_predictive_sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin.posterior_predictive_sample "scvi.model.base.RNASeqMixin.posterior_predictive_sample") now outputs 3-d [`sparse.GCXS`](https://sparse.pydata.org/en/stable/api/GCXS/#sparse.GCXS "(in sparse v0.0.0)") matrices [\#1902](https://github.com/scverse/scvi-tools/pull/1902).

- Add an option to specify `dropout_ratio` in [`scvi.data.synthetic_iid()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.synthetic_iid.html#scvi.data.synthetic_iid "scvi.data.synthetic_iid") [\#1920](https://github.com/scverse/scvi-tools/pull/1920).

- Update to lightning 2.0 [\#1961](https://github.com/scverse/scvi-tools/pull/1961)

- Hyperopt is a new default searcher for tuner [\#1961](https://github.com/scverse/scvi-tools/pull/1961)

- [`scvi.train.AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train.AdversarialTrainingPlan") no longer encodes data twice during a training step, instead uses same latent for both optimizers [\#1961](https://github.com/scverse/scvi-tools/pull/1961), [\#1980](https://github.com/scverse/scvi-tools/pull/1980)

- Switch back to using sphinx autodoc typehints [\#1970](https://github.com/scverse/scvi-tools/pull/1970).

- Disable default seed, run `scvi.settings.seed` after import for reproducibility [\#1976](https://github.com/scverse/scvi-tools/pull/1976).

- Deprecate `use_gpu` in favor of PyTorch Lightning arguments `accelerator` and `devices`, to be removed in v1.1 [\#1978](https://github.com/scverse/scvi-tools/pull/1978).

- Docs organization [\#1983](https://github.com/scverse/scvi-tools/pull/1983).

- Validate training data and code URLs for [`scvi.hub.HubMetadata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata "scvi.hub.HubMetadata") and [`scvi.hub.HubModelCardHelper`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html#scvi.hub.HubModelCardHelper "scvi.hub.HubModelCardHelper") [\#1985](https://github.com/scverse/scvi-tools/pull/1985).

- Keyword arguments for encoders and decoders can now be passed in from the model level [\#1986](https://github.com/scverse/scvi-tools/pull/1986).

- Expose `local_dir` as a public property in [`scvi.hub.HubModel`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModel.html#scvi.hub.HubModel "scvi.hub.HubModel") [\#1994](https://github.com/scverse/scvi-tools/pull/1994).

- Use [`anndata.concat()`](https://anndata.scverse.org/en/stable/generated/anndata.concat.html#anndata.concat "(in anndata v0.14.0)") internally inside [`scvi.external.SOLO.from_scvi_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO.from_scvi_model "scvi.external.SOLO.from_scvi_model") [\#2013](https://github.com/scverse/scvi-tools/pull/2013).

- [`scvi.train.SemiSupervisedTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.SemiSupervisedTrainingPlan.html#scvi.train.SemiSupervisedTrainingPlan "scvi.train.SemiSupervisedTrainingPlan") and [`scvi.train.ClassifierTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.ClassifierTrainingPlan.html#scvi.train.ClassifierTrainingPlan "scvi.train.ClassifierTrainingPlan") now log accuracy, F1 score, and AUROC metrics [\#2023](https://github.com/scverse/scvi-tools/pull/2023).

- Switch to cellxgene census for backend for cellxgene data function [\#2030](https://github.com/scverse/scvi-tools/pull/2030).

- Change default `max_cells` and `truncation` in [`scvi.model.base.RNASeqMixin.get_importance_weights()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin.get_importance_weights "scvi.model.base.RNASeqMixin.get_importance_weights") [\#2064](https://github.com/scverse/scvi-tools/pull/2064).

- Refactor heuristic for default `max_epochs` as a separate function `scvi.model._utils.get_max_epochs_heuristic` [\#2083](https://github.com/scverse/scvi-tools/pull/2083).

#### Removed

- Remove the ability to set up ST data in [`from_rna_model`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SpatialStereoscope.html#scvi.external.SpatialStereoscope.from_rna_model "scvi.external.SpatialStereoscope.from_rna_model"), which was deprecated. ST data should be set up using [`setup_anndata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SpatialStereoscope.html#scvi.external.SpatialStereoscope.setup_anndata "scvi.external.SpatialStereoscope.setup_anndata") [\#1949](https://github.com/scverse/scvi-tools/pull/1949).

- Remove custom reusable doc decorator which was used for the docs [\#1970](https://github.com/scverse/scvi-tools/pull/1970).

- Remove `drop_last` as an integer from [`AnnDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.AnnDataLoader.html#scvi.dataloaders.AnnDataLoader "scvi.dataloaders.AnnDataLoader"), add typing and code cleanup [\#1975](https://github.com/scverse/scvi-tools/pull/1975).

- Remove seqfish and seqfish plus datasets [\#2017](https://github.com/scverse/scvi-tools/pull/2017).

- Remove support for Python 3.8 (NEP 29) [\#2021](https://github.com/scverse/scvi-tools/pull/2021).

## Version 0.20

### 0.20.3 (2023-03-21)

#### Fixed

- Fix totalVI differential expression when integer sequential protein names are automatically used [\#1951](https://github.com/scverse/scvi-tools/pull/1951).

- Fix peakVI scArches test case [\#1962](https://github.com/scverse/scvi-tools/pull/1962).

#### Changed

- Allow passing in `map_location` into [`from_dir()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubMetadata.html#scvi.hub.HubMetadata.from_dir "scvi.hub.HubMetadata.from_dir") and [`from_dir()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.hub.HubModelCardHelper.html#scvi.hub.HubModelCardHelper.from_dir "scvi.hub.HubModelCardHelper.from_dir") and set default to `"cpu"` [\#1960](https://github.com/scverse/scvi-tools/pull/1960).

- Updated tutorials [\#1966](https://github.com/scverse/scvi-tools/pull/1966).

### 0.20.2 (2023-03-10)

#### Fixed

- Fix `return_dist` docstring of [`scvi.model.base.VAEMixin.get_latent_representation()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.get_latent_representation "scvi.model.base.VAEMixin.get_latent_representation") [\#1932](https://github.com/scverse/scvi-tools/pull/1932).

- Fix hyperlink to pymde docs [\#1944](https://github.com/scverse/scvi-tools/pull/1944)

#### Changed

- Use ruff for fixing and linting [\#1921](https://github.com/scverse/scvi-tools/pull/1921), [\#1941](https://github.com/scverse/scvi-tools/pull/1941).

- Use sphinx autodoc instead of sphinx-autodoc-typehints [\#1941](https://github.com/scverse/scvi-tools/pull/1941).

- Remove .flake8 and .prospector files [\#1923](https://github.com/scverse/scvi-tools/pull/1923).

- Log individual loss terms in [`scvi.module.MULTIVAE.loss()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.MULTIVAE.html#scvi.module.MULTIVAE.loss "scvi.module.MULTIVAE.loss") [\#1936](https://github.com/scverse/scvi-tools/pull/1936).

- Setting up ST data in [`from_rna_model`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SpatialStereoscope.html#scvi.external.SpatialStereoscope.from_rna_model "scvi.external.SpatialStereoscope.from_rna_model") is deprecated. ST data should be set up using [`setup_anndata`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SpatialStereoscope.html#scvi.external.SpatialStereoscope.setup_anndata "scvi.external.SpatialStereoscope.setup_anndata") [\#1803](https://github.com/scverse/scvi-tools/pull/1803).

### 0.20.1 (2023-02-21)

#### Fixed

- Fixed the computation of ELBO during training plan logging when using global kl terms. [\#1895](https://github.com/scverse/scvi-tools/pull/1895)

- Fixed usage of `scvi.train.SaveBestState` callback, which affected [`scvi.model.PEAKVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI "scvi.model.PEAKVI") training. If using [`PEAKVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI "scvi.model.PEAKVI"), please upgrade. [\#1913](https://github.com/scverse/scvi-tools/pull/1913)

- Fixed the original seed for jax-based models to work with jax 0.4.4. [\#1907](https://github.com/scverse/scvi-tools/pull/1907), [\#1909](https://github.com/scverse/scvi-tools/pull/1909)

### New in 0.20.0 (2023-02-01)

#### Major changes

- Model hyperparameter tuning is available through `ModelTuner` (beta) [\#1785](https://github.com/scverse/scvi-tools/pull/1785),[\#1802](https://github.com/scverse/scvi-tools/pull/1802),[\#1831](https://github.com/scverse/scvi-tools/pull/1831).

- Pre-trained models can now be uploaded to and downloaded from [Hugging Face models](https://huggingface.co/models) using the `hub` module [\#1779](https://github.com/scverse/scvi-tools/pull/1779),[\#1812](https://github.com/scverse/scvi-tools/pull/1812),[\#1828](https://github.com/scverse/scvi-tools/pull/1828),[\#1841](https://github.com/scverse/scvi-tools/pull/1841), [\#1851](https://github.com/scverse/scvi-tools/pull/1851),[\#1862](https://github.com/scverse/scvi-tools/pull/1862).

- [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") `.var` and `.varm` attributes can now be registered through new fields in `fields` [\#1830](https://github.com/scverse/scvi-tools/pull/1830),[\#1839](https://github.com/scverse/scvi-tools/pull/1839).

- [`SCBASSET`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCBASSET.html#scvi.external.SCBASSET "scvi.external.SCBASSET"), a reimplementation of the [original scBasset model](https://github.com/calico/scBasset), is available for representation learning of scATAC-seq data (experimental) [\#1839](https://github.com/scverse/scvi-tools/pull/1839),[\#1844](https://github.com/scverse/scvi-tools/pull/1844), [\#1867](https://github.com/scverse/scvi-tools/pull/1867),[\#1874](https://github.com/scverse/scvi-tools/pull/1874),[\#1882](https://github.com/scverse/scvi-tools/pull/1882).

- [`LowLevelPyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.LowLevelPyroTrainingPlan.html#scvi.train.LowLevelPyroTrainingPlan "scvi.train.LowLevelPyroTrainingPlan") and [`PyroModelGuideWarmup`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroModelGuideWarmup.html#scvi.model.base.PyroModelGuideWarmup "scvi.model.base.PyroModelGuideWarmup") added to allow the use of vanilla PyTorch optimization on Pyro models [\#1845](https://github.com/scverse/scvi-tools/pull/1845),[\#1847](https://github.com/scverse/scvi-tools/pull/1847).

- Add [`scvi.data.cellxgene()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.cellxgene.html#scvi.data.cellxgene "scvi.data.cellxgene") function to download cellxgene datasets [\#1880](https://github.com/scverse/scvi-tools/pull/1880).

#### Minor changes

- Latent mode support changed so that user data is no longer edited in-place [\#1756](https://github.com/scverse/scvi-tools/pull/1756).

- Minimum supported PyTorch Lightning version is now 1.9 [\#1795](https://github.com/scverse/scvi-tools/pull/1795),[\#1833](https://github.com/scverse/scvi-tools/pull/1833),[\#1863](https://github.com/scverse/scvi-tools/pull/1863).

- Minimum supported Python version is now 3.8 [\#1819](https://github.com/scverse/scvi-tools/pull/1819).

- [Poetry](https://python-poetry.org/) removed in favor of [Hatch](https://hatch.pypa.io/latest/) for builds and publishing [\#1823](https://github.com/scverse/scvi-tools/pull/1823).

- `setup_anndata` docstrings fixed, `setup_mudata` docstrings added [\#1834](https://github.com/scverse/scvi-tools/pull/1834),[\#1837](https://github.com/scverse/scvi-tools/pull/1837).

- [`add_dna_sequence()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.add_dna_sequence.html#scvi.data.add_dna_sequence "scvi.data.add_dna_sequence") adds DNA sequences to [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") objects using [genomepy](https://github.com/vanheeringen-lab/genomepy) [\#1839](https://github.com/scverse/scvi-tools/pull/1839),[\#1842](https://github.com/scverse/scvi-tools/pull/1842).

- Update tutorial formatting with pre-commit [\#1850](https://github.com/scverse/scvi-tools/pull/1850)

- Expose `accelerators` and `devices` arguments in [`Trainer`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.Trainer.html#scvi.train.Trainer "scvi.train.Trainer") [\#1864](https://github.com/scverse/scvi-tools/pull/1864).

- Development in GitHub Codespaces is now supported [\#1836](https://github.com/scverse/scvi-tools/pull/1836).

#### Breaking changes

- `LossRecorder` has been removed in favor of [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base.LossOutput") [\#1869](https://github.com/scverse/scvi-tools/pull/1869).

#### Bug Fixes

- `JaxTrainingPlan` now correctly updates `global_step` through PyTorch Lightning by using a dummy optimizer. [\#1791](https://github.com/scverse/scvi-tools/pull/1791).

- CUDA compatibility issue fixed in [`sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.distributions.ZeroInflatedNegativeBinomial.html#scvi.distributions.ZeroInflatedNegativeBinomial.sample "scvi.distributions.ZeroInflatedNegativeBinomial.sample") [\#1813](https://github.com/scverse/scvi-tools/pull/1813).

- Device-backed `AnnTorchDataset` fixed to work with sparse data [\#1824](https://github.com/scverse/scvi-tools/pull/1824).

- Fix bug `compute_reconstruction_error` causing the first batch to be ignored, see more details in [\#1854](https://github.com/scverse/scvi-tools/issues/1854) [\#1857](https://github.com/scverse/scvi-tools/pull/1857).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@eroell](https://github.com/eroell)

- [@gokceneraslan](https://github.com/gokceneraslan)

- [@macwiatrak](https://github.com/macwiatrak)

- [@martinkim0](https://github.com/martinkim0)

- [@saroudant](https://github.com/saroudant)

- [@vitkl](https://github.com/vitkl)

- [@watiss](https://github.com/watiss)

## Version 0.19

### New in 0.19.0 (2022-10-31)

#### Major Changes

- [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan") allows custom PyTorch optimizers [\#1747](https://github.com/YosefLab/scvi-tools/pull/1747).

- Improvements to `JaxTrainingPlan` [\#1747](https://github.com/YosefLab/scvi-tools/pull/1747) [\#1749](https://github.com/YosefLab/scvi-tools/pull/1749).

- `LossRecorder` is deprecated. Please substitute with [`LossOutput`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.LossOutput.html#scvi.module.base.LossOutput "scvi.module.base.LossOutput") [\#1749](https://github.com/YosefLab/scvi-tools/pull/1749)

- All training plans require keyword args after the first positional argument [\#1749](https://github.com/YosefLab/scvi-tools/pull/1749)

- `JaxBaseModuleClass` absorbed features from the `JaxModuleWrapper`, rendering the `JaxModuleWrapper` obsolete, so it was removed. [\#1751](https://github.com/YosefLab/scvi-tools/pull/1751)

- Add [`scvi.external.Tangram`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.Tangram.html#scvi.external.Tangram "scvi.external.Tangram") and `scvi.external.tangram.TangramMapper` that implement Tangram for mapping scRNA-seq data to spatial data [\#1743](https://github.com/YosefLab/scvi-tools/pull/1743).

#### Minor changes

- Remove confusing warning about kl warmup, log kl weight instead [\#1773](https://github.com/YosefLab/scvi-tools/pull/1773)

#### Breaking changes

- `LossRecorder` no longer allows access to dictionaries of values if provided during initialization [\#1749](https://github.com/YosefLab/scvi-tools/pull/1749).

- `JaxModuleWrapper` removed. [\#1751](https://github.com/YosefLab/scvi-tools/pull/1751)

#### Bug Fixes

- Fix `n_proteins` usage in [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#1737](https://github.com/YosefLab/scvi-tools/pull/1737).

- Remove unused param in [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#1741](https://github.com/YosefLab/scvi-tools/pull/1741).

- Fix random seed handling for Jax models [\#1751](https://github.com/YosefLab/scvi-tools/pull/1751).

#### Contributors

- [@watiss](https://github.com/watiss)

- [@adamgayoso](https://github.com/adamgayoso)

- [@martinkim0](https://github.com/martinkim0)

- [@marianogabitto](https://github.com/marianogabitto)

## Version 0.18

### New in 0.18.0 (2022-10-12)

#### Major Changes

- Add latent mode support in [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") [\#1672](https://github.com/YosefLab/scvi-tools/pull/1672). This allows for loading a model using latent representations only (i.e., without the full counts). Not only does this speed up inference by using the cached latent distribution parameters (thus skipping the encoding step), but this also helps in scenarios where the full counts are not available but cached latent parameters are. We provide utility functions and methods to dynamically convert a model to latent mode.

- Added [`SCAR`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SCAR.html#scvi.external.SCAR "scvi.external.SCAR") as an external model for ambient RNA removal [\#1683](https://github.com/YosefLab/scvi-tools/pull/1683).

#### Minor changes

- Faster inference in PyTorch with `torch.inference_mode` [\#1695](https://github.com/YosefLab/scvi-tools/pull/1695).

- Upgrade to Lightning 1.6 [\#1719](https://github.com/YosefLab/scvi-tools/pull/1719).

- Update the CI workflow to separate static code checking from pytest [\#1710](https://github.com/YosefLab/scvi-tools/pull/1710).

- Add Python 3.10 to CI workflow [\#1711](https://github.com/YosefLab/scvi-tools/pull/1711).

- Add [`register_new_fields()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.register_new_fields "scvi.data.AnnDataManager.register_new_fields") [\#1689](https://github.com/YosefLab/scvi-tools/pull/1689).

- Use sphinx-contrib-bibtex for references [\#1731](https://github.com/YosefLab/scvi-tools/pull/1731).

- [`get_latent_representation()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.VAEMixin.html#scvi.model.base.VAEMixin.get_latent_representation "scvi.model.base.VAEMixin.get_latent_representation"): more explicit and better docstring [\#1732](https://github.com/YosefLab/scvi-tools/pull/1732).

- Replace custom attrdict with `ml_collections` implementation [\#1696](https://github.com/YosefLab/scvi-tools/pull/1696).

#### Breaking changes

- Add weight support to [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") [\#1697](https://github.com/YosefLab/scvi-tools/pull/1697). Old models can’t be loaded anymore.

#### Bug Fixes

- Fix links for breast cancer and mouse datasets [\#1709](https://github.com/YosefLab/scvi-tools/pull/1709).

- fix quick start notebooks not showing [\#1733](https://github.com/YosefLab/scvi-tools/pull/1733).

#### Contributors

- [@watiss](https://github.com/watiss)

- [@adamgayoso](https://github.com/adamgayoso)

- [@martinkim0](https://github.com/martinkim0)

- [@ricomnl](https://github.com/ricomnl)

- [@marianogabitto](https://github.com/marianogabitto)

## Version 0.17

### New in 0.17.4 (2021-09-20)

#### Changes

- Support for PyTorch Lightning 1.7 [\#1622](https://github.com/scverse/scvi-tools/pull/1622).

- Allow `flax` to use any mutable states used by a model generically with `TrainStateWithState` [\#1665](https://github.com/scverse/scvi-tools/pull/1665), [\#1700](https://github.com/scverse/scvi-tools/pull/1700).

- Update publication links in `README` [\#1667](https://github.com/scverse/scvi-tools/pull/1667).

- Docs now include floating window cross-references with `hoverxref`, external links with `linkcode`, and `grid` [\#1678](https://github.com/scverse/scvi-tools/pull/1678).

#### Bug Fixes

- Fix `get_likelihood_parameters()` failure when `gene_likelihood != "zinb"` in [`RNASeqMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin "scvi.model.base.RNASeqMixin") [\#1618](https://github.com/scverse/scvi-tools/pull/1618).

- Fix exception logic when not using the observed library size in [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE") initialization [\#1660](https://github.com/scverse/scvi-tools/pull/1660).

- Replace instances of `super().__init__()` with an argument in `super()`, causing `autoreload` extension to throw errors [\#1671](https://github.com/scverse/scvi-tools/pull/1671).

- Change cell2location tutorial causing docs to build to fail [\#1674](https://github.com/scverse/scvi-tools/pull/1674).

- Replace instances of `max_epochs` as `int`s for new PyTorch Lightning [\#1686](https://github.com/scverse/scvi-tools/pull/1686).

- Catch case when `torch.backends.mps` is not implemented [\#1692](https://github.com/scverse/scvi-tools/pull/1692).

- Fix Poisson sampling in [`sample()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.sample "scvi.module.VAE.sample") [\#1702](https://github.com/scverse/scvi-tools/pull/1702).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@watiss](https://github.com/watiss)

- [@mkarikom](https://github.com/mkarikom)

- [@tommycelsius](https://github.com/tommycelsius)

- [@ricomnl](https://github.com/ricomnl)

### New in 0.17.3 (2022-08-26)

#### Changes

- Pin sphinx_gallery to fix tutorial cards on docs [\#1657](https://github.com/scverse/scvi-tools/pull/1657)

- Use the latest tutorials in release [\#1657](https://github.com/scverse/scvi-tools/pull/1657)

#### Contributors

- [@watiss](https://github.com/watiss)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.17.2 (2022-08-26)

#### Changes

- Move `training` argument in `JaxVAE` constructor to a keyword argument into the call method. This simplifies the `JaxModuleWrapper` logic and avoids the reinstantiation of `JaxVAE` during evaluation [\#1580](https://github.com/scverse/scvi-tools/pull/1580).

- Add a static method on the BaseModelClass to return the AnnDataManger’s full registry [\#1617](https://github.com/scverse/scvi-tools/pull/1617).

- Clarify docstrings for continuous and categorical covariate keys [\#1637](https://github.com/scverse/scvi-tools/pull/1637).

- Remove poetry lock, use newer build system [\#1645](https://github.com/scverse/scvi-tools/pull/1645).

#### Bug Fixes

- Fix CellAssign to accept extra categorical covariates [\#1629](https://github.com/scverse/scvi-tools/pull/1629).

  - Fix an issue where `max_epochs` is never determined heuristically for totalVI, instead it would always default to 400 [\#1639](https://github.com/scverse/scvi-tools/pull/1639).

#### Breaking Changes

- Fix an issue where `max_epochs` is never determined heuristically for totalVI, instead it would always default to 400 [\#1639](https://github.com/scverse/scvi-tools/pull/1639).

#### Contributors

- [@watiss](https://github.com/watiss)

- [@RK900](https://github.com/RK900)

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

### New in 0.17.1 (2022-07-14)

Make sure notebooks are up to date for real this time :).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.17.0 (2022-07-14)

#### Major Changes

- Experimental MuData support for [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") via the method [`setup_mudata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI.setup_mudata "scvi.model.TOTALVI.setup_mudata"). For several of the existing `AnnDataField` classes, there is now a MuData counterpart with an additional `mod_key` argument used to indicate the modality where the data lives (e.g. [`LayerField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.LayerField.html#scvi.data.fields.LayerField "scvi.data.fields.LayerField") to [`MuDataLayerField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.MuDataLayerField.html#scvi.data.fields.MuDataLayerField "scvi.data.fields.MuDataLayerField")). These modified classes are simply wrapped versions of the original `AnnDataField` code via the new [`scvi.data.fields.MuDataWrapper`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.MuDataWrapper.html#scvi.data.fields.MuDataWrapper "scvi.data.fields.MuDataWrapper") method [\#1474](https://github.com/YosefLab/scvi-tools/pull/1474).

- Modification of the [`generative()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.generative "scvi.module.VAE.generative") method’s outputs to return prior and likelihood properties as [`Distribution`](https://docs.pytorch.org/docs/master/distributions.html#torch.distributions.distribution.Distribution "(in PyTorch main (2.13.0a0+git7e49a76 ))") objects. Concerned modules are [`AmortizedLDAPyroModule`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.AmortizedLDAPyroModule.html#scvi.module.AmortizedLDAPyroModule "scvi.module.AmortizedLDAPyroModule"), `AutoZIVAE`, [`MULTIVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.MULTIVAE.html#scvi.module.MULTIVAE "scvi.module.MULTIVAE"), [`PEAKVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.PEAKVAE.html#scvi.module.PEAKVAE "scvi.module.PEAKVAE"), [`TOTALVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.TOTALVAE.html#scvi.module.TOTALVAE "scvi.module.TOTALVAE"), [`SCANVAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.SCANVAE.html#scvi.module.SCANVAE "scvi.module.SCANVAE"), [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE"), and [`VAEC`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAEC.html#scvi.module.VAEC "scvi.module.VAEC"). This allows facilitating the manipulation of these distributions for model training and inference [\#1356](https://github.com/YosefLab/scvi-tools/pull/1356).

- Major changes to Jax support for scvi-tools models to generalize beyond `JaxSCVI`. Support for Jax remains experimental and is subject to breaking changes:

  - Consistent module interface for Flax modules (Jax-backed) via `JaxModuleWrapper`, such that they are compatible with the existing [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass") [\#1506](https://github.com/YosefLab/scvi-tools/pull/1506).

    - `JaxTrainingPlan` now leverages Pytorch Lightning to factor out Jax-specific training loop implementation [\#1506](https://github.com/YosefLab/scvi-tools/pull/1506).

    - Enable basic device management in Jax-backed modules [\#1585](https://github.com/YosefLab/scvi-tools/pull/1585).

#### Minor changes

- Add [`on_load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass.on_load "scvi.module.base.PyroBaseModuleClass.on_load") callback which is called on `load` prior to loading the module state dict [\#1542](https://github.com/YosefLab/scvi-tools/pull/1542).

- Refactor metrics code and use `MetricCollection` to update metrics in bulk [\#1529](https://github.com/YosefLab/scvi-tools/pull/1529).

- Add `max_kl_weight` and `min_kl_weight` to [`TrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan "scvi.train.TrainingPlan") [\#1595](https://github.com/scverse/scvi-tools/pull/1595).

- Add a warning to [`UnsupervisedTrainingMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.UnsupervisedTrainingMixin.html#scvi.model.base.UnsupervisedTrainingMixin "scvi.model.base.UnsupervisedTrainingMixin") that is raised if `max_kl_weight` is not reached during training [\#1595](https://github.com/scverse/scvi-tools/pull/1595).

#### Breaking changes

- Any methods relying on the output of `inference` and `generative` from existing scvi-tools models (e.g. [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI"), [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI")) will need to be modified to accept `torch.Distribution` objects rather than tensors for each parameter (e.g. `px_m`, `px_v`) [\#1356](https://github.com/YosefLab/scvi-tools/pull/1356).

- The signature of [`compute_and_log_metrics()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainingPlan.html#scvi.train.TrainingPlan.compute_and_log_metrics "scvi.train.TrainingPlan.compute_and_log_metrics") has changed to support the use of `MetricCollection`. The typical modification required will look like changing `self.compute_and_log_metrics(scvi_loss, self.elbo_train)` to `self.compute_and_log_metrics(scvi_loss, self.train_metrics, "train")`. The same is necessary for validation metrics except with `self.val_metrics` and the mode `"validation"` [\#1529](https://github.com/YosefLab/scvi-tools/pull/1529).

#### Bug Fixes

- Fix issue with [`get_normalized_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.get_normalized_expression "scvi.model.SCVI.get_normalized_expression") with multiple samples and additional continuous covariates. This bug originated from [`generative()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE.generative "scvi.module.VAE.generative") failing to match the dimensions of the continuous covariates with the input when `n_samples>1` in `inference` in multiple module classes [\#1548](https://github.com/YosefLab/scvi-tools/pull/1548).

- Add support for padding layers in [`prepare_query_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.prepare_query_anndata "scvi.model.SCVI.prepare_query_anndata") which is necessary to run [`load_query_data()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.load_query_data "scvi.model.SCVI.load_query_data") for a model setup with a layer instead of X [\#1575](https://github.com/YosefLab/scvi-tools/pull/1575).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@RK900](https://github.com/RK900)

- [@FlorianBarkmann](https://github.com/FlorianBarkmann)

## Version 0.16

### New in 0.16.4 (2022-06-14)

Note: When applying any model using the [`AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train.AdversarialTrainingPlan") (e.g. [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI"), [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI")), you should make sure to use v0.16.4 instead of v0.16.3 or v0.16.2. This release fixes a critical bug in the training plan.

#### Changes

#### Breaking changes

#### Bug Fixes

- Fix critical issue in [`AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train.AdversarialTrainingPlan") where `kl_weight` was overwritten to 0 at each step ([\#1566](https://github.com/scverse/scvi-tools/issues/1566)). Users should avoid using v0.16.2 and v0.16.3, which both include this bug.

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.16.3 (2022-06-04)

#### Changes

- Removes sphinx max version and removes jinja dependency ([\#1555](https://github.com/YosefLab/scvi-tools/pull/1555)).

#### Breaking changes

#### Bug Fixes

- Upper bounds protobuf due to pytorch lightning incompatibilities ([\#1556](https://github.com/YosefLab/scvi-tools/pull/1556)). Note that [\#1556](https://github.com/YosefLab/scvi-tools/pull/1556) has unique changes as PyTorch Lightning \>=1.6.4 adds the upper bound in their requirements.

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.16.2 (2022-05-10)

#### Changes

#### Breaking changes

#### Bug Fixes

- Raise appropriate error when `backup_url` is not provided and the file is missing on [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load") ([\#1527](https://github.com/YosefLab/scvi-tools/pull/1527)).

- Pipe `loss_kwargs` properly in [`AdversarialTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.AdversarialTrainingPlan.html#scvi.train.AdversarialTrainingPlan "scvi.train.AdversarialTrainingPlan"), and fix incorrectly piped kwargs in [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") and [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") ([\#1532](https://github.com/YosefLab/scvi-tools/pull/1532)).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.16.1 (2022-04-22)

#### Changes

- Update scArches Pancreas tutorial, DestVI tutorial ([\#1520](https://github.com/YosefLab/scvi-tools/pull/1520)).

#### Breaking changes

- [`SemiSupervisedDataLoader`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataLoader.html#scvi.dataloaders.SemiSupervisedDataLoader "scvi.dataloaders.SemiSupervisedDataLoader") and [`SemiSupervisedDataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.SemiSupervisedDataSplitter.html#scvi.dataloaders.SemiSupervisedDataSplitter "scvi.dataloaders.SemiSupervisedDataSplitter") no longer take `unlabeled_category` as an initial argument. Instead, the `unlabeled_category` is fetched from the labels’ state registry, assuming that the [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") object is registered with a [`LabelsWithUnlabeledObsField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.LabelsWithUnlabeledObsField.html#scvi.data.fields.LabelsWithUnlabeledObsField "scvi.data.fields.LabelsWithUnlabeledObsField") ([\#1515](https://github.com/YosefLab/scvi-tools/pull/1515)).

#### Bug Fixes

- Bug fixed in [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") where `self._labeled_indices` was being improperly set ([\#1515](https://github.com/YosefLab/scvi-tools/pull/1515)).

- Fix issue where [`load_query_data`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load_query_data "scvi.model.SCANVI.load_query_data") would not properly add an obs column with the unlabeled category when the `labels_key` was not present in the query data.

- Disable extension of categories for labels in [`load_query_data`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load_query_data "scvi.model.SCANVI.load_query_data") ([\#1519](https://github.com/YosefLab/scvi-tools/pull/1519)).

- Fix an issue with `prepare_query_data` to ensure it does nothing when genes are completely matched ([\#1520](https://github.com/YosefLab/scvi-tools/pull/1520)).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.16.0 (2022-04-12)

This release features a refactor of [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") ([\#1457](https://github.com/YosefLab/scvi-tools/pull/1457)):

1.  Bug fix in cell type amortization, which leads to on par performance of cell type amortization `V_encoder` with free parameter for cell type proportions `V`.

2.  Bug fix in library size in [`CondSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI "scvi.model.CondSCVI"), that lead to downstream dependency between sum over cell type proportions `v_ind` and library size `library` in [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI").

3.  `neg_log_likelihood_prior` is not computed anymore on random subset of single cells but cell-type-specific subclustering using cluster variance `var_vprior`, cluster mean, and cluster mixture proportion `mp_vprior` for computation. This leads to more stable results and faster computation time. Setting `vamp_prior_p` in [`from_rna_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI.from_rna_model "scvi.model.DestVI.from_rna_model") to the expected resolution is critical in this algorithm.

4.  The new default is to also use dropout `dropout` during the decoder of [`CondSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.CondSCVI.html#scvi.model.CondSCVI "scvi.model.CondSCVI") and subsequently `dropout_decoder` in [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI"), we found this to be beneficial after bug fixes listed above.

5.  We changed the weighting of the loss on the variances of beta and the prior of eta.

Note

Due to bug fixes listed above this version of [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") is not backwards compatible. Despite instability in training in the outdated version, we were able to reproduce results generated with this code. We therefore do not strictly encourage it to rerun old experiments.

We published a new tutorial. This new tutorial incorporates a new utility package [destvi_utils](https://github.com/YosefLab/destvi_utils) that generates exploratory plots of the results of [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI"). We refer to the manual of this package for further documentation.

#### Changes

- Docs changes (installation [\#1498](https://github.com/YosefLab/scvi-tools/pull/1498), [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") user guide [\#1501](https://github.com/YosefLab/scvi-tools/pull/1501) and [\#1508](https://github.com/YosefLab/scvi-tools/pull/1508), dark mode code cells [\#1499](https://github.com/YosefLab/scvi-tools/pull/1499)).

- Add `backup_url` to the [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load") method of each model class, enabling automatic downloading of the model save file ([\#1505](https://github.com/YosefLab/scvi-tools/pull/1505)).

#### Breaking changes

- Support for loading legacy loading is removed from [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.load "scvi.model.base.BaseModelClass.load"). Utility to convert old files to the new file as been added [`convert_legacy_save()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass.convert_legacy_save "scvi.model.base.BaseModelClass.convert_legacy_save") ([\#1505](https://github.com/YosefLab/scvi-tools/pull/1505)).

- Breaking changes to [`DestVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.DestVI.html#scvi.model.DestVI "scvi.model.DestVI") as specified above ([\#1457](https://github.com/YosefLab/scvi-tools/pull/1457)).

#### Bug Fixes

- [`get_likelihood_parameters()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.RNASeqMixin.html#scvi.model.base.RNASeqMixin.get_likelihood_parameters "scvi.model.base.RNASeqMixin.get_likelihood_parameters") fix for `n_samples > 1` and `dispersion="gene_cell"` [\#1504](https://github.com/YosefLab/scvi-tools/pull/1504).

- Fix backwards compatibility for legacy TOTALVI models [\#1502](https://github.com/YosefLab/scvi-tools/pull/1502).

#### Contributors

- [@cane11](https://github.com/cane11)

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

- [@romain-lopez](https://github.com/romain-lopez)

## Version 0.15

### New in 0.15.5 (2022-04-06)

#### Changes

- Add common types file [\#1467](https://github.com/YosefLab/scvi-tools/pull/1467).

- The new default is to not pin memory during training when using a GPU. This is much better for shared GPU environments without any performance regression [\#1473](https://github.com/YosefLab/scvi-tools/pull/1473).

#### Bug fixes

- Fix LDA user guide bugs [\#1479](https://github.com/YosefLab/scvi-tools/pull/1479).

- Fix unnecessary warnings, double logging [\#1475](https://github.com/YosefLab/scvi-tools/pull/1475).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.15.4 (2022-03-28)

#### Changes

- Add peakVI publication reference [\#1463](https://github.com/YosefLab/scvi-tools/pull/1463).

- Update notebooks with new install functionality for Colab [\#1466](https://github.com/YosefLab/scvi-tools/pull/1466).

- Simplify changing the training plan for pyro [\#1470](https://github.com/YosefLab/scvi-tools/pull/1470).

- Optionally scale ELBO by a scalar in [`PyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html#scvi.train.PyroTrainingPlan "scvi.train.PyroTrainingPlan") [\#1469](https://github.com/YosefLab/scvi-tools/pull/1469).

#### Bug fixes

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

- [@vitkl](https://github.com/vitkl)

### New in 0.15.3 (2022-03-24)

#### Changes

#### Bug fixes

- Raise `NotImplementedError` when `categorical_covariate_keys` are used with [`scvi.model.SCANVI.load_query_data()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load_query_data "scvi.model.SCANVI.load_query_data"). ([\#1458](https://github.com/YosefLab/scvi-tools/pull/1458)).

- Fix behavior when `continuous_covariate_keys` are used with `scvi.model.SCANVI.classify`. ([\#1458](https://github.com/YosefLab/scvi-tools/pull/1458)).

- Unlabeled category values are automatically populated when [`scvi.model.SCANVI.load_query_data()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load_query_data "scvi.model.SCANVI.load_query_data") run on `adata_target` missing labels column. ([\#1458](https://github.com/YosefLab/scvi-tools/pull/1458)).

- Fix dataframe rendering in dark mode docs ([\#1448](https://github.com/YosefLab/scvi-tools/pull/1448)) - Fix variance constraint in [`AmortizedLDA`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AmortizedLDA.html#scvi.model.AmortizedLDA "scvi.model.AmortizedLDA") that set an artificial bound on latent topic variance ([\#1445](https://github.com/YosefLab/scvi-tools/pull/1445)).

- Fix `scvi.model.base.ArchesMixin.prepare_query_data` to work cross-device (e.g., model trained on cuda but method used on cpu; see [\#1451](https://github.com/YosefLab/scvi-tools/pull/1451)).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.15.2 (2022-03-15)

#### Changes

- Remove the setuptools pinned requirement due to the new PyTorch 1.11 fix ([\#1436](https://github.com/YosefLab/scvi-tools/pull/1436)).

- Switch to myst-parsed Markdown for docs ([\#1435](https://github.com/YosefLab/scvi-tools/pull/1435)).

- Add `prepare_query_data(adata, reference_model)` to [`ArchesMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.ArchesMixin.html#scvi.model.base.ArchesMixin "scvi.model.base.ArchesMixin") to enable query data cleaning prior to reference mapping ([\#1441](https://github.com/YosefLab/scvi-tools/pull/1441)).

- Add Human Lung Cell Atlas tutorial ([\#1442](https://github.com/YosefLab/scvi-tools/pull/1442)).

#### Bug fixes

- Errors when arbitrary kwargs are passed into `setup_anndata()` ([\#1439](https://github.com/YosefLab/scvi-tools/pull/1439)).

- Fix [`scvi.external.SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") to use `train_size=0.9` by default, which enables early stopping to work properly ([\#1438](https://github.com/YosefLab/scvi-tools/pull/1438)).

- Fix scArches version warning ([\#1431](https://github.com/YosefLab/scvi-tools/pull/1431)).

- Fix backwards compat for [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") loading ([\#1441](https://github.com/YosefLab/scvi-tools/pull/1441)).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

- [@grst](https://github.com/grst)

### New in 0.15.1 (2022-03-11)

#### Changes

- Remove `labels_key` from [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") as it is not used in the model ([\#1393](https://github.com/YosefLab/scvi-tools/pull/1393)).

- Use scvi-tools mean/inv_disp parameterization of negative binomial for `JaxSCVI` likelihood ([\#1386](https://github.com/YosefLab/scvi-tools/pull/1386)).

- Use `setup` for Flax-based modules ([\#1403](https://github.com/YosefLab/scvi-tools/pull/1403)).

- Reimplement `JaxVAE` using inference/generative paradigm with `JaxBaseModuleClass` ([\#1406](https://github.com/YosefLab/scvi-tools/pull/1406)).

- Use multiple particles optionally in `JaxSCVI` ([\#1385](https://github.com/YosefLab/scvi-tools/pull/1385)).

- [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") no longer warns about count data ([\#1411](https://github.com/YosefLab/scvi-tools/pull/1411)).

- Class docs are now one page on the docs’ site ([\#1415](https://github.com/YosefLab/scvi-tools/pull/1415)).

- Copied AnnData objects are assigned a new uuid and transfer is attempted ([\#1416](https://github.com/YosefLab/scvi-tools/pull/1416)).

#### Bug fixes

- Fix an issue with using gene lists and proteins lists as well as `transform_batch` for [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") ([\#1413](https://github.com/YosefLab/scvi-tools/pull/1413)).

- Error gracefully when NaNs present in `CategoricalJointObsmField` ([\#1417](https://github.com/YosefLab/scvi-tools/pull/1417)).

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

### New in 0.15.0 (2022-02-28)

In this release, we have completely refactored the logic behind our data handling strategy (i.e. `setup_anndata`) to allow for:

1.  Readable data handling for existing models.

2.  Modular code for the easy addition of custom data fields to incorporate into models.

3.  Avoidance of unexpected edge cases when more than one model is instantiated in one session.

**Important Note:** This change will not break pipelines for model users (except a small change to [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI")). However, there are several breaking changes for model developers. The data handling tutorial goes over these changes in detail.

This refactor is centered around the new [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") class which orchestrates any data processing necessary for scvi-tools and stores necessary information, rather than adding additional fields to the AnnData input.

<figure id="id239" class="align-center">
<img src="https://docs.scvi-tools.org/en/stable/_images/anndata_manager_schematic.svg" alt="Schematic of data handling strategy with AnnDataManager" />
<figcaption aria-hidden="true"><p>Schematic of data handling strategy with <a href="https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager" title="scvi.data.AnnDataManager"><code class="sourceCode python">AnnDataManager</code></a></p></figcaption>
</figure>

We also have an exciting new experimental Jax-based scVI implementation via `JaxSCVI`. While this implementation has limited functionality, we have found it to be substantially faster than the PyTorch-based implementation. For example, on a 10-core Intel CPU, Jax on only a CPU can be as fast as PyTorch with a GPU (RTX3090). We will be planning further Jax integrations in the next releases.

#### Changes

- Major refactor to data handling strategy with the introduction of [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") ([\#1237](https://github.com/YosefLab/scvi-tools/pull/1237)).

- Prevent clobbering between models using the same AnnData object with model instance specific [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") mappings ([\#1342](https://github.com/YosefLab/scvi-tools/pull/1342)).

- Add `size_factor_key` to [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI"), [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI"), [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), and [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") ([\#1334](https://github.com/YosefLab/scvi-tools/pull/1334)).

- Add references to the scvi-tools journal publication to the README ([\#1338](https://github.com/YosefLab/scvi-tools/pull/1338), [\#1339](https://github.com/YosefLab/scvi-tools/pull/1339)).

- Addition of `scvi.model.utils.mde` ([\#1372](https://github.com/YosefLab/scvi-tools/pull/1372)) for faster visualization of scvi-tools embeddings.

- Documentation and user guide fixes ([\#1364](https://github.com/YosefLab/scvi-tools/pull/1364), [\#1361](https://github.com/YosefLab/scvi-tools/pull/1361))

- Fix for [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") when [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") was set up with a `labels_key` ([\#1354](https://github.com/YosefLab/scvi-tools/pull/1354))

- Updates to tutorials ([\#1369](https://github.com/YosefLab/scvi-tools/pull/1369), [\#1371](https://github.com/YosefLab/scvi-tools/pull/1371))

- Furo docs theme ([\#1290](https://github.com/YosefLab/scvi-tools/pull/1290))

- Add `scvi.model.JaxSCVI` and `scvi.module.JaxVAE`, drop Numba dependency for checking if data is count data ([\#1367](https://github.com/YosefLab/scvi-tools/pull/1367)).

#### Breaking changes

- The keyword argument `run_setup_anndata` has been removed from built-in datasets since there is no longer a model-agnostic `setup_anndata` method ([\#1237](https://github.com/YosefLab/scvi-tools/pull/1237)).

- The function `scvi.model._metrics.clustering_scores` has been removed due to incompatibility with

  new data handling ([\#1237](https://github.com/YosefLab/scvi-tools/pull/1237)).

- [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") now takes `unlabeled_category` as an argument to [`setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.setup_anndata "scvi.model.SCANVI.setup_anndata") rather than on initialization ([\#1237](https://github.com/YosefLab/scvi-tools/pull/1237)).

- `setup_anndata` is now a class method on model classes and requires specific function calls to ensure proper [`AnnDataManager`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager "scvi.data.AnnDataManager") setup and model save/load. Any model inheriting from [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass") will need to re-implement this method ([\#1237](https://github.com/YosefLab/scvi-tools/pull/1237)).

  - To adapt existing custom models to v0.15.0, one can reference the guidelines below. For some examples of how this was done for the existing models in the codebase, please reference the following PRs: ([\#1301](https://github.com/YosefLab/scvi-tools/pull/1301), [\#1302](https://github.com/YosefLab/scvi-tools/pull/1302)).

    - `scvi._CONSTANTS` has been changed to `scvi.REGISTRY_KEYS`.

    - `setup_anndata()` functions are now class functions and follow a specific structure. Please refer to [`setup_anndata()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.setup_anndata "scvi.model.SCVI.setup_anndata") for an example.

    - `scvi.data.get_from_registry()` has been removed. This method can be replaced by [`scvi.data.AnnDataManager.get_from_registry()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.get_from_registry "scvi.data.AnnDataManager.get_from_registry").

    - The setup dict stored directly on the AnnData object, `adata["_scvi"]`, has been deprecated. Instead, this information now lives in [`scvi.data.AnnDataManager.registry`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.registry "scvi.data.AnnDataManager.registry").

    - The data registry can be accessed at [`scvi.data.AnnDataManager.data_registry`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.data_registry "scvi.data.AnnDataManager.data_registry").

    - Summary stats can be accessed at [`scvi.data.AnnDataManager.summary_stats`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.summary_stats "scvi.data.AnnDataManager.summary_stats").

    - Any field-specific information (e.g. `adata.obs["categorical_mappings"]`) now lives in field-specific state registries. These can be retrieved via the function [`get_state_registry()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManager.html#scvi.data.AnnDataManager.get_state_registry "scvi.data.AnnDataManager.get_state_registry").

    - `register_tensor_from_anndata()` has been removed. To register tensors with no relevant `AnnDataField` subclass, create a new subclass of [`BaseAnnDataField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html#scvi.data.fields.BaseAnnDataField "scvi.data.fields.BaseAnnDataField") and add it to appropriate model’s `setup_anndata()` function.

#### Contributors

- [@jjhong922](https://github.com/jjhong922)

- [@adamgayoso](https://github.com/adamgayoso)

- [@watiss](https://github.com/watiss)

## Version 0.14

### New in 0.14.6 (2021-02-05)

Bug fixes, minor improvements of docs, code formatting.

#### Changes

- Update black formatting to the stable release ([\#1324](https://github.com/YosefLab/scvi-tools/pull/1324))

- Refresh readme, move tasks image to docs ([\#1311](https://github.com/YosefLab/scvi-tools/pull/1311)).

- Add a 0.14.5 release note to the index ([\#1296](https://github.com/YosefLab/scvi-tools/pull/1296)).

- Add test to ensure extra [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") training of a pre-trained [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") model does not change original model weights ([\#1284](https://github.com/YosefLab/scvi-tools/pull/1284)).

- Fix issue in [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") protein background prior initialization to not include protein measurements that are known to be missing ([\#1282](https://github.com/YosefLab/scvi-tools/pull/1282)).

- Upper-bound setuptools due to PyTorch import bug ([\#1309](https://github.com/YosefLab/scvi-tools/pull/1309)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@watiss](https://github.com/watiss)

- [@jjhong922](https://github.com/jjhong922)

### New in 0.14.5 (2021-11-22)

Bug fixes, new tutorials.

#### Changes

- Fix `kl_weight` floor for Pytorch-based models ([\#1269](https://github.com/YosefLab/scvi-tools/pull/1269)).

- Add support for more Pyro guides ([\#1267](https://github.com/YosefLab/scvi-tools/pull/1267)).

- Update scArches, harmonization tutorials, add basic R tutorial, tabula muris label transfer tutorial ([\#1274](https://github.com/YosefLab/scvi-tools/pull/1274)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

- [@watiss](https://github.com/watiss)

- [@vitkl](https://github.com/vitkl)

### New in 0.14.4 (2021-11-16)

Bug fixes, some tutorial improvements.

#### Changes

- `kl_weight` handling for Pyro-based models ([\#1242](https://github.com/YosefLab/scvi-tools/pull/1242)).

- Allow override of missing protein inference in [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") ([\#1251](https://github.com/YosefLab/scvi-tools/pull/1251)). This allows treating all 0s in a particular batch for one protein as biologically valid.

- Fix load documentation (e.g., [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.load "scvi.model.SCVI.load"), [`load()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI.load "scvi.model.TOTALVI.load")) ([\#1253](https://github.com/YosefLab/scvi-tools/pull/1253)).

- Fix model history on the load with Pyro-based models ([\#1255](https://github.com/YosefLab/scvi-tools/pull/1255)).

- Model construction tutorial uses new static setup anndata ([\#1257](https://github.com/YosefLab/scvi-tools/pull/1257)).

- Add a codebase overview figure to docs ([\#1231](https://github.com/YosefLab/scvi-tools/pull/1231)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

- [@watiss](https://github.com/watiss)

### New in 0.14.3 (2021-10-19)

Bug fix.

#### Changes

- Bug fix to [`BaseModelClass()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass") to retain tensors registered by `register_tensor_from_anndata` ([\#1235](https://github.com/YosefLab/scvi-tools/pull/1235)).

- Expose an instance of our `DocstringProcessor` to aid in documenting derived implementations of `setup_anndata` method ([\#1235](https://github.com/YosefLab/scvi-tools/pull/1235)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

- [@watiss](https://github.com/watiss)

### New in 0.14.2 (2021-10-18)

Bug fix and new tutorial.

#### Changes

- Bug fix in [`RNAStereoscope`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RNAStereoscope.html#scvi.external.RNAStereoscope "scvi.external.RNAStereoscope") where loss was computed with mean for a minibatch instead of the sum. This ensures reproducibility with the original implementation ([\#1228](https://github.com/YosefLab/scvi-tools/pull/1228)).

- New Cell2location contributed tutorial ([\#1232](https://github.com/YosefLab/scvi-tools/pull/1232)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

- [@vitkl](https://github.com/vitkl)

- [@watiss](https://github.com/watiss)

### New in 0.14.1 (2021-10-11)

Minor hotfixes.

#### Changes

- Filter out mitochrondrial genes as a preprocessing step in the Amortized LDA tutorial ([\#1213](https://github.com/YosefLab/scvi-tools/pull/1213))

- Remove `verbose=True` argument from early stopping callback ([\#1216](https://github.com/YosefLab/scvi-tools/pull/1216))

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@jjhong922](https://github.com/jjhong922)

- [@watiss](https://github.com/watiss)

### New in 0.14.0 (2021-10-07)

In this release, we have completely revamped the scvi-tools documentation website by creating a new set of user guides that provide:

1.  The math behind each method (in a succinct, online methods-like way)

2.  The relationship between the math and the functions associated with each model

3.  The relationship between math variables and code variables

Our previous User Guide has been renamed to Tutorials and contains all of our existing tutorials (including tutorials for developers).

Another noteworthy addition in this release is the implementation of the (amortized) Latent Dirichlet Allocation (aka LDA) model applied to single-cell gene expression data. We have also prepared a tutorial that demonstrates how to use this model, using a PBMC 10K dataset from 10x Genomics as an example application.

Lastly, in this release we have made a change to reduce user and developer confusion by making the previously global `setup_anndata` method a static class-specific method instead. This provides more clarity on which parameters are applicable for this call, for each model class. Below is a before/after for the DESTVI and TOTALVI model classes:

<figure id="id240" class="align-center">
<img src="https://docs.scvi-tools.org/en/stable/_images/setup_anndata_before_after.svg" alt="setup_anndata before and after" />
<figcaption aria-hidden="true"><p><code class="docutils literal notranslate">setup_anndata</code> before and after</p></figcaption>
</figure>

#### Changes

- Added fixes to support PyTorch Lightning 1.4 ([\#1103](https://github.com/YosefLab/scvi-tools/pull/1103))

- Simplified data handling in R tutorials with sceasy and addressed bugs in package installation ([\#1122](https://github.com/YosefLab/scvi-tools/pull/1122)).

- Moved library size distribution computation to model init ([\#1123](https://github.com/YosefLab/scvi-tools/pull/1123))

- Updated Contribution docs to describe how we backport patches ([\#1129](https://github.com/YosefLab/scvi-tools/pull/1129))

- Implemented Latent Dirichlet Allocation as a PyroModule ([\#1132](https://github.com/YosefLab/scvi-tools/pull/1132))

- Made `setup_anndata` a static method on model classes rather than one global function ([\#1150](https://github.com/YosefLab/scvi-tools/pull/1150))

- Used Pytorch Lightning’s `seed_everything` method to set seed ([\#1151](https://github.com/YosefLab/scvi-tools/pull/1151))

- Fixed a bug in [`PyroSampleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroSampleMixin.html#scvi.model.base.PyroSampleMixin "scvi.model.base.PyroSampleMixin") for posterior sampling ([\#1158](https://github.com/YosefLab/scvi-tools/pull/1158))

- Added CITE-seq datasets ([\#1182](https://github.com/YosefLab/scvi-tools/pull/1182))

- Added user guides to our documentation ([\#1127](https://github.com/YosefLab/scvi-tools/pull/1127), [\#1157](https://github.com/YosefLab/scvi-tools/pull/1157), [\#1180](https://github.com/YosefLab/scvi-tools/pull/1180), [\#1193](https://github.com/YosefLab/scvi-tools/pull/1193), [\#1183](https://github.com/YosefLab/scvi-tools/pull/1183), [\#1204](https://github.com/YosefLab/scvi-tools/pull/1204))

- Early stopping now prints the reason for stopping when applicable ([\#1208](https://github.com/YosefLab/scvi-tools/pull/1208))

#### Breaking changes

- `setup_anndata` is now an abstract method on model classes. Any model inheriting from [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base.BaseModelClass") will need to implement this method ([\#1150](https://github.com/YosefLab/scvi-tools/pull/1150))

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@talashuach](https://github.com/talashuach)

- [@jjhong922](https://github.com/jjhong922)

- [@watiss](https://github.com/watiss)

- [@mjayasur](https://github.com/mjayasur)

- [@vitkl](https://github.com/vitkl)

- [@galenxing](https://github.com/galenxing)

## Version 0.13

### New in 0.13.0 (2021-08-23)

#### Changes

- Added [`MULTIVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.MULTIVI.html#scvi.model.MULTIVI "scvi.model.MULTIVI") ([\#1115](https://github.com/YosefLab/scvi-tools/pull/1115), [\#1118](https://github.com/YosefLab/scvi-tools/pull/1118)).

- Documentation CSS tweaks ([\#1116](https://github.com/YosefLab/scvi-tools/pull/1116)).

#### Breaking changes

None!

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@talashuach](https://github.com/talashuach)

- [@jjhong922](https://github.com/jjhong922)

## Version 0.12

### New in 0.12.2 (2021-08-11)

#### Changes

- Updated `OrderedDict` typing import to support all Python 3.7 versions ([\#1114](https://github.com/YosefLab/scvi-tools/pull/1114)).

#### Breaking changes

None!

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@galenxing](https://github.com/galenxing)

- [@jjhong922](https://github.com/jjhong922)

### New in 0.12.1 (2021-07-29)

#### Changes

- Update Pytorch Lightning version dependency to `>=1.3,<1.4` ([\#1104](https://github.com/YosefLab/scvi-tools/pull/1104)).

#### Breaking changes

None!

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@galenxing](https://github.com/galenxing)

### New in 0.12.0 (2021-07-15)

This release adds features for tighter integration with Pyro for model development, fixes for [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO"), and other enhancements. Users of [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") are strongly encouraged to upgrade as previous bugs will affect performance.

#### Enhancements

- Add [`scvi.model.base.PyroSampleMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroSampleMixin.html#scvi.model.base.PyroSampleMixin "scvi.model.base.PyroSampleMixin") for easier posterior sampling with Pyro ([\#1059](https://github.com/YosefLab/scvi-tools/pull/1059)).

- Add [`scvi.model.base.PyroSviTrainMixin`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.PyroSviTrainMixin.html#scvi.model.base.PyroSviTrainMixin "scvi.model.base.PyroSviTrainMixin") for automated training of Pyro models ([\#1059](https://github.com/YosefLab/scvi-tools/pull/1059)).

- Ability to pass kwargs to [`Classifier`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html#scvi.module.Classifier "scvi.module.Classifier") when using [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") ([\#1078](https://github.com/YosefLab/scvi-tools/pull/1078)).

- Ability to get doublet predictions for simulated doublets in [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") ([\#1076](https://github.com/YosefLab/scvi-tools/pull/1076)).

- Add “comparison” column to differential expression results ([\#1074](https://github.com/YosefLab/scvi-tools/pull/1074)).

- Clarify [`CellAssign`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CellAssign.html#scvi.external.CellAssign "scvi.external.CellAssign") size factor usage. See class docstring.

#### Changes

- Update minimum Python version to `3.7.2` ([\#1082](https://github.com/YosefLab/scvi-tools/pull/1082)).

- Slight interface changes to [`PyroTrainingPlan`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.PyroTrainingPlan.html#scvi.train.PyroTrainingPlan "scvi.train.PyroTrainingPlan"). `"elbo_train"` and `"elbo_test"` are now the average over minibatches as ELBO should be on scale of full data and `optim_kwargs` can be set on initialization of training plan ([\#1059](https://github.com/YosefLab/scvi-tools/pull/1059), [\#1101](https://github.com/YosefLab/scvi-tools/pull/1101)).

- Use pandas’ read pickle function for pbmc dataset metadata loading ([\#1099](https://github.com/YosefLab/scvi-tools/pull/1099)).

- Adds `n_samples_overall` parameter to functions for denoised expression/accessibility/etc. This is used in during differential expression ([\#1090](https://github.com/YosefLab/scvi-tools/pull/1090)).

- Ignore configure optimizers warning when training Pyro-based models ([\#1064](https://github.com/YosefLab/scvi-tools/pull/1064)).

#### Bug fixes

- Fix scale of library size for simulated doublets and expression in [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") when using observed library size to train original [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") model ([\#1078](https://github.com/YosefLab/scvi-tools/pull/1078), [\#1085](https://github.com/YosefLab/scvi-tools/pull/1085)). Currently, library sizes in this case are not appropriately put on the log scale.

- Fix issue where anndata setup with a layer led to errors in [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") ([\#1098](https://github.com/YosefLab/scvi-tools/pull/1098)).

- Fix `adata` parameter of [`scvi.external.SOLO.from_scvi_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO.from_scvi_model "scvi.external.SOLO.from_scvi_model"), which previously did nothing ([\#1078](https://github.com/YosefLab/scvi-tools/pull/1078)).

- Fix default `max_epochs` of [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") when initializing using pre-trained model of [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") ([\#1079](https://github.com/YosefLab/scvi-tools/pull/1079)).

- Fix bug in `predict()` function of [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), which only occurred for soft predictions ([\#1100](https://github.com/YosefLab/scvi-tools/pull/1100)).

#### Breaking changes

None!

#### Contributors

- [@vitkl](https://github.com/vitkl)

- [@adamgayoso](https://github.com/adamgayoso)

- [@galenxing](https://github.com/galenxing)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@Munfred](https://github.com/Munfred)

- [@njbernstein](https://github.com/njbernstein)

- [@mjayasur](https://github.com/mjayasur)

## Version 0.11

### New in 0.11.0 (2021-05-23)

From the user perspective, this release features the new differential expression functionality (to be described in a manuscript). For now, it is accessible from [`differential_expression()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI.differential_expression "scvi.model.SCVI.differential_expression"). From the developer perspective, we made changes with respect to [`scvi.dataloaders.DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter") and surrounding the Pyro backend. Finally, we also made changes to adapt our code to PyTorch Lightning version 1.3.

#### Changes

- Pass `n_labels` to [`VAE`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.VAE.html#scvi.module.VAE "scvi.module.VAE") from [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") ([\#1055](https://github.com/YosefLab/scvi-tools/pull/1055)).

- Require PyTorch lightning \> 1.3, add relevant fixes ([\#1054](https://github.com/YosefLab/scvi-tools/pull/1054)).

- Add DestVI reference ([\#1060](https://github.com/YosefLab/scvi-tools/pull/1060)).

- Add PeakVI links to README ([\#1046](https://github.com/YosefLab/scvi-tools/pull/1046)).

- Automatic delta and eps computation in differential expression ([\#1043](https://github.com/YosefLab/scvi-tools/pull/1043)).

- Allow the doublet ratio parameter to be changed for used in SOLO ([\#1066](https://github.com/YosefLab/scvi-tools/pull/1066)).

#### Bug fixes

- Fix an issue where `transform_batch` options in [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") was accidentally altering the batch encoding in the encoder, which leads to poor results ([\#1072](https://github.com/YosefLab/scvi-tools/pull/1072)). This bug was introduced in version 0.9.0.

#### Breaking changes

These breaking changes do not affect the user API, though will impact model developers.

- Use PyTorch Lightning data modules for [`scvi.dataloaders.DataSplitter`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.DataSplitter.html#scvi.dataloaders.DataSplitter "scvi.dataloaders.DataSplitter") ([\#1061](https://github.com/YosefLab/scvi-tools/pull/1061)). This induces a breaking change in the way the data splitter is used. It is no longer callable and now has a `setup` method. See [`TrainRunner`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.train.TrainRunner.html#scvi.train.TrainRunner "scvi.train.TrainRunner") and its source code, which is straightforward.

- No longer require training plans to be initialized with `n_obs_training` argument ([\#1061](https://github.com/YosefLab/scvi-tools/pull/1061)). `n_obs_training` is now a property that can be set before actual training to rescale the loss.

- Log Pyro loss as `train_elbo` and sum over steps ([\#1071](https://github.com/YosefLab/scvi-tools/pull/1071))

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@romain-lopez](https://github.com/romain-lopez)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@talashuach](https://github.com/talashuach)

- [@cataclysmus](https://github.com/cataclysmus)

- [@njbernstein](https://github.com/njbernstein)

## Version 0.10

### New in 0.10.1 (2021-05-04)

#### Changes

- Includes new optional variance parameterization for the `Encoder` module ([\#1037](https://github.com/YosefLab/scvi-tools/pull/1037)).

- Provides a new way to select subpopulations for DE using Pandas queries ([\#1041](https://github.com/YosefLab/scvi-tools/pull/1041)).

- Update reference to peakVI ([\#1046](https://github.com/YosefLab/scvi-tools/pull/1046)).

- Pin Pytorch Lightning version to \<1.3

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@talashuach](https://github.com/talashuach)

### New in 0.10.0 (2021-04-20)

#### Changes

- PeakVI minor enhancements to differential accessibility and fix scArches support ([\#1019](https://github.com/YosefLab/scvi-tools/pull/1019))

- Add DestVI to the codebase ([\#1011](https://github.com/YosefLab/scvi-tools/pull/1011))

- Versioned tutorial links ([\#1005](https://github.com/YosefLab/scvi-tools/pull/1005))

- Remove old VAEC ([\#1006](https://github.com/YosefLab/scvi-tools/pull/1006))

- Use `.numpy()` to convert torch tensors to numpy ndarrays ([\#1016](https://github.com/YosefLab/scvi-tools/pull/1016))

- Support backed AnnData ([\#1017](https://github.com/YosefLab/scvi-tools/pull/1017)), just load anndata with `scvi.data.read_h5ad(path, backed='r+')`

- Solo interface enhancements ([\#1009](https://github.com/YosefLab/scvi-tools/pull/1009))

- Updated README ([\#1028](https://github.com/YosefLab/scvi-tools/pull/1028))

- Use Python warnings instead of logger warnings ([\#1021](https://github.com/YosefLab/scvi-tools/pull/1021))

- Change totalVI protein background default to `False` is fewer than 10 proteins used ([\#1034](https://github.com/YosefLab/scvi-tools/pull/1034))

#### Bug fixes

- Fix `SaveBestState` warning ([\#1024](https://github.com/YosefLab/scvi-tools/pull/1025))

- New default SCANVI max epochs if loaded with pretrained SCVI model ([\#1025](https://github.com/YosefLab/scvi-tools/pull/1025)), restore old `<v0.9` behavior.

- Fix marginal log likelihood computation, which was only being computed on the final minibatch of a dataloader. This bug was introduced in the `0.9.X` versions ([\#1033](https://github.com/YosefLab/scvi-tools/pull/1033)).

- Fix bug where extra categoricals were not properly extended in `transfer_anndata_setup` ([\#1030](https://github.com/YosefLab/scvi-tools/pull/1033)).

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@romain-lopez](https://github.com/romain-lopez)

- [@talashuach](https://github.com/talashuach)

- [@mjayasur](https://github.com/mjayasur)

- [@wukathy](https://github.com/wukathy)

- [@PierreBoyeau](https://github.com/PierreBoyeau)

- [@morris-frank](https://github.com/morris-frank)

## Version 0.9

### New in 0.9.1 (2021-03-20)

#### Changes

- Update Pyro module backend to better enforce usage of `model` and `guide`, automate passing of number of training examples to Pyro modules ([\#990](https://github.com/YosefLab/scvi-tools/pull/990))

- Minimum Pyro version bumped ([\#988](https://github.com/YosefLab/scvi-tools/pull/988))

- Improve docs’ clarity ([\#989](https://github.com/YosefLab/scvi-tools/pull/989))

- Add glossary to developer user guide ([\#999](https://github.com/YosefLab/scvi-tools/pull/999))

- Add num threads config option to `scvi.settings` ([\#1001](https://github.com/YosefLab/scvi-tools/pull/1001))

- Add CellAssign tutorial ([\#1004](https://github.com/YosefLab/scvi-tools/pull/1004))

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@galenxing](https://github.com/galenxing)

- [@mjayasur](https://github.com/mjayasur)

- [@wukathy](https://github.com/wukathy)

### New in 0.9.0 (2021-03-03)

This release features our new software development kit for building new probabilistic models. Our hope is that others will be able to develop new models by importing scvi-tools into their own packages.

#### Important changes

From the user perspective, there are two package-wide API breaking changes and one [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") specific breaking change enumerated below. From the method developer perspective, the entire model backend has been revamped using PyTorch Lightning, and no old code will be compatible with this and future versions. Also, we dropped support for Python 3.6.

##### Breaking change: The `train` method

- `n_epochs` is now `max_epochs` for consistency with PytorchLightning and to better reflect the functionality of the parameter.

- `use_cuda` is now `use_gpu` for consistency with PytorchLightning.

- `frequency` is now `check_val_every_n_epoch` for consistency with PytorchLightning.

- `train_fun_kwargs` and `kwargs` throughout the `train()` methods in the codebase have been removed and various arguments have been reorganized into `plan_kwargs` and `trainer_kwargs`. Generally speaking, `plan_kwargs` deal with model optimization like kl warmup, while `trainer_kwargs` deal with the actual training loop like early stopping.

##### Breaking change: GPU handling

- `use_cuda` was removed from the init of each model and was not replaced by `use_gpu`. By default, every model is initialized on CPU but can be moved to a device via `model.to_device()`. If a model is trained with `use_gpu=True` the model will remain on the GPU after training.

- When loading saved models, scvi-tools will always attempt to load the model on GPU unless otherwise specified.

- We now support specifying which GPU device to use if there are multiple available GPUs.

##### Breaking change: [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI")

- [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") no longer pretrains an [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") model by default. This functionality however is preserved via the new [`from_scvi_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.from_scvi_model "scvi.model.SCANVI.from_scvi_model") method.

- `n_epochs_unsupervised` and `n_epochs_semisupervised` have been removed from `train`. It has been replaced with `max_epochs` for semisupervised training.

- `n_samples_per_label` is a new argument which will subsample the number of labeled training examples to train on per label each epoch.

#### New Model Implementations

- [`PEAKVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.PEAKVI.html#scvi.model.PEAKVI "scvi.model.PEAKVI") implementation ([\#877](https://github.com/YosefLab/scvi-tools/pull/887), [\#921](https://github.com/YosefLab/scvi-tools/pull/921))

- [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO") implementation ([\#923](https://github.com/YosefLab/scvi-tools/pull/923), [\#933](https://github.com/YosefLab/scvi-tools/pull/933))

- [`CellAssign`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.CellAssign.html#scvi.external.CellAssign "scvi.external.CellAssign") implementation ([\#940](https://github.com/YosefLab/scvi-tools/pull/940))

- [`RNAStereoscope`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.RNAStereoscope.html#scvi.external.RNAStereoscope "scvi.external.RNAStereoscope") and [`SpatialStereoscope`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SpatialStereoscope.html#scvi.external.SpatialStereoscope "scvi.external.SpatialStereoscope") implementation ([\#889](https://github.com/YosefLab/scvi-tools/pull/889), [\#959](https://github.com/YosefLab/scvi-tools/pull/959))

- Pyro integration via [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base.PyroBaseModuleClass") ([\#895](https://github.com/YosefLab/scvi-tools/pull/895) [\#903](https://github.com/YosefLab/scvi-tools/pull/903), [\#927](https://github.com/YosefLab/scvi-tools/pull/927), [\#931](https://github.com/YosefLab/scvi-tools/pull/931))

#### Enhancements

- [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") bug fixes ([\#879](https://github.com/YosefLab/scvi-tools/pull/879))

- [`GIMVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.GIMVI.html#scvi.external.GIMVI "scvi.external.GIMVI") moved to external api ([\#885](https://github.com/YosefLab/scvi-tools/pull/885))

- [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI"), [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI"), and [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") now support multiple covariates ([\#886](https://github.com/YosefLab/scvi-tools/pull/886))

- Added callback for saving the best state of a model ([\#887](https://github.com/YosefLab/scvi-tools/pull/887))

- Option to disable progress bar ([\#905](https://github.com/YosefLab/scvi-tools/pull/905))

- load() documentation improvements ([\#913](https://github.com/YosefLab/scvi-tools/pull/913))

- updated tutorials, guides, documentation ([\#924](https://github.com/YosefLab/scvi-tools/pull/924), [\#925](https://github.com/YosefLab/scvi-tools/pull/925), [\#929](https://github.com/YosefLab/scvi-tools/pull/929), [\#934](https://github.com/YosefLab/scvi-tools/pull/934), [\#947](https://github.com/YosefLab/scvi-tools/pull/947), [\#971](https://github.com/YosefLab/scvi-tools/pull/971))

- the track is now public ([\#938](https://github.com/YosefLab/scvi-tools/pull/938))

- [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") now logs classification loss ([\#966](https://github.com/YosefLab/scvi-tools/pull/966))

- get_likelihood_parameter() bug ([\#967](https://github.com/YosefLab/scvi-tools/pull/967))

- model.history is now pandas DataFrames ([\#949](https://github.com/YosefLab/scvi-tools/pull/949))

#### Contributors

- [@adamgayoso](https://github.com/adamgayoso)

- [@galenxing](https://github.com/galenxing)

- [@romain-lopez](https://github.com/romain-lopez)

- [@wukathy](https://github.com/wukathy)

- [@giovp](https://github.com/giovp)

- [@njbernstein](https://github.com/njbernstein)

- [@saketkc](https://github.com/saketkc)

## Version 0.8

### New in 0.8.1 (2020-12-23)

#### Enhancements

- `freeze_classifier` option in [`load_query_data()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.load_query_data "scvi.model.SCANVI.load_query_data") for the case when

- `weight_decay` passed to [`train()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI.train "scvi.model.SCANVI.train") also passes to `ClassifierTrainer`

### New in 0.8.0 (2020-12-17)

#### Enhancements

##### Online updates of [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI"), [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI"), and [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") with the scArches method

It is now possible to iteratively update these models with new samples without altering the model for the “reference” population. Here we use the [scArches method](https://github.com/theislab/scarches). For usage, please see the tutorial in the user guide.

To enable scArches in our models, we added a few new options. The first is `encode_covariates`, which is an `SCVI` option to encode the one-hotted batch covariate. We also allow users to exchange batch norm in the encoder and decoder with layer norm, which can be though of as batch norm but per cell. As the layer norm we use has no parameters, it’s a bit faster than models with batch norm. We find few differences between using batch norm or layer norm in our models, though we have kept defaults the same in this case. To run scArches effectively, batch norm should be exchanged with layer norm.

##### Empirical initialization of protein background parameters with totalVI

The learned prior parameters for the protein background were randomly initialized. Now, they can be set with the `empirical_protein_background_prior` option in [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI"). This option fits a two-component Gaussian mixture model per cell, separating those proteins that are background for the cell and those that are foreground, and aggregates the learned mean and variance of the smaller component across cells. This computation is done per batch, if the `batch_key` was registered. We emphasize this is just for the initialization of a learned parameter in the model.

##### Use the observed library size option

Many of our models like `SCVI`, `SCANVI`, and [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") learn a latent library size variable. The option `use_observed_lib_size` may now be passed on model initialization. We have set this as `True` by default, as we see no regression in performance, and training is a bit faster.

#### Important changes

- To facilitate these enhancements, saved [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") models from previous versions will not load properly. This is due to an architecture change of the totalVI encoder, related to latent library size handling.

- The default latent distribution for [`TOTALVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.TOTALVI.html#scvi.model.TOTALVI "scvi.model.TOTALVI") is now `"normal"`.

- Autotune was removed from this release. We could not maintain the code given the new API changes, and we will soon have alternative ways to tune hyperparameters.

- Protein names during `setup_anndata` are now stored in `adata.uns["_scvi"]["protein_names"]`, instead of `adata.uns["scvi_protein_names"]`.

#### Bug fixes

- Fixed an issue where the unlabeled category affected the SCANVI architecture prior distribution. Unfortunately, by fixing this bug, loading previously trained (\<v0.8.0) [`SCANVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCANVI.html#scvi.model.SCANVI "scvi.model.SCANVI") models will fail.

## Version 0.7

### New in 0.7.1 (2020-10-20)

This small update provides access to our new Discourse forum from the documentation.

### New in 0.7.0 (2020-10-14)

Scvi is now scvi-tools. Version 0.7 introduces many breaking changes. The best way to learn how to use scvi-tools is with our documentation and tutorials.

- New high-level API and data loading, please see tutorials and examples for usage.

- `GeneExpressionDataset` and associated classes have been removed.

- Built-in datasets now return `AnnData` objects.

- `scvi-tools` now relies entirely on the \[AnnData\] format.

- `scvi.models` has been moved to `scvi.core.module`.

- `Posterior` classes have been reduced to wrappers on `DataLoaders`

- `scvi.inference` has been split to `scvi.core.data_loaders` for `AnnDataLoader` classes and `scvi.core.trainers` for trainer classes.

- Usage of classes like `Trainer` and `AnnDataLoader` now require the `AnnData` data object as input.

## Pre-Version 0.7

### scvi History

The scvi-tools package used to be scvi. This page commemorates all the hard work on the scvi package by our numerous contributors.

#### Contributors

- [@romain](https://github.com/romain-lopez)

- [@adam](https://github.com/adamgayoso)

- [@eddie](https://github.com/Edouard360)

- [@jeff](https://github.com/jeff-regier)

- [@pierre](https://github.com/PierreBoyeau)

- [@max](https://github.com/maxime1310)

- [@yining](https://github.com/imyiningliu)

- [@gabriel](https://github.com/gabmis)

- [@achille](https://github.com/ANazaret)

- [@chenling](https://github.com/chenlingantelope)

- [@jules](https://github.com/jules-samaran)

- [@david-kelley](https://github.com/davek44)

- [@william-yang](https://github.com/triyangle)

- [@oscar](https://github.com/oscarclivio)

- [@casey-greene](https://github.com/cgreene)

- [@jamie-morton](https://github.com/mortonjt)

- [@valentine-svensson](https://github.com/vals)

- [@stephen-flemming](https://github.com/sjfleming)

- [@michael-raevsky](https://github.com/raevskymichail)

- [@james-webber](https://github.com/jamestwebber)

- [@galen](https://github.com/galenxing)

- [@francesco-brundu](https://github.com/fbrundu)

- [@primoz-godec](https://github.com/PrimozGodec)

- [@eduardo-beltrame](https://github.com/Munfred)

- [@john-reid](https://github.com/JohnReid)

- [@han-yuan](https://github.com/hy395)

- [@gokcen-eraslan](https://github.com/gokceneraslan)

#### 0.6.7 (2020-8-05)

- downgrade anndata\>=0.7 and scanpy\>=1.4.6 [@galen](https://github.com/galenxing)

- make loompy optional, raise skmisc import error [@adam](https://github.com/adamgayoso)

- fix PBMCDataset download bug [@galen](https://github.com/galenxing)

- fix AnnDatasetFromAnnData \_X in adata.obs bug [@galen](https://github.com/galenxing)

#### 0.6.6 (2020-7-08)

- add tqdm to within cluster DE genes [@adam](https://github.com/adamgayoso)

- restore tqdm to use a simple bar instead of ipywidget [@adam](https://github.com/adamgayoso)

- move to numpydoc for docstrings [@adam](https://github.com/adamgayoso)

- update issues templates [@adam](https://github.com/adamgayoso)

- Poisson variable gene selection [@valentine-svensson](https://github.com/vals)

- BrainSmallDataset set default save_path_10X [@gokcen-eraslan](https://github.com/gokceneraslan)

- train_size must be a float between 0.0 and 1.0 [@galen](https://github.com/galenxing)

- bump dependency versions [@galen](https://github.com/galenxing)

- remove reproducibility notebook [@galen](https://github.com/galenxing)

- fix scanVI dataloading [@pierre](https://github.com/PierreBoyeau)

#### 0.6.5 (2020-5-10)

- updates to totalVI posterior functions and notebooks [@adam](https://github.com/adamgayoso)

- update seurat v3 HVG selection now using skmisc loess [@adam](https://github.com/adamgayoso)

#### 0.6.4 (2020-4-14)

- add back Python 3.6 support [@adam](https://github.com/adamgayoso)

- get_sample_scale() allows gene selection [@valentine-svensson](https://github.com/vals)

- bug fix to the dataset to anndata method with how cell measurements are stored [@adam](https://github.com/adamgayoso)

- fix requirements [@adam](https://github.com/adamgayoso)

#### 0.6.3 (2020-4-01)

- bug in the version for Louvain in setup.py [@adam](https://github.com/adamgayoso)

#### 0.6.2 (2020-4-01)

- update highly variable gene selection to handle sparse matrices [@adam](https://github.com/adamgayoso)

- update DE docstrings [@pierre](https://github.com/PierreBoyeau)

- improve posterior save load to also handle subclasses [@pierre](https://github.com/PierreBoyeau)

- Create NB and ZINB distributions with torch and refactor code accordingly [@pierre](https://github.com/PierreBoyeau)

- typos in autozivae [@achille](https://github.com/ANazaret)

- bug in csc sparse matrices in anndata data loader [@adam](https://github.com/adamgayoso)

#### 0.6.1 (2020-3-13)

- handles gene and cell attributes with the same name [@han-yuan](https://github.com/hy395)

- fixes anndata overwriting when loading [@adam](https://github.com/adamgayoso), [@pierre](https://github.com/PierreBoyeau)

- formatting in basic tutorial [@adam](https://github.com/adamgayoso)

#### 0.6.0 (2020-2-28)

- updates on TotalVI and LDVAE [@adam](https://github.com/adamgayoso)

- fix documentation, compatibility and diverse bugs [@adam](https://github.com/adamgayoso), [@pierre](https://github.com/PierreBoyeau) [@romain](https://github.com/romain-lopez)

- fix for external module on scanpy [@galen](https://github.com/galenxing)

#### 0.5.0 (2019-10-17)

- do not automatically upper case genes [@adam](https://github.com/adamgayoso)

- AutoZI [@oscar](https://github.com/oscarclivio)

- Made the intro tutorial more user-friendly [@adam](https://github.com/adamgayoso)

- Tests for LDVAE notebook [@adam](https://github.com/adamgayoso)

- black codebase [@achille](https://github.com/ANazaret) [@gabriel](https://github.com/gabmis) [@adam](https://github.com/adamgayoso)

- fix compatibility issues with sklearn and numba [@romain](https://github.com/romain-lopez)

- fix Anndata [@francesco-brundu](https://github.com/fbrundu)

- docstring, totalVI, totalVI notebook and CITE-seq data [@adam](https://github.com/adamgayoso)

- fix type [@eduardo-beltrame](https://github.com/Munfred)

- fixing installation guide [@jeff](https://github.com/jeff-regier)

- improved error message for dispersion [@stephen-flemming](https://github.com/sjfleming)

#### 0.4.1 (2019-08-03)

- docstring [@achille](https://github.com/ANazaret)

- differential expression [@oscar](https://github.com/oscarclivio) [@pierre](https://github.com/PierreBoyeau)

#### 0.4.0 (2019-07-25)

- gimVI [@achille](https://github.com/ANazaret)

- synthetic correlated datasets, fixed bug in marginal log likelihood [@oscar](https://github.com/oscarclivio)

- autotune, dataset enhancements [@gabriel](https://github.com/gabmis)

- documentation [@jeff](https://github.com/jeff-regier)

- more consistent posterior API, docstring, validation set [@adam](https://github.com/adamgayoso)

- fix anndataset [@michael-raevsky](https://github.com/raevskymichail)

- linearly decoded VAE [@valentine-svensson](https://github.com/vals)

- support for scanpy, fixed bugs, dataset enhancements [@achille](https://github.com/ANazaret)

- fix filtering bug, synthetic correlated datasets, docstring, differential expression [@pierre](https://github.com/PierreBoyeau)

- better docstring [@jamie-morton](https://github.com/mortonjt)

- classifier based on library size for doublet detection [@david-kelley](https://github.com/davek44)

#### 0.3.0 (2019-05-03)

- corrected notebook [@jules](https://github.com/jules-samaran)

- added UMAP and updated harmonization code [@chenling](https://github.com/chenlingantelope) [@romain](https://github.com/romain-lopez)

- support for batch indices in csvdataset [@primoz-godec](https://github.com/PrimozGodec)

- speeding up likelihood computations [@william-yang](https://github.com/triyangle)

- better anndata interop [@casey-greene](https://github.com/cgreene)

- early stopping based on classifier accuracy [@david-kelley](https://github.com/davek44)

#### 0.2.4 (2018-12-20)

- updated to torch v1 [@jules](https://github.com/jules-samaran)

- added stress tests for harmonization [@chenling](https://github.com/chenlingantelope)

- fixed autograd breaking [@romain](https://github.com/romain-lopez)

- make removal of empty cells more efficient [@john-reid](https://github.com/JohnReid)

- switch to os.path.join [@casey-greene](https://github.com/cgreene)

#### 0.2.2 (2018-11-08)

- added baselines and datasets for sMFISH imputation [@jules](https://github.com/jules-samaran)

- added harmonization content [@chenling](https://github.com/chenlingantelope)

- fixing bugs on DE [@romain](https://github.com/romain-lopez)

#### 0.2.0 (2018-09-04)

- annotation notebook [@eddie](https://github.com/Edouard360)

- Memory footprint management [@jeff](https://github.com/jeff-regier)

- updated early stopping [@max](https://github.com/maxime1310)

- docstring [@james-webber](https://github.com/jamestwebber)

#### 0.1.6 (2018-08-08)

- MMD and adversarial inference wrapper [@eddie](https://github.com/Edouard360)

- Documentation [@jeff](https://github.com/jeff-regier)

- smFISH data imputation [@max](https://github.com/maxime1310)

#### 0.1.5 (2018-07-24)

- Dataset additions [@eddie](https://github.com/Edouard360)

- Documentation [@yining](https://github.com/imyiningliu)

- updated early stopping [@max](https://github.com/maxime1310)

#### 0.1.3 (2018-06-22)

- Notebook enhancement [@yining](https://github.com/imyiningliu)

- Semi-supervision [@eddie](https://github.com/Edouard360)

#### 0.1.2 (2018-06-13)

- First release on PyPi

- Skeleton code and dependencies [@jeff](https://github.com/jeff-regier)

- Unit tests [@max](https://github.com/maxime1310)

- PyTorch implementation of scVI [@eddie](https://github.com/Edouard360) [@max](https://github.com/maxime1310)

- Dataset preprocessing [@eddie](https://github.com/Edouard360) [@max](https://github.com/maxime1310) [@yining](https://github.com/imyiningliu)

#### 0.1.0 (2017-09-05)

- First scVI TensorFlow version [@romain](https://github.com/romain-lopez)
