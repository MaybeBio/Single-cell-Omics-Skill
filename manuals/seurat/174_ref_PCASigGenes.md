# Significant genes from a PCA — PCASigGenes

> Source: https://satijalab.org/seurat/reference/PCASigGenes.html

# Significant genes from a PCA

Source: [R/dimensional_reduction.R](https://github.com/satijalab/seurat/blob/HEAD/R/dimensional_reduction.R) `PCASigGenes.Rd`

Returns a set of genes, based on the JackStraw analysis, that have statistically significant associations with a set of PCs.

## Usage

```r
PCASigGenes(
  object,
  pcs.use,
  pval.cut = 0.1,
  use.full = FALSE,
  max.per.pc = NULL
)
```

## Arguments

object
Seurat object

pcs.use
PCS to use.

pval.cut
P-value cutoff

use.full
Use the full list of genes (from the projected PCA). Assumes that `ProjectDim` has been run. Currently, must be set to FALSE.

max.per.pc
Maximum number of genes to return per PC. Used to avoid genes from one PC dominating the entire analysis.

## Value

A vector of genes whose p-values are statistically significant for at least one of the given PCs.

## See also

[`ProjectDim`](/seurat/reference/projectdim) [`JackStraw`](/seurat/reference/jackstraw)

## Examples

```r
data("pbmc_small")
PCASigGenes(pbmc_small, pcs.use = 1:2)
```
