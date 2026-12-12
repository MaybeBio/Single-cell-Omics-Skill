# Hover Locator — HoverLocator

> Source: https://satijalab.org/seurat/reference/HoverLocator.html

# Hover Locator

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `HoverLocator.Rd`

Get quick information from a scatterplot by hovering over points

## Usage

```r
HoverLocator(plot, information = NULL, axes = TRUE, dark.theme = FALSE, ...)
```

## Arguments

plot
A ggplot2 plot

information
An optional dataframe or matrix of extra information to be displayed on hover

axes
Display or hide x- and y-axes

dark.theme
Plot using a dark theme?

...
Extra parameters to be passed to `layout`

## See also

`layout` [ggplot_build](https://ggplot2.tidyverse.org/reference/ggplot_build.html) [`DimPlot`](/seurat/reference/dimplot) [`FeaturePlot`](/seurat/reference/featureplot)

## Examples

```r
if (FALSE) { # \dontrun{
data("pbmc_small")
plot <- DimPlot(object = pbmc_small)
HoverLocator(plot = plot, information = FetchData(object = pbmc_small, vars = 'percent.mito'))
} # }
```
