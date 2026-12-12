# Plot the Barcode Distribution and Calculated Inflection Points — BarcodeInflectionsPlot

> Source: https://satijalab.org/seurat/reference/BarcodeInflectionsPlot.html

# Plot the Barcode Distribution and Calculated Inflection Points

Source: [R/visualization.R](https://github.com/satijalab/seurat/blob/HEAD/R/visualization.R) `BarcodeInflectionsPlot.Rd`

This function plots the calculated inflection points derived from the barcode-rank distribution.

## Usage

```r
BarcodeInflectionsPlot(object)
```

## Arguments

object
Seurat object

## Value

Returns a \`ggplot2\` object showing the by-group inflection points and provided (or default) rank threshold values in grey.

## Details

See \[CalculateBarcodeInflections()\] to calculate inflection points and \[SubsetByBarcodeInflections()\] to subsequently subset the Seurat object.

## See also

[`CalculateBarcodeInflections`](/seurat/reference/calculatebarcodeinflections) [`SubsetByBarcodeInflections`](/seurat/reference/subsetbybarcodeinflections)

## Author

Robert A. Amezquita, <robert.amezquita@fredhutch.org>

## Examples

```r
data("pbmc_small")
pbmc_small <- CalculateBarcodeInflections(pbmc_small, group.column = 'groups')
BarcodeInflectionsPlot(pbmc_small)
```
