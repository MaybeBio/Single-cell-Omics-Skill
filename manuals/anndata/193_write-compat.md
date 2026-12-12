# Write compatibility profiles

> Source: https://anndata.scverse.org/en/stable/write-compat.html

Every so often, the python package `anndata` starts using an on-disk encoding that older readers won’t be able to read, whether that’s an older python `anndata` or an implementation in another language.

Every write function takes a `compat` argument selecting which anndata version’s write behavior to target, as a [`WriteCompat`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat "anndata.WriteCompat") member or its string value ([`WriteCompatStr`](https://anndata.scverse.org/en/stable/generated/anndata.types.WriteCompatStr.html#anndata.types.WriteCompatStr "anndata.types.WriteCompatStr")):

    adata.write_h5ad("old.h5ad", compat="0.13")

A profile is the oldest anndata python-package version whose I/O behavior we promise to be compatible with, i.e. encodings that version can’t read are disallowed. New encodings only land in minor releases until major releases start, so e.g. `"0.13"` files are readable by every 0.13.x release.

This is different from the `encoding-version` attribute (see [On-disk format](https://anndata.scverse.org/en/stable/fileformat-prose.html)): each element (including the root `anndata` group), uses it to version only its own layout, not its children’s, while a profile is a promise about every element in the file: which `anndata` version can read them all.

Profiles are named after versions of the python package, but they describe sets of encodings, so they apply to other implementations too: a reader that supports every encoding that python `anndata` X.Y can read can read all files written with profile `"X.Y"`.

## Profiles

| Profile  | Released   | Effect                                                                                                                                                                                                                                                                                                                                                                                                                                                                             |
|----------|------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `"0.13"` | 2026-07-07 | This is the default.                                                                                                                                                                                                                                                                                                                                                                                                                                                               |
| `"0.14"` | unreleased | Enables the [accessor](https://anndata.scverse.org/en/stable/fileformat-prose.html#accessor) encoding for [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "anndata.acc") accessors, and stores mapping keys and dataframe column names [as a list](https://anndata.scverse.org/en/stable/fileformat-prose.html#indexed-keys) instead of as child names, so any string works as one, e.g. `a/b` or `a:b`. Older versions can’t read either. |

## Picking individual features

Each profile enables a set of [`WriteFeatures`](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata.WriteFeatures") flags, see [`WriteCompat.features`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat.features "anndata.WriteCompat.features"). To pick features individually, pass a combination of [`WriteFeatures`](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata.WriteFeatures") flags as `compat`:

    from anndata import WriteCompat, WriteFeatures

    adata.write_h5ad(
        "new.h5ad", compat=WriteCompat.DEFAULT.features | WriteFeatures.ACCESSOR
    )

## Checking before writing

[`anndata.AnnData.unwriteable()`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.unwriteable.html#anndata.AnnData.unwriteable "anndata.AnnData.unwriteable") takes the same `compat` argument, so you can check an object against a profile without writing anything:

    if adata.unwriteable(compat="0.13"):
        ...

## The default profile

The default is [`anndata.WriteCompat.DEFAULT`](https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html#anndata.WriteCompat.DEFAULT "anndata.WriteCompat.DEFAULT"), later features are disabled.

The default keeps lagging behind the newest profile by roughly a year, so files stay readable by the anndata versions people are likely to have. Pass the newest profile as `compat` to opt into everything the installed anndata can write.
