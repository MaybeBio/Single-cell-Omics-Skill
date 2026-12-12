# Get an Assay object from a given Seurat object. — GetAssay

> Source: https://satijalab.org/seurat/reference/GetAssay.html

# Get an Assay object from a given Seurat object.

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `GetAssay.Rd`

Get an Assay object from a given Seurat object.

## Usage

```r
GetAssay(object, ...)

# S3 method for class 'Seurat'
GetAssay(object, assay = NULL, ...)
```

## Arguments

object
An object

...
Arguments passed to other methods

assay
Assay to get

## Value

Returns an Assay object

## Examples

```r
data("pbmc_small")
GetAssay(object = pbmc_small, assay = "RNA")
```
