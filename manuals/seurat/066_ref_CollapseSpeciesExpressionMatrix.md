# Slim down a multi-species expression matrix, when only one species is primarily of interenst. — CollapseSpeciesExpressionMatrix

> Source: https://satijalab.org/seurat/reference/CollapseSpeciesExpressionMatrix.html

# Slim down a multi-species expression matrix, when only one species is primarily of interenst.

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `CollapseSpeciesExpressionMatrix.Rd`

Valuable for CITE-seq analyses, where we typically spike in rare populations of 'negative control' cells from a different species.

## Usage

```r
CollapseSpeciesExpressionMatrix(
  object,
  prefix = "HUMAN_",
  controls = "MOUSE_",
  ncontrols = 100
)
```

## Arguments

object
A UMI count matrix. Should contain rownames that start with the ensuing arguments prefix.1 or prefix.2

prefix
The prefix denoting rownames for the species of interest. Default is "HUMAN\_". These rownames will have this prefix removed in the returned matrix.

controls
The prefix denoting rownames for the species of 'negative control' cells. Default is "MOUSE\_".

ncontrols
How many of the most highly expressed (average) negative control features (by default, 100 mouse genes), should be kept? All other rownames starting with prefix.2 are discarded.

## Value

A UMI count matrix. Rownames that started with `prefix` have this prefix discarded. For rownames starting with `controls`, only the `ncontrols` most highly expressed features are kept, and the prefix is kept. All other rows are retained.

## Examples

```r
if (FALSE) { # \dontrun{
cbmc.rna.collapsed <- CollapseSpeciesExpressionMatrix(cbmc.rna)
} # }
```
