# anndata.AnnData.layers

> Source: https://anndata.scverse.org/en/stable/generated/anndata.AnnData.layers.html

property AnnData.layers: [Layers](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)") \| [LayersView](https://docs.python.org/3/library/collections.abc.html#collections.abc.Mapping "(in Python v3.15)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_core/anndata.py#L695-L722)  
Dictionary-like object with values of the same dimensions as [`X`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.X.html#anndata.AnnData.X "anndata.AnnData.X").

Layers in AnnData are inspired by loompy’s [Layers](https://linnarssonlab.org/loompy/apiwalkthrough/index.html#loomlayers "(in loompy v3.0)").

Return the layer named `"unspliced"`:

    adata.layers["unspliced"]

Create or replace the `"spliced"` layer:

    adata.layers["spliced"] = ...

Assign the 10th column of layer `"spliced"` to the variable a:

    a = adata.layers["spliced"][:, 10]

Delete the `"spliced"` layer:

    del adata.layers["spliced"]

Return layers’ names:

    adata.layers.keys()
