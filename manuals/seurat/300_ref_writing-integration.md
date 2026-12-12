# Writing Integration Method Functions — writing-integration

> Source: https://satijalab.org/seurat/reference/writing-integration.html

# Writing Integration Method Functions

Source: [R/integration5.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration5.R) `writing-integration.Rd`

Integration method functions can be written by anyone to implement any integration method in Seurat. These methods should expect to take a [v5 assay](https://satijalab.github.io/seurat-object/reference/Assay5-class.html) as input and return a named list of objects that can be added back to a `Seurat` object (eg. a [dimensional reduction](https://satijalab.github.io/seurat-object/reference/DimReduc-class.html) or cell-level meta data)

## Provided Parameters

Every integration method function should expect the following arguments:

- “`object`”: an [Assay5](https://satijalab.github.io/seurat-object/reference/Assay5-class.html) object

- “`orig`”: [dimensional reduction](https://satijalab.github.io/seurat-object/reference/DimReduc-class.html) to correct

- “`layers`”: names of normalized layers in `object`

- “`scale.layer`”: name(s) of scaled layer(s) in `object`

- “`features`”: a vector of features for integration

- “`groups`”: a one-column data frame with the groups for each cell in `object`; the column name will be “group”

## Method Discovery

The documentation for [`IntegrateLayers()`](/seurat/reference/integratelayers) will automatically link to integration method functions provided by packages in the [search()](https://rdrr.io/r/base/search.html) space. To make an integration method function discoverable by the documentation, simply add an attribute named “`Seurat.method`” to the function with a value of “`integration`”

    attr(MyIntegrationFunction, which = "Seurat.method") <- "integration"

## See also

[`IntegrateLayers()`](/seurat/reference/integratelayers)
