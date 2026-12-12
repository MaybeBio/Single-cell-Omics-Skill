# Installation

> Source: https://anndata.scverse.org/en/stable/installation.html

anndata needs Python 3.13 or newer.

## PyPI

    pip install anndata

## conda-forge

    conda install -c conda-forge anndata

## Development version

    pip install git+https://github.com/scverse/anndata.git

To work on anndata itself, see [Contributing](https://anndata.scverse.org/en/stable/contributing.html).

## Optional dependencies

`anndata[dask]` lets an `AnnData` hold [Dask arrays](https://anndata.scverse.org/en/stable/tutorials/notebooks/anndata_dask_array.html).

`anndata[lazy]` adds Dask, xarray and what reading remote zarr stores needs, for [`read_lazy()`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.read_lazy.html#anndata.experimental.read_lazy "anndata.experimental.read_lazy") and [`read_elem_lazy()`](https://anndata.scverse.org/en/stable/generated/anndata.experimental.read_elem_lazy.html#anndata.experimental.read_elem_lazy "anndata.experimental.read_elem_lazy").

`anndata[cu11]`, `anndata[cu12]` or `anndata[cu13]` installs the CuPy wheel for your CUDA version, so an `AnnData` can hold GPU arrays. `anndata[gpu]` installs CuPy from source instead.
