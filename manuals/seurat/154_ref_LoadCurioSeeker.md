# Load Curio Seeker data — LoadCurioSeeker

> Source: https://satijalab.org/seurat/reference/LoadCurioSeeker.html

# Load Curio Seeker data

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `LoadCurioSeeker.Rd`

Load Curio Seeker data

## Usage

```r
LoadCurioSeeker(data.dir, assay = "Spatial")
```

## Arguments

data.dir
location of data directory that contains the counts matrix, gene names, barcodes/beads, and barcodes/bead location files.

assay
Name of assay to associate spatial data to

## Value

A [`Seurat`](/seurat/reference/seurat-package) object
