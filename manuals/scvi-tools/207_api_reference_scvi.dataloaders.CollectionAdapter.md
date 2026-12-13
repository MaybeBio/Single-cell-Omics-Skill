# scvi.dataloaders.CollectionAdapter

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.dataloaders.CollectionAdapter.html

# scvi.dataloaders.CollectionAdapter

class scvi.dataloaders.CollectionAdapter(*collection*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L79-L120)
Bases:

Allow an AnnCollection to pretend to be an AnnData in SCVI-Tools

## Attributes table

|                                                                                                                         |     |
|-------------------------------------------------------------------------------------------------------------------------|-----|
| [`SPECIAL_ATTRS`](#scvi.dataloaders.CollectionAdapter.SPECIAL_ATTRS "scvi.dataloaders.CollectionAdapter.SPECIAL_ATTRS") |     |
| [`is_view`](#scvi.dataloaders.CollectionAdapter.is_view "scvi.dataloaders.CollectionAdapter.is_view")                   |     |
| [`isbacked`](#scvi.dataloaders.CollectionAdapter.isbacked "scvi.dataloaders.CollectionAdapter.isbacked")                |     |
| [`layers`](#scvi.dataloaders.CollectionAdapter.layers "scvi.dataloaders.CollectionAdapter.layers")                      |     |
| [`uns`](#scvi.dataloaders.CollectionAdapter.uns "scvi.dataloaders.CollectionAdapter.uns")                               |     |

## Methods table

## Attributes

CollectionAdapter.SPECIAL_ATTRS = \['uns', 'is_view', 'isbacked', 'layers'\][\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L89-L94)

<!-- -->

CollectionAdapter.is_view = False[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L87-L87)

<!-- -->

CollectionAdapter.isbacked = True[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L85-L85)

<!-- -->

CollectionAdapter.layers[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L108-L110)

<!-- -->

CollectionAdapter.uns = {}[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/dataloaders/_anncollection.py#L83-L83)

## Methods
