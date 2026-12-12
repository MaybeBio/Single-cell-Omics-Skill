# Sample UMI — SampleUMI

> Source: https://satijalab.org/seurat/reference/SampleUMI.html

# Sample UMI

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `SampleUMI.Rd`

Downsample each cell to a specified number of UMIs. Includes an option to upsample cells below specified UMI as well.

## Usage

```r
SampleUMI(data, max.umi = 1000, upsample = FALSE, verbose = FALSE)
```

## Arguments

data
Matrix with the raw count data

max.umi
Number of UMIs to sample to

upsample
Upsamples all cells with fewer than max.umi

verbose
Display the progress bar

## Value

Matrix with downsampled data

## Examples

```r
data("pbmc_small")
counts = as.matrix(x = GetAssayData(object = pbmc_small, assay = "RNA", layer = "counts"))
downsampled = SampleUMI(data = counts)
head(x = downsampled)
```
