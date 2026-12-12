# anndata.abc.CSRDataset

> Source: https://anndata.scverse.org/en/stable/generated/anndata.abc.CSRDataset.html

class anndata.abc.CSRDataset[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L106-L109)  
Bases: [`ABC`](https://docs.python.org/3/library/abc.html#abc.ABC "(in Python v3.15)")

On disk CSR sparse matrix.

Analogous to [`h5py.Dataset`](https://docs.h5py.org/en/latest/high/dataset.html#h5py.Dataset "(in h5py v3.17)") or [`zarr.Array`](https://zarr.readthedocs.io/en/stable/api/zarr/array/#zarr.Array "(in zarr-python v0.0.0)"), but for sparse matrices.

Attributes

abstract property backend: [Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['zarr', 'hdf5'\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L35-L38)  
Which file type is used on-disk.

abstract property dtype: [dtype](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L30-L33)  
The [`numpy.dtype`](https://numpy.org/doc/stable/reference/generated/numpy.dtype.html#numpy.dtype "(in NumPy v2.5)") of the `data` attribute of the sparse matrix.

format: [ClassVar](https://docs.python.org/3/library/typing.html#typing.ClassVar "(in Python v3.15)")\[[Literal](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\['csr', 'csc'\]\] = 'csr'[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L109-L109)  
The format of the sparse matrix.

abstract property group: [Group](https://zarr.readthedocs.io/en/stable/api/zarr/group/#zarr.Group "(in zarr-python v0.0.0)") \| [Group](https://docs.h5py.org/en/latest/high/group.html#h5py.Group "(in h5py v3.17)")[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L40-L43)  
The group underlying the backed matrix.

abstract property shape: [tuple](https://docs.python.org/3/builtins/stdtypes.html#tuple "(in Python v3.15)")\[[int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)"), [int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")\][\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L25-L28)  
Shape of the matrix.

Methods

abstractmethod \_\_getitem\_\_(*index*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L45-L57)  
Load a slice or an element from the sparse dataset into memory.

Parameters:  
**index** [`Index`](https://anndata.scverse.org/en/stable/typing.html#anndata.typing.Index "anndata.typing.Index")  
Index to load.

Return type:  
[`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)") \| [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.cupy.dev/en/stable/reference/generated/cupyx.scipy.sparse.csc_matrix.html#cupyx.scipy.sparse.csc_matrix "(in CuPy v14.2.0)") \| [`csr_matrix`](https://docs.cupy.dev/en/stable/reference/generated/cupyx.scipy.sparse.csr_matrix.html#cupyx.scipy.sparse.csr_matrix "(in CuPy v14.2.0)")

Returns:  
The desired data read off disk.

abstractmethod append(*sparse_matrix*)[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L68-L89)  
Append an in-memory or on-disk sparse matrix to the current object’s store.

Parameters:  
**sparse_matrix** [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`CSRDataset`](#anndata.abc.CSRDataset "anndata.abc.CSRDataset") \| [`CSCDataset`](https://anndata.scverse.org/en/stable/generated/anndata.abc.CSCDataset.html#anndata.abc.CSCDataset "anndata.abc.CSCDataset")  
The matrix to append.

Raises:  
- [**NotImplementedError**](https://docs.python.org/3/builtins/exceptions.html#NotImplementedError "(in Python v3.15)") – If the matrix to append is not one of [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)"), [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)"), [`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)"), or [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)").

- [**ValueError**](https://docs.python.org/3/builtins/exceptions.html#ValueError "(in Python v3.15)") – If both the on-disk and to-append matrices are not of the same format i.e., `csr` or `csc`.

- [**OverflowError**](https://docs.python.org/3/builtins/exceptions.html#OverflowError "(in Python v3.15)") – If the underlying data store has a 32 bit indptr, and the new matrix is too large to fit in it i.e., would cause a 64 bit `indptr` to be written.

- [**AssertionError**](https://docs.python.org/3/builtins/exceptions.html#AssertionError "(in Python v3.15)") – If the on-disk data does not have `csc` or `csr` format.

Return type:  
[`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)")

abstractmethod to_memory()[\[source\]](https://github.com/scverse/anndata/blob/0.14.0/src/anndata/abc.py#L59-L66)  
Load the sparse dataset into memory.

Return type:  
[`csr_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_matrix.html#scipy.sparse.csr_matrix "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_matrix.html#scipy.sparse.csc_matrix "(in SciPy v1.18.0)") \| [`csr_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csr_array.html#scipy.sparse.csr_array "(in SciPy v1.18.0)") \| [`csc_array`](https://docs.scipy.org/doc/scipy/reference/generated/scipy.sparse.csc_array.html#scipy.sparse.csc_array "(in SciPy v1.18.0)") \| [`csc_matrix`](https://docs.cupy.dev/en/stable/reference/generated/cupyx.scipy.sparse.csc_matrix.html#cupyx.scipy.sparse.csc_matrix "(in CuPy v14.2.0)") \| [`csr_matrix`](https://docs.cupy.dev/en/stable/reference/generated/cupyx.scipy.sparse.csr_matrix.html#cupyx.scipy.sparse.csr_matrix "(in CuPy v14.2.0)")

Returns:  
The in-memory representation of the sparse dataset.
