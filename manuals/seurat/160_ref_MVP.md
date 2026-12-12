# Find variable features based on mean.var.plot — MVP

> Source: https://satijalab.org/seurat/reference/MVP.html

# Find variable features based on mean.var.plot

Source: [R/preprocessing5.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing5.R) `MVP.Rd`

Find variable features based on mean.var.plot

## Usage

```r
MVP(
  data,
  verbose = TRUE,
  nselect = 2000L,
  mean.cutoff = c(0.1, 8),
  dispersion.cutoff = c(1, Inf),
  ...
)
```

## Arguments

data
Data matrix

verbose
Whether to print messages and progress bars

nselect
Number of features to select based on dispersion values

mean.cutoff
Numeric of length two specifying the min and max values

dispersion.cutoff
Numeric of length two specifying the min and max values
