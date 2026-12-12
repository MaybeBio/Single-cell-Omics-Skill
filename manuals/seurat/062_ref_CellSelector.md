# Cell Selector — CellSelector

> Source: https://satijalab.org/seurat/reference/CellSelector.html

# Cell Selector

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `CellSelector.Rd`

Select points on a scatterplot and get information about them

## Usage

```r
CellSelector(plot, object = NULL, ident = "SelectedCells", ...)

FeatureLocator(plot, ...)
```

## Arguments

plot
A ggplot2 plot

object
An optional Seurat object; if passes, will return an object with the identities of selected cells set to `ident`

ident
An optional new identity class to assign the selected cells

...
Ignored

## Value

If `object` is `NULL`, the names of the points selected; otherwise, a Seurat object with the selected cells identity classes set to `ident`

## See also

[`DimPlot`](/seurat/reference/dimplot) [`FeaturePlot`](/seurat/reference/featureplot)

## Examples

```r
if (FALSE) { # \dontrun{
data("pbmc_small")
plot <- DimPlot(object = pbmc_small)
# Follow instructions in the terminal to select points
cells.located <- CellSelector(plot = plot)
cells.located
# Automatically set the identity class of selected cells and return a new Seurat object
pbmc_small <- CellSelector(plot = plot, object = pbmc_small, ident = 'SelectedCells')
} # }
```
