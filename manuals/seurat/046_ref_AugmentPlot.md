# Augments ggplot2-based plot with a PNG image. — AugmentPlot

> Source: https://satijalab.org/seurat/reference/AugmentPlot.html

# Augments ggplot2-based plot with a PNG image.

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `AugmentPlot.Rd`

Creates "vector-friendly" plots. Does this by saving a copy of the plot as a PNG file, then adding the PNG image with [annotation_raster](https://ggplot2.tidyverse.org/reference/annotation_raster.html) to a blank plot of the same dimensions as `plot`. Please note: original legends and axes will be lost during augmentation.

## Usage

```r
AugmentPlot(plot, width = 10, height = 10, dpi = 100)
```

## Arguments

plot
A ggplot object

width, height
Width and height of PNG version of plot

dpi
Plot resolution

## Value

A ggplot object

## Examples

```r
if (FALSE) { # \dontrun{
data("pbmc_small")
plot <- DimPlot(object = pbmc_small)
AugmentPlot(plot = plot)
} # }
```
