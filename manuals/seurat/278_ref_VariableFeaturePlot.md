# View variable features — VariableFeaturePlot

> Source: https://satijalab.org/seurat/reference/VariableFeaturePlot.html

# View variable features

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `VariableFeaturePlot.Rd`

View variable features

## Usage

```r
VariableFeaturePlot(
  object,
  cols = c("black", "red"),
  pt.size = 1,
  log = NULL,
  selection.method = NULL,
  assay = NULL,
  raster = NULL,
  raster.dpi = c(512, 512)
)
```

## Arguments

object
Seurat object

cols
Colors to specify non-variable/variable status

pt.size
Size of the points on the plot

log
Plot the x-axis in log scale

selection.method

assay
Assay to pull variable features from

raster
Convert points to raster format, default is `NULL` which will automatically use raster if the number of points plotted is greater than 100,000

raster.dpi
Pixel resolution for rasterized plots, passed to geom_scattermore(). Default is c(512, 512).

## Value

A ggplot object

## See also

[`FindVariableFeatures`](/seurat/reference/findvariablefeatures)

## Examples

```r
data("pbmc_small")
VariableFeaturePlot(object = pbmc_small)
```
