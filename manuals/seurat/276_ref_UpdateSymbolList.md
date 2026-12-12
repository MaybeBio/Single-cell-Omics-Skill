# Get updated synonyms for gene symbols — UpdateSymbolList

> Source: https://satijalab.org/seurat/reference/UpdateSymbolList.html

# Get updated synonyms for gene symbols

Source: [R/utilities.R](https://github.com/satijalab/seurat/blob/HEAD/R/utilities.R) `UpdateSymbolList.Rd`

Find current gene symbols based on old or alias symbols using the gene names database from the HUGO Gene Nomenclature Committee (HGNC)

## Usage

```r
GeneSymbolThesarus(
  symbols,
  timeout = 10,
  several.ok = FALSE,
  search.types = c("alias_symbol", "prev_symbol"),
  verbose = TRUE,
  ...
)

UpdateSymbolList(
  symbols,
  timeout = 10,
  several.ok = FALSE,
  verbose = TRUE,
  ...
)
```

## Source

[https://www.genenames.org/](https://www.genenames.org/) [https://www.genenames.org/help/rest/](https://www.genenames.org/help/rest/)

## Arguments

symbols
A vector of gene symbols

timeout
Time to wait before canceling query in seconds

several.ok
Allow several current gene symbols for each provided symbol

search.types
Type of query to perform:

“`alias_symbol`”
Find alternate symbols for the genes described by `symbols`

“`prev_symbol`”
Find new new symbols for the genes described by `symbols`

This parameter accepts multiple options and short-hand options (eg. “`prev`” for “`prev_symbol`”)

verbose
Show a progress bar depicting search progress

...
Extra parameters passed to [GET](https://httr.r-lib.org/reference/GET.html)

## Value

`GeneSymbolThesarus`:, if `several.ok`, a named list where each entry is the current symbol found for each symbol provided and the names are the provided symbols. Otherwise, a named vector with the same information.

`UpdateSymbolList`: `symbols` with updated symbols from HGNC's gene names database

## Details

For each symbol passed, we query the HGNC gene names database for current symbols that have the provided symbol as either an alias (`alias_symbol`) or old (`prev_symbol`) symbol. All other queries are **not** supported.

## Note

This function requires internet access

## See also

[GET](https://httr.r-lib.org/reference/GET.html)

## Examples

```r
if (FALSE) { # \dontrun{
GeneSybmolThesarus(symbols = c("FAM64A"))
} # }

if (FALSE) { # \dontrun{
UpdateSymbolList(symbols = cc.genes$s.genes)
} # }
```
