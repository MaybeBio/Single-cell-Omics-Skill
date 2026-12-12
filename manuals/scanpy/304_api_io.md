# Reading and Writing

> Source: https://scanpy.scverse.org/en/stable/api/io.html

Write [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") objects using its [writing](https://anndata.scverse.org/en/stable/api.html "(in anndata v0.13.3.post0)") methods

|                                                                                                                         |                                                                                                                                                       |
|-------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`io.write`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.write.html#scanpy.io.write "scanpy.io.write") | Write [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") objects to file. |

Note

For reading annotation use [pandas.read\_…](https://pandas.pydata.org/pandas-docs/stable/user_guide/io.html#io "(in pandas v3.1)") and add it to your [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object. The following read functions are intended for the numeric data in the data matrix `X`.

Read common file formats using

|                                                                                                                     |                                                                                                                                                             |
|---------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`io.read`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read.html#scanpy.io.read "scanpy.io.read") | Read file and return [`AnnData`](https://anndata.scverse.org/en/stable/generated/anndata.AnnData.html#anndata.AnnData "(in anndata v0.13.3.post0)") object. |

Read 10x formatted hdf5 files and directories containing `.mtx` files using

|                                                                                                                                                     |                                            |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------|
| [`io.read_10x_h5`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_10x_h5.html#scanpy.io.read_10x_h5 "scanpy.io.read_10x_h5")     | Read 10x-Genomics-formatted hdf5 file.     |
| [`io.read_10x_mtx`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_10x_mtx.html#scanpy.io.read_10x_mtx "scanpy.io.read_10x_mtx") | Read 10x-Genomics-formatted mtx directory. |

Read other formats using functions borrowed from [`anndata`](https://anndata.scverse.org/en/stable/api.html#module-anndata "(in anndata v0.13.3.post0)")

|                                                                                                                                                             |                                                       |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------|
| [`io.read_h5ad`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_h5ad.html#scanpy.io.read_h5ad "scanpy.io.read_h5ad")                     | Read `.h5ad`-formatted hdf5 file.                     |
| [`io.read_csv`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_csv.html#scanpy.io.read_csv "scanpy.io.read_csv")                         | Read `.csv` file.                                     |
| [`io.read_excel`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_excel.html#scanpy.io.read_excel "scanpy.io.read_excel")                 | Read `.xlsx` (Excel) file.                            |
| [`io.read_hdf`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_hdf.html#scanpy.io.read_hdf "scanpy.io.read_hdf")                         | Read `.h5` (hdf5) file.                               |
| [`io.read_mtx`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_mtx.html#scanpy.io.read_mtx "scanpy.io.read_mtx")                         | Read `.mtx` file.                                     |
| [`io.read_text`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_text.html#scanpy.io.read_text "scanpy.io.read_text")                     | Read `.txt`, `.tab`, `.data` (text) file.             |
| [`io.read_umi_tools`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.io.read_umi_tools.html#scanpy.io.read_umi_tools "scanpy.io.read_umi_tools") | Read a gzipped condensed count matrix from umi_tools. |
