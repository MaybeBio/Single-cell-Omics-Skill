# Plot a single expression by identity on a plot — SingleExIPlot

> Source: https://satijalab.org/seurat/reference/SingleExIPlot.html

# Plot a single expression by identity on a plot

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `SingleExIPlot.Rd`

Plot a single expression by identity on a plot

## Usage

```r
SingleExIPlot(
  data,
  idents,
  split = NULL,
  type = "violin",
  sort = FALSE,
  y.max = NULL,
  adjust = 1,
  pt.size = 0,
  alpha = 1,
  cols = NULL,
  seed.use = 42,
  log = FALSE,
  fill.by = "ident",
  add.noise = TRUE,
  raster = NULL,
  raster.dpi = NULL
)
```

## Arguments

data
Data to plot

idents
Idents to use

split
Use a split violin plot

type
Make either a “ridge” or “violin” plot

sort
Sort identity classes (on the x-axis) by the average expression of the attribute being potted

y.max
Maximum Y value to plot

adjust
Adjust parameter for geom_violin

pt.size
Size of points for violin plots

alpha
Alpha vlaue for violin plots

cols
Colors to use for plotting

seed.use
Random seed to use. If NULL, don't set a seed

log
plot Y axis on log10 scale

fill.by
Color violins/ridges based on either 'feature' or 'ident'

add.noise
determine if adding small noise for plotting

raster
Convert points to raster format. Requires 'ggrastr' to be installed. default is `NULL` which automatically rasterizes if ggrastr is installed and number of points exceed 100,000.

raster.dpi
the dpi for raster layer, default is 300. See [rasterize](https://rdrr.io/pkg/ggrastr/man/rasterize.html) for more info.

## Value

A ggplot-based Expression-by-Identity plot
