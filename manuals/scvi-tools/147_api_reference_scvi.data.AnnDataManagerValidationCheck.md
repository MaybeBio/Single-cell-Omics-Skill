# scvi.data.AnnDataManagerValidationCheck

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.AnnDataManagerValidationCheck.html

# scvi.data.AnnDataManagerValidationCheck

class scvi.data.AnnDataManagerValidationCheck(*check_if_view=True*, *check_fully_paired_mudata=True*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L40-L53)
Validation checks for AnnOrMudata scvi-tools compatibility.

Parameters:
**check_if_view** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, checks if AnnData is a view.

**check_fully_paired_mudata** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `True`)
If True, checks if MuData is fully paired across mods.

## Attributes table

|                                                                                                                                                                       |     |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`check_fully_paired_mudata`](#scvi.data.AnnDataManagerValidationCheck.check_fully_paired_mudata "scvi.data.AnnDataManagerValidationCheck.check_fully_paired_mudata") |     |
| [`check_if_view`](#scvi.data.AnnDataManagerValidationCheck.check_if_view "scvi.data.AnnDataManagerValidationCheck.check_if_view")                                     |     |

## Methods table

## Attributes

AnnDataManagerValidationCheck.check_fully_paired_mudata: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L53-L53)

<!-- -->

AnnDataManagerValidationCheck.check_if_view: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/_manager.py#L52-L52)

## Methods
