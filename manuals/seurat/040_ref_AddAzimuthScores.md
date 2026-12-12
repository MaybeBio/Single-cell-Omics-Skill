# Add Azimuth Scores — AddAzimuthScores

> Source: https://satijalab.org/seurat/reference/AddAzimuthScores.html

# Add Azimuth Scores

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `AddAzimuthScores.Rd`

Add mapping and prediction scores from Azimuth to a [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object

## Usage

```r
AddAzimuthScores(object, filename)
```

## Arguments

object
A [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object

filename
Path to Azimuth mapping scores file

## Value

`object` with the mapping scores added

## Examples

```r
if (FALSE) { # \dontrun{
object <- AddAzimuthScores(object, filename = "azimuth_pred.tsv")
} # }
```
