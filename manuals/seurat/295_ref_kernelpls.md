# Kernel Partial Least Squares — kernelpls

> Source: https://satijalab.org/seurat/reference/kernelpls.html

# Kernel Partial Least Squares

Source: [R/scslide_dimreduc.R](https://github.com/satijalab/seurat/blob/HEAD/R/scslide_dimreduc.R) `kernelpls.Rd`

Generic function for kernel-PLS. The `IterableMatrix` method computes kernel-PLS for BPCells on-disk matrices.

## Usage

```r
kernelpls(X, ...)
```

## Arguments

X
Predictor matrix (or an IterableMatrix).

...
Arguments passed to methods.
