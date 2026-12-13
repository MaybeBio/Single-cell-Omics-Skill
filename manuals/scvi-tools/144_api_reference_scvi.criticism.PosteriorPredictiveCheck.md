# scvi.criticism.PosteriorPredictiveCheck

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.criticism.PosteriorPredictiveCheck.html

# scvi.criticism.PosteriorPredictiveCheck

class scvi.criticism.PosteriorPredictiveCheck(*adata*, *models_dict*, *count_layer_key=None*, *n_samples=10*, *indices=None*, *modality=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_ppc.py#L49-L481)
Posterior predictive checks for comparing scRNA-seq generative models.

Parameters:
**adata** [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") \| [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)")
[`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.14.0)") or [`MuData`](https://mudata.scverse.org/stable/generated/mudata.MuData.html#mudata.MuData "(in mudata v0.4.2)") object with raw counts in either `adata.X` or `adata.layers`.

**models_dict** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`BaseModelClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.base.BaseModelClass.html#scvi.model.base.BaseModelClass "scvi.model.base._base_model.BaseModelClass")\]
Dictionary of models to compare.

**count_layer_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Key in `adata.layers` to use as raw counts. If `None`, defaults to `adata.X`.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Number of posterior predictive samples to generate.

**indices** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Indices of observations in `adata` to subset to before generating posterior predictive samples and computing metrics. If `None`, defaults to all observations in `adata`.

**modality** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Modality to use for posterior predictive samples. Needs to be defined if using MuData

## Methods table

|                                                                                                                                                                                      |                                                                                |
|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`calibration_error`](#scvi.criticism.PosteriorPredictiveCheck.calibration_error "scvi.criticism.PosteriorPredictiveCheck.calibration_error")(\[confidence_intervals\])              | Calibration error for each observed count.                                     |
| [`coefficient_of_variation`](#scvi.criticism.PosteriorPredictiveCheck.coefficient_of_variation "scvi.criticism.PosteriorPredictiveCheck.coefficient_of_variation")(\[dim\])          | Calculate the coefficient of variation (CV) for each model and the raw counts. |
| [`differential_expression`](#scvi.criticism.PosteriorPredictiveCheck.differential_expression "scvi.criticism.PosteriorPredictiveCheck.differential_expression")(\[de_groupby, ...\]) | Compute differential expression (DE) metrics.                                  |
| [`zero_fraction`](#scvi.criticism.PosteriorPredictiveCheck.zero_fraction "scvi.criticism.PosteriorPredictiveCheck.zero_fraction")()                                                  | Fraction of zeros in raw counts for a specific gene                            |

## Methods

PosteriorPredictiveCheck.calibration_error(*confidence_intervals=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_ppc.py#L224-L275)
Calibration error for each observed count.

For a series of credible intervals of the samples, the fraction of observed counts that fall within the credible interval is computed. The calibration error is then the squared difference between the observed fraction and the true interval width.

For this metric, lower is better.

Parameters:
**confidence_intervals** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")\] \| [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `None`)
List of confidence intervals to compute calibration error for. E.g., \[0.01, 0.02, 0.98, 0.99\]

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Notes

This does not work on sparse data and can cause large memory usage.

<!-- -->

PosteriorPredictiveCheck.coefficient_of_variation(*dim='cells'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_ppc.py#L184-L215)
Calculate the coefficient of variation (CV) for each model and the raw counts.

The CV is computed over the cells or features dimension per sample. The mean CV is then computed over all samples.

Parameters:
**dim** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'cells'`, `'features'`\] (default: `'cells'`)
Dimension to compute CV over.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

<!-- -->

PosteriorPredictiveCheck.differential_expression(*de_groupby=None*, *de_method='t-test'*, *n_samples=1*, *cell_scale_factor=10000.0*, *p_val_thresh=0.001*, *n_top_genes_fallback=100*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_ppc.py#L277-L481)
Compute differential expression (DE) metrics.

If n_samples \> 1, all metrics are averaged over a posterior predictive dataset.

Parameters:
**de_groupby** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
The column name in `adata_obs_raw` that contains the groupby information.

**de_method** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'t-test'`)
The DE method to use. See [`rank_genes_groups()`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.tl.rank_genes_groups.html#scanpy.tl.rank_genes_groups "(in Scanpy v1.13.0)") for more details.

**n_samples** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1`)
The number of posterior predictive samples to use for the DE analysis.

**cell_scale_factor** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `10000.0`)
The cell scale factor to use for normalization before DE.

**p_val_thresh** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.001`)
The p-value threshold to use for the DE analysis.

**n_top_genes_fallback** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `100`)
The number of top genes to use for the DE analysis if the number of genes with a p-value \< p_val_thresh is zero.

<!-- -->

PosteriorPredictiveCheck.zero_fraction()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/criticism/_ppc.py#L217-L222)
Fraction of zeros in raw counts for a specific gene

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")
