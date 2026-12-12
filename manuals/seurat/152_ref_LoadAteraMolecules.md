# Fetch additional Atera transcript molecules for genes not yet loaded — LoadAteraMolecules

> Source: https://satijalab.org/seurat/reference/LoadAteraMolecules.html

# Fetch additional Atera transcript molecules for genes not yet loaded

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `LoadAteraMolecules.Rd`

Fetches transcript molecule coordinates for `genes` and adds them to the molecule layer of a Seurat object created by [`LoadAtera`](/seurat/reference/readatera)`(..., molecule.coordinates = TRUE)`, without re-reading genes that have already been fetched (by this call or by `genes` at load time). This is meant for interactive exploration, where different genes are plotted one at a time and reloading the full transcript table for each one would be wasteful.

## Usage

```r
LoadAteraMolecules(object, genes)
```

## Arguments

object
A Seurat object created by `LoadAtera(..., molecule.coordinates = TRUE)`

genes
Character vector of gene names to fetch

## Value

`object`, with `genes`' transcript coordinates added to its molecule layer (in addition to any genes fetched by a previous call)
