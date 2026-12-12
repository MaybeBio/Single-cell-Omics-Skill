# Get a vector of cell names associated with an image (or set of images) — CellsByImage

> Source: https://satijalab.org/seurat/reference/CellsByImage.html

# Get a vector of cell names associated with an image (or set of images)

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `CellsByImage.Rd`

Get a vector of cell names associated with an image (or set of images)

## Usage

```r
CellsByImage(object, images = NULL, unlist = FALSE)
```

## Arguments

object
Seurat object

images
Vector of image names

unlist
Return as a single vector of cell names as opposed to a list, named by image name.

## Value

A vector of cell names

## Examples

```r
if (FALSE) { # \dontrun{
CellsByImage(object = object, images = "slice1")
} # }
```
