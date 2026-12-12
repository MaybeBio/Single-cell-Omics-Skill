# Integrate Layers — IntegrateLayers

> Source: https://satijalab.org/seurat/reference/IntegrateLayers.html

# Integrate Layers

Source: [R/integration5.R](https://github.com/satijalab/seurat/blob/HEAD/R/integration5.R) `IntegrateLayers.Rd`

Integrate Layers

## Usage

```r
IntegrateLayers(
  object,
  method,
  orig.reduction = "pca",
  assay = NULL,
  features = NULL,
  layers = NULL,
  scale.layer = "scale.data",
  ...
)
```

## Arguments

object
A [Seurat](https://satijalab.github.io/seurat-object/reference/Seurat-class.html) object

method
Integration method function

orig.reduction
Name of dimensional reduction for correction

assay
Name of assay for integration

features
A vector of features to use for integration

layers
Names of normalized layers in `assay`

scale.layer
Name(s) of scaled layer(s) in `assay`

...
Arguments passed on to `method`

## Value

`object` with integration data added to it

## See also

[Writing integration method functions](/seurat/reference/writing-integration)

## Integration Method Functions

The following integration method functions are available:

- [`CCAIntegration`](/seurat/reference/ccaintegration)

- [`HarmonyIntegration`](/seurat/reference/harmonyintegration)

- [`JointPCAIntegration`](/seurat/reference/jointpcaintegration)

- [`RPCAIntegration`](/seurat/reference/rpcaintegration)
