# Get Variable Feature Information — HVFInfo.SCTAssay

> Source: https://satijalab.org/seurat/reference/HVFInfo.SCTAssay.html

# Get Variable Feature Information

Source: [R/objects.R](https://github.com/satijalab/seurat/blob/HEAD/R/objects.R) `HVFInfo.SCTAssay.Rd`

Get variable feature information from [`SCTAssay`](/seurat/reference/sctassay-class) objects

## Usage

```r
# S3 method for class 'SCTAssay'
HVFInfo(object, method, status = FALSE, ...)
```

## Arguments

object
An object

method
method to determine variable features

status
Add variable status to the resulting data frame

...
Arguments passed to other methods

## See also

[HVFInfo](https://satijalab.github.io/seurat-object/reference/VariableFeatures.html)

## Examples

```r
if (FALSE) { # \dontrun{
# Get the HVF info directly from an SCTAssay object
pbmc_small <- SCTransform(pbmc_small)
HVFInfo(pbmc_small[["SCT"]], method = 'sct')[1:5, ]
} # }
```
