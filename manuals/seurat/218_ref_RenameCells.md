# Rename Cells in an Object — RenameCells.SCTAssay

> Source: https://satijalab.org/seurat/reference/RenameCells.html

# Rename Cells in an Object

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `RenameCells.Rd`

Rename Cells in an Object

## Usage

```r
# S3 method for class 'SCTAssay'
RenameCells(object, new.names = NULL, ...)

# S3 method for class 'SlideSeq'
RenameCells(object, new.names = NULL, ...)

# S3 method for class 'STARmap'
RenameCells(object, new.names = NULL, ...)

# S3 method for class 'VisiumV1'
RenameCells(object, new.names = NULL, ...)
```

## Arguments

object
An object

new.names
vector of new cell names

...
Arguments passed to other methods

## See also

[SeuratObject::RenameCells](https://satijalab.github.io/seurat-object/reference/RenameCells.html)
