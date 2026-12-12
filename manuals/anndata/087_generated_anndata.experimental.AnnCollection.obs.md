# anndata.experimental.AnnCollection.obs

> Source: https://anndata.scverse.org/en/stable/generated/anndata.experimental.AnnCollection.obs.html

property AnnCollection.obs: [DataFrame](https://pandas.pydata.org/docs/reference/api/pandas.DataFrame.html#pandas.DataFrame "(in pandas v3.1)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/experimental/multi_files/_anncollection.py#L884-L891)  
One-dimensional annotation of observations.

If `join_obs` was set to “inner” and “outer”, subset objects’ `.obs` will point to this `.obs`; otherwise, to `.obs` of the underlying objects (`adatas`).
