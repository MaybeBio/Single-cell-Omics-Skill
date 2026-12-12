# scanpy.metrics.confusion_matrix

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.metrics.confusion_matrix.html

scanpy.metrics.confusion_matrix(*orig*, *new*, *data=None*, *\**, *normalize=True*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/metrics/_metrics.py#L34-L110)  
Given an original and new set of labels, create a labelled confusion matrix.

Parameters `orig` and `new` can either be entries in data or categorical arrays of the same size.

Parameters:  
**orig** [`Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")  
Original labels.

**new** [`Series`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.Series.html#pandas.Series "(in pandas v3.1)") \| [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.15)")  
New labels.

**data** [`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)  
Optional dataframe to fill entries from.

**normalize** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)  
Should the confusion matrix be normalized?

Return type:  
[`DataFrame`](https://pandas.pydata.org/pandas-docs/stable/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")

Examples

    import scanpy as sc; import seaborn as sns
    pbmc = sc.datasets.pbmc68k_reduced()
    cmtx = sc.metrics.confusion_matrix("bulk_labels", "louvain", pbmc.obs)
    sns.heatmap(cmtx)

    <Axes: xlabel='louvain', ylabel='bulk_labels'>

![](https://scanpy.scverse.org/en/stable/_images/8d1262b71eb7ff49ed3f3b775b3a6b14c89dbad8375c982b6c68780dac86b0e7.png)
