# scvi.external.scviva.differential_expression.DifferentialExpressionResults

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.scviva.differential_expression.DifferentialExpressionResults.html

# scvi.external.scviva.differential_expression.DifferentialExpressionResults

class scvi.external.scviva.differential_expression.DifferentialExpressionResults(*gpc*, *g1_g2*, *g1_n1*, *n1_g2*, *n1_n2=None*, *n1_index=None*, *n2_index=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L12-L259)
Bases:

Dataclass for storing the results of the differential expression analysis, including the GP classifier

## Attributes table

|                                                                                                                                                                                          |     |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`n1_index`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_index "scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_index") |     |
| [`n1_n2`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_n2 "scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_n2")          |     |
| [`n2_index`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.n2_index "scvi.external.scviva.differential_expression.DifferentialExpressionResults.n2_index") |     |
| [`gpc`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.gpc "scvi.external.scviva.differential_expression.DifferentialExpressionResults.gpc")                |     |
| [`g1_g2`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.g1_g2 "scvi.external.scviva.differential_expression.DifferentialExpressionResults.g1_g2")          |     |
| [`g1_n1`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.g1_n1 "scvi.external.scviva.differential_expression.DifferentialExpressionResults.g1_n1")          |     |
| [`n1_g2`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_g2 "scvi.external.scviva.differential_expression.DifferentialExpressionResults.n1_g2")          |     |

## Methods table

|                                                                                                                                                                                                                        |                                                                                           |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| [`gpc_info`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.gpc_info "scvi.external.scviva.differential_expression.DifferentialExpressionResults.gpc_info")()                             | Print the log marginal likelihood value and the kernel of the Gaussian Process Classifier |
| [`plot`](#scvi.external.scviva.differential_expression.DifferentialExpressionResults.plot "scvi.external.scviva.differential_expression.DifferentialExpressionResults.plot")(\[X, y, filter, background_filter, ...\]) | Plot the results of the differential expression analysis.                                 |

## Attributes

DifferentialExpressionResults.n1_index: [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L23-L23)

<!-- -->

DifferentialExpressionResults.n1_n2: [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L22-L22)

<!-- -->

DifferentialExpressionResults.n2_index: [ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L24-L24)

<!-- -->

DifferentialExpressionResults.gpc: [GaussianProcessClassifier](https://scikit-learn.org/stable/modules/generated/sklearn.gaussian_process.GaussianProcessClassifier.html#sklearn.gaussian_process.GaussianProcessClassifier "(in scikit-learn v1.9)")

<!-- -->

DifferentialExpressionResults.g1_g2: [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

DifferentialExpressionResults.g1_n1: [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

<!-- -->

DifferentialExpressionResults.n1_g2: [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

## Methods

DifferentialExpressionResults.gpc_info()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L26-L33)
Print the log marginal likelihood value and the kernel of the Gaussian Process Classifier

<!-- -->

DifferentialExpressionResults.plot(*X=None*, *y=None*, *filter=None*, *background_filter=None*, *markersize=50*, *fontsize=10*, *chosen_colormap='seismic'*, *path_to_save=None*, *show_plot=True*, *dpi=1000*, *margin=0.1*, *manual_limits=None*, *legend_loc='upper right'*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/scviva/differential_expression/_results_dataclass.py#L35-L259)
Plot the results of the differential expression analysis.

Parameters:
**X** [`DataFrame`](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Design matrix: log fold changes for group 1 vs group 2 and neighbors 1 vs group 2. If None, the design matrix from the classifier is used.

**y** [`Series`](https://pandas.pydata.org/docs/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Labels: FDR values for group 1 vs neighbors 1. If None, the labels from the classifier are used.

**filter** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Genes to include in the plot.

**background_filter** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Genes to include in the plot as background.

**markersize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
Size of the markers.

**fontsize** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `10`)
Font size for the gene names.

**chosen_colormap** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'seismic'`)
Colormap to use for the decision boundary.

**path_to_save** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Path to save the plot.

**show_plot** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
Whether to show the plot. Default: True.

**dpi** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `1000`)
Resolution of the saved plot.

**margin** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") (default: `0.1`)
Margin to add to the plot limits.

**manual_limits** [`tuple`](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Manual limits for the plot.

**legend_loc** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'upper right'`)
Location of the legend.

Return type:
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

Returns:
None
