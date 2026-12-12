# anndata.WriteCompat

> Source: https://anndata.scverse.org/en/stable/generated/anndata.WriteCompat.html

class anndata.WriteCompat(*\*values*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L44-L76)  
Bases: [`Enum`](https://docs.python.org/3/library/enum.html#enum.Enum "(in Python v3.15)")

Which anndata version’s write behavior to target.

Each member is the oldest anndata version whose I/O behavior we promise to be compatible with, i.e. encodings it cannot read are disallowed. See [Write compatibility profiles](https://anndata.scverse.org/en/stable/write-compat.html) for the whole table.

Attributes

property features: [WriteFeatures](https://anndata.scverse.org/en/stable/generated/anndata.WriteFeatures.html#anndata.WriteFeatures "anndata._write_compat.WriteFeatures")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L70-L73)  
The features this profile enables.

V0_13 = '0.13'[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L52-L53)  
anndata 0.13 (2026-07-07).

V0_14 = '0.14'[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L55-L63)  
anndata 0.14 (unreleased).

Enables

- the `accessor` encoding for [`anndata.acc`](https://anndata.scverse.org/en/stable/accessors.html#module-anndata.acc "anndata.acc") accessors.

- storing mapping keys and dataframe column names in an array, so any string works as one, e.g. `a/b`, `a:b`, or `NUL`.

DEFAULT = '0.13'[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/_write_compat.py#L65-L66)  
Alias for the profile write functions use by default, currently [`V0_13`](#anndata.WriteCompat.V0_13 "anndata.WriteCompat.V0_13").
