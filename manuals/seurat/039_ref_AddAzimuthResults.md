# Add Azimuth Results — AddAzimuthResults

> Source: https://satijalab.org/seurat/reference/AddAzimuthResults.html

# Add Azimuth Results

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `AddAzimuthResults.Rd`

Add mapping and prediction scores, UMAP embeddings, and imputed assay (if available) from Azimuth to an existing or new [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object

## Usage

```r
AddAzimuthResults(object = NULL, filename)
```

## Arguments

object
A [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object

filename
Path to Azimuth mapping scores file

## Value

`object` with Azimuth results added

## Examples

```r
if (FALSE) { # \dontrun{
object <- AddAzimuthResults(object, filename = "azimuth_results.Rds")
} # }
```
