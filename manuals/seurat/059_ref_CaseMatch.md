# Match the case of character vectors — CaseMatch

> Source: https://satijalab.org/seurat/reference/CaseMatch.html

# Match the case of character vectors

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `CaseMatch.Rd`

Match the case of character vectors

## Usage

```r
CaseMatch(search, match)
```

## Arguments

search
A vector of search terms

match
A vector of characters whose case should be matched

## Value

Values from search present in match with the case of match

## Examples

```r
data("pbmc_small")
cd_genes <- c('Cd79b', 'Cd19', 'Cd200')
CaseMatch(search = cd_genes, match = rownames(x = pbmc_small))
```
