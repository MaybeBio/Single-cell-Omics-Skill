# Cell cycle genes: 2019 update — cc.genes.updated.2019

> Source: https://satijalab.org/seurat/reference/cc.genes.updated.2019.html

# Cell cycle genes: 2019 update

Source: [R/data.R](https://github.com/satijalab/seurat/blob/HEAD/R/data.R) `cc.genes.updated.2019.Rd`

A list of genes used in cell-cycle regression, updated with 2019 symbols

## Usage

```r
cc.genes.updated.2019
```

## Format

A list of two vectors

s.genes
Genes associated with S-phase

g2m.genes
Genes associated with G2M-phase

## Source

\`https://doi.org/10.1126/science.aad0501\`

## Updated symbols

The following symbols were updated from [`cc.genes`](/seurat/reference/cc.genes)

s.genes
- *MCM2*: *MCM7*

- *MLF1IP*: *CENPU*

- *RPA2*: *POLR1B*

- *BRIP1*: *MRPL36*

g2m.genes
- *FAM64A*: *PIMREG*

- *HN1*: *JPT1*

## See also

[`cc.genes`](/seurat/reference/cc.genes)

## Examples

```r
if (FALSE) { # \dontrun{
cc.genes.updated.2019 <- cc.genes
cc.genes.updated.2019$s.genes <- UpdateSymbolList(symbols = cc.genes.updated.2019$s.genes)
cc.genes.updated.2019$g2m.genes <- UpdateSymbolList(symbols = cc.genes.updated.2019$g2m.genes)
} # }
```
