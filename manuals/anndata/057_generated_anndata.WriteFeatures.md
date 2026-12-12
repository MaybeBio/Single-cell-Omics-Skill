# anndata.WriteFeatures

> Source: https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html

class anndata.WriteFeatures(*\*values*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L10-L41)  
Bases: [`Flag`](https://docs.python.org/3/library/enum.html#enum.Flag "(in Python v3.15)")

Fine-grained write behavior: one flag per on-disk feature.

Pass a combination of these to a write function’s `compat` argument to pick features individually. Flags you leave out are disabled, so to add one to a profile, combine it with the profile’s [`features`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat.features "anndata.WriteCompat.features"), e.g. `WriteCompat.DEFAULT.features | WriteFeatures.ACCESSOR`.

Attributes

ACCESSOR = 1[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L18-L19)  
Write [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "anndata.acc") accessors using the `accessor` encoding (anndata ≥0.14).

INDEXED_KEYS = 2[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L21-L28)  
Store mapping keys and dataframe column names in an array instead of as child names (anndata ≥0.14).

This allows any string as key, e.g. `a/b`, `a:b`, or `NUL` in [`uns`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.uns.html#anndata.AnnData.uns "anndata.AnnData.uns"), and makes dataframes follow the [zarr dataframe convention](https://github.com/scverse/zarr-convention-dataframe).
