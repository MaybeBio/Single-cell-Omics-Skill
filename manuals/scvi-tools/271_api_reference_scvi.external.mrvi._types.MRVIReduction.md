# scvi.external.mrvi._types.MRVIReduction

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.mrvi._types.MRVIReduction.html

# scvi.external.mrvi.\_types.MRVIReduction

class scvi.external.mrvi.\_types.MRVIReduction(*name*, *input*, *fn=\<function MRVIReduction.\<lambda\>\>*, *group_by=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_types.py#L13-L45)
Bases:

Reduction dataclass for [`compute_local_statistics()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.MRVI.html#scvi.external.MRVI.compute_local_statistics "scvi.external.MRVI.compute_local_statistics").

Parameters:
**name** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Name of the reduction. Used as the key for the corresponding [`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray "(in xarray v2026.12.0)").

**input** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'mean_representations'`, `'mean_distances'`, `'sampled_representations'`, `'sampled_distances'`, `'normalized_distances'`\]
Type of input data, must be one of the following:

- `"mean_representations"`

- `"mean_distances"`

- `"sampled_representations"`

- `"sampled_distances"`

- `"normalized_distances"`

**fn** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")\[\[[`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray "(in xarray v2026.12.0)")\], [`DataArray`](https://docs.xarray.dev/en/stable/generated/xarray.DataArray.html#xarray.DataArray "(in xarray v2026.12.0)")\] (default: `<function MRVIReduction.<lambda>>`)
Function that computes the reduction.

**group_by** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Covariate name by which to average the computed statistics by. If `None`, the outputs are left at the per-cell granularity.

## Attributes table

|                                                                                                                    |     |
|--------------------------------------------------------------------------------------------------------------------|-----|
| [`group_by`](#scvi.external.mrvi._types.MRVIReduction.group_by "scvi.external.mrvi._types.MRVIReduction.group_by") |     |
| [`name`](#scvi.external.mrvi._types.MRVIReduction.name "scvi.external.mrvi._types.MRVIReduction.name")             |     |
| [`input`](#scvi.external.mrvi._types.MRVIReduction.input "scvi.external.mrvi._types.MRVIReduction.input")          |     |

## Methods table

|                                                                                                    |     |
|----------------------------------------------------------------------------------------------------|-----|
| [`fn`](#scvi.external.mrvi._types.MRVIReduction.fn "scvi.external.mrvi._types.MRVIReduction.fn")() |     |

## Attributes

MRVIReduction.group_by: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") \| [None](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") = None[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_types.py#L45-L45)

<!-- -->

MRVIReduction.name: [str](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")

<!-- -->

MRVIReduction.input: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['mean_representations', 'mean_distances', 'sampled_representations', 'sampled_distances', 'normalized_distances'\]

## Methods

MRVIReduction.fn()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/mrvi/_types.py#L44-L44)
