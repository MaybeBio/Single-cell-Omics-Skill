# Add info to anchor matrix — AnnotateAnchors

> Source: https://satijalab.org/seurat/reference/AnnotateAnchors.html

# Add info to anchor matrix

Source: [R/generics.R](https://github.com/satijalab/seurat/blob/HEAD/R/generics.R), [R/integration.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration.R) `AnnotateAnchors.Rd`

Add info to anchor matrix

## Usage

```r
AnnotateAnchors(anchors, vars, slot, ...)

# Default S3 method
AnnotateAnchors(
  anchors,
  vars = NULL,
  slot = NULL,
  object.list,
  assay = NULL,
  ...
)

# S3 method for class 'IntegrationAnchorSet'
AnnotateAnchors(
  anchors,
  vars = NULL,
  slot = NULL,
  object.list = NULL,
  assay = NULL,
  ...
)

# S3 method for class 'TransferAnchorSet'
AnnotateAnchors(
  anchors,
  vars = NULL,
  slot = NULL,
  reference = NULL,
  query = NULL,
  assay = NULL,
  ...
)
```

## Arguments

anchors
An [`AnchorSet`](/seurat/reference/anchorset-class) object

vars
Variables to pull for each object via FetchData

slot
Slot to pull feature data for

...
Arguments passed to other methods

object.list
List of Seurat objects

assay
Specify the Assay per object if annotating with expression data

reference
Reference object used in [`FindTransferAnchors`](/seurat/reference/findtransferanchors)

query
Query object used in [`FindTransferAnchors`](/seurat/reference/findtransferanchors)

## Value

Returns the anchor dataframe with additional columns for annotation metadata
