# Calculate dispersion of features — CalcDispersion

> Source: https://satijalab.org/seurat/reference/CalcDispersion.html

# Calculate dispersion of features

Source: [R/preprocessing5.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing5.R) `CalcDispersion.Rd`

Calculate dispersion of features

## Usage

```r
CalcDispersion(
  object,
  mean.function = FastExpMean,
  dispersion.function = FastLogVMR,
  num.bin = 20,
  binning.method = "equal_width",
  verbose = TRUE,
  ...
)
```

## Arguments

object
Data matrix

mean.function
Function to calculate mean

dispersion.function
Function to calculate dispersion

num.bin
Number of bins to use

binning.method
Method to use for binning. Options are 'equal_width' or 'equal_frequency'

verbose
Display progress
