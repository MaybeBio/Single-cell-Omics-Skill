# Convert objects to CellDataSet objects — as.CellDataSet

> Source: https://satijalab.org/seurat/reference/as.CellDataSet.html

# Convert objects to CellDataSet objects

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `as.CellDataSet.Rd`

Convert objects to CellDataSet objects

## Usage

```r
as.CellDataSet(x, ...)

# S3 method for class 'Seurat'
as.CellDataSet(x, assay = NULL, reduction = NULL, ...)
```

## Arguments

x
An object to convert to class `CellDataSet`

...
Arguments passed to other methods

assay
Assay to convert

reduction
Name of DimReduc to set to main reducedDim in cds
