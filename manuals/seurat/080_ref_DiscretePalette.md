# Discrete colour palettes from pals — DiscretePalette

> Source: https://satijalab.org/seurat/reference/DiscretePalette.html

# Discrete colour palettes from pals

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `DiscretePalette.Rd`

These are included here because pals depends on a number of compiled packages, and this can lead to increases in run time for Travis, and generally should be avoided when possible.

## Usage

```r
DiscretePalette(n, palette = NULL, shuffle = FALSE)
```

## Arguments

n
Number of colours to be generated.

palette
Options are "alphabet", "alphabet2", "glasbey", "polychrome", "stepped", and "parade". Can be omitted and the function will use the one based on the requested n.

shuffle
Shuffle the colors in the selected palette.

## Value

A vector of colors

## Details

These palettes are a much better default for data with many classes than the default ggplot2 palette.

Many thanks to Kevin Wright for writing the pals package.

Taken from the pals package (Licence: GPL-3). [https://cran.r-project.org/package=pals](https://cran.r-project.org/package=pals) Credit: Kevin Wright
