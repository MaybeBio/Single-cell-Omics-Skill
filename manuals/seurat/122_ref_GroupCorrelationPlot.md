# Boxplot of correlation of a variable (e.g. number of UMIs) with expression data — GroupCorrelationPlot

> Source: https://satijalab.org/seurat/reference/GroupCorrelationPlot.html

# Boxplot of correlation of a variable (e.g. number of UMIs) with expression data

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `GroupCorrelationPlot.Rd`

Boxplot of correlation of a variable (e.g. number of UMIs) with expression data

## Usage

```r
GroupCorrelationPlot(
  object,
  assay = NULL,
  feature.group = "feature.grp",
  cor = "nCount_RNA_cor"
)
```

## Arguments

object
Seurat object

assay
Assay where the feature grouping info and correlations are stored

feature.group
Name of the column in meta.features where the feature grouping info is stored

cor
Name of the column in meta.features where correlation info is stored

## Value

Returns a ggplot boxplot of correlations split by group
