# Regroup idents based on meta.data info — RegroupIdents

> Source: https://satijalab.org/seurat/reference/RegroupIdents.html

# Regroup idents based on meta.data info

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `RegroupIdents.Rd`

For cells in each ident, set a new identity based on the most common value of a specified metadata column.

## Usage

```r
RegroupIdents(object, metadata)
```

## Arguments

object
Seurat object

metadata
Name of metadata column

## Value

A Seurat object with the active idents regrouped

## Examples

```r
data("pbmc_small")
pbmc_small <- RegroupIdents(pbmc_small, metadata = "groups")
```
