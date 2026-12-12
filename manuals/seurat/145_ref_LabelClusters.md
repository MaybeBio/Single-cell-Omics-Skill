# Label clusters on a ggplot2-based scatter plot — LabelClusters

> Source: https://satijalab.org/seurat/reference/LabelClusters.html

# Label clusters on a ggplot2-based scatter plot

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `LabelClusters.Rd`

Label clusters on a ggplot2-based scatter plot

## Usage

```r
LabelClusters(
  plot,
  id,
  clusters = NULL,
  labels = NULL,
  split.by = NULL,
  repel = TRUE,
  box = FALSE,
  geom = "GeomPoint",
  position = "median",
  ...
)
```

## Arguments

plot
A ggplot2-based scatter plot

id
Name of variable used for coloring scatter plot

clusters
Vector of cluster ids to label

labels
Custom labels for the clusters

split.by
Split labels by some grouping label, useful when using [facet_wrap](https://ggplot2.tidyverse.org/reference/facet_wrap.html) or [facet_grid](https://ggplot2.tidyverse.org/reference/facet_grid.html)

repel
Use `geom_text_repel` to create nicely-repelled labels

box
Use geom_label/geom_label_repel (includes a box around the text labels)

geom
Name of geom to get X/Y aesthetic names for

position
How to place the label if repel = FALSE. If "median", place the label at the median position. If "nearest" place the label at the position of the nearest data point to the median.

...
Extra parameters to [geom_text_repel](https://ggrepel.slowkow.com/reference/geom_text_repel.html), such as `size`

## Value

A ggplot2-based scatter plot with cluster labels

## See also

[geom_text_repel](https://ggrepel.slowkow.com/reference/geom_text_repel.html) [geom_text](https://ggplot2.tidyverse.org/reference/geom_text.html)

## Examples

```r
data("pbmc_small")
plot <- DimPlot(object = pbmc_small)
LabelClusters(plot = plot, id = 'ident')
```
