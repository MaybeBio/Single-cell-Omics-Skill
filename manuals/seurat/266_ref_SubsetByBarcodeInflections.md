# Subset a Seurat Object based on the Barcode Distribution Inflection Points — SubsetByBarcodeInflections

> Source: https://satijalab.org/seurat/reference/SubsetByBarcodeInflections.html

# Subset a Seurat Object based on the Barcode Distribution Inflection Points

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `SubsetByBarcodeInflections.Rd`

This convenience function subsets a Seurat object based on calculated inflection points.

## Usage

```r
SubsetByBarcodeInflections(object)
```

## Arguments

object
Seurat object

## Value

Returns a subsetted Seurat object.

## Details

See \[CalculateBarcodeInflections()\] to calculate inflection points and \[BarcodeInflectionsPlot()\] to visualize and test inflection point calculations.

## See also

[`CalculateBarcodeInflections`](/seurat/reference/calculatebarcodeinflections) [`BarcodeInflectionsPlot`](/seurat/reference/barcodeinflectionsplot)

## Author

Robert A. Amezquita, <robert.amezquita@fredhutch.org>

## Examples

```r
data("pbmc_small")
pbmc_small <- CalculateBarcodeInflections(
  object = pbmc_small,
  group.column = 'groups',
  threshold.low = 20,
  threshold.high = 30
)
SubsetByBarcodeInflections(object = pbmc_small)
```
