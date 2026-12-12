# Interactive Spatial Cell Selection Tool — InteractiveSpatialPlot

> Source: https://satijalab.org/seurat/reference/InteractiveSpatialPlot.html

# Interactive Spatial Cell Selection Tool

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `InteractiveSpatialPlot.Rd`

Launch an interactive gadget for lasso-based cell selection from a spatial Seurat object. Supports Visium, SlideSeq, and Vizgen data. Returns the cell names of the selected subset, suitable for downstream subsetting or analysis.

## Usage

```r
InteractiveSpatialPlot(
  object,
  image = NULL,
  image.scale = "lowres",
  group.by = NULL,
  alpha = 1,
  pt.size.factor = 1,
  overlay_image = TRUE
)
```

## Arguments

object
A [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object with spatial data.

image
Name of the spatial image stored in the object. If `NULL`, uses the default image for the object.

image.scale
Character. Which image scaling factor to use for spatial coordinate transformation (`"lowres"` by default).

group.by
Metadata variable (column name) to use for coloring cell points (e.g., cluster assignment). If `NULL`, uses `"seurat_clusters"` if available, otherwise all cells are grouped together.

alpha
Numeric transparency value for cell points (default `1.0`).

pt.size.factor
Numeric scaling factor for point size (default `1.0`).

overlay_image
Logical; if `TRUE`, overlays the tissue image in the background of the plot (default `TRUE`).

## Value

A character vector of cell names selected via lasso, which can be used to subset the object.

## Note

This function requires the [plotly](https://cran.r-project.org/package=plotly), and [base64enc](https://cran.r-project.org/package=base64enc) packages to be installed. It also requires shiny and miniUI for the interactive UI.

## Examples

```r
if (FALSE) { # \dontrun{
selected_cells <- InteractiveSpatialPlot(object = brain)
selected_cells <- InteractiveSpatialPlot(object = brain, overlay_image = FALSE)
} # }
```
