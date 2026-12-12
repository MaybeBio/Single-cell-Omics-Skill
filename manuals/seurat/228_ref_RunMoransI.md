# Compute Moran's I value. — RunMoransI

> Source: https://satijalab.org/seurat/reference/RunMoransI.html

# Compute Moran's I value.

Source: [R/preprocessing.R](https://github.com/satijalab/seurat/blob/HEAD/R/preprocessing.R) `RunMoransI.Rd`

Wraps the functionality of the Moran.I function from the ape package. Weights are computed as 1/distance.

## Usage

```r
RunMoransI(data, pos, verbose = TRUE)
```

## Arguments

data
Expression matrix

pos
Position matrix

verbose
Display messages/progress
