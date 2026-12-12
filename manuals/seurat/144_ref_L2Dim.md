# L2-normalization — L2Dim

> Source: https://satijalab.org/seurat/reference/L2Dim.html

# L2-normalization

Source: [R/dimensional_reduction.R](https://github.com/satijalab/seurat/blob/HEAD/R/dimensional_reduction.R) `L2Dim.Rd`

Perform l2 normalization on given dimensional reduction

## Usage

```r
L2Dim(object, reduction, new.dr = NULL, new.key = NULL)
```

## Arguments

object
Seurat object

reduction
Dimensional reduction to normalize

new.dr
name of new dimensional reduction to store (default is olddr.l2)

new.key
name of key for new dimensional reduction

## Value

Returns a [`Seurat`](/seurat/reference/seurat-package) object
