# Convert objects to SingleCellExperiment objects — as.SingleCellExperiment

> Source: https://satijalab.org/seurat/reference/as.SingleCellExperiment.html

# Convert objects to SingleCellExperiment objects

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `as.SingleCellExperiment.Rd`

Convert objects to SingleCellExperiment objects

## Usage

```r
as.SingleCellExperiment(x, ...)

# S3 method for class 'Seurat'
as.SingleCellExperiment(x, assay = NULL, ...)
```

## Arguments

x
An object to convert to class `SingleCellExperiment`

...
Arguments passed to other methods

assay
Assays to convert
