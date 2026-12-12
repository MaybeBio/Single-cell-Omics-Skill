# Read 10X hdf5 file — Read10X_h5

> Source: https://satijalab.org/seurat/reference/Read10X_h5.html

# Read 10X hdf5 file

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `Read10X_h5.Rd`

Read count matrix from 10X CellRanger hdf5 file. This can be used to read both scATAC-seq and scRNA-seq matrices.

## Usage

```r
Read10X_h5(filename, use.names = TRUE, unique.features = TRUE)
```

## Arguments

filename
Path to h5 file

use.names
Label row names with feature names rather than ID numbers.

unique.features
Make feature names unique (default TRUE)

## Value

A sparse matrix with rows and columns labeled. Multiple feature types return a named list of matrices; legacy multi-genome files return one entry per genome.
