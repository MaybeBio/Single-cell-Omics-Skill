# Generate CountSketch random matrix — CountSketch

> Source: https://satijalab.org/seurat/reference/CountSketch.html

# Generate CountSketch random matrix

Source: [R/sketching.R](https://github.com/satijalab/seurat/blob/HEAD/R/sketching.R) `CountSketch.Rd`

Generate CountSketch random matrix

## Usage

```r
CountSketch(nsketch, ncells, seed = NA_integer_, ...)
```

## Arguments

nsketch
Number of sketching random cells

ncells
Number of cells in the original data

seed
a single value, interpreted as an integer, or `NULL` (see ‘Details’).

...
Ignored

## Value

...

## References

Clarkson, KL. & Woodruff, DP. Low-rank approximation and regression in input sparsity time. Journal of the ACM (JACM). 2017 Jan 30;63(6):1-45. [doi:10.1145/3019134](https://doi.org/10.1145/3019134) ;
