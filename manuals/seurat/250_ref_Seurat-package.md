# Seurat: Tools for Single Cell Genomics — Seurat-package

> Source: https://satijalab.org/seurat/reference/Seurat-package.html

# Seurat: Tools for Single Cell Genomics

Source: [R/zzz.R](https://github.com/satijalab/seurat/blob/HEAD/R/zzz.R) `Seurat-package.Rd`

A toolkit for quality control, analysis, and exploration of single cell RNA sequencing data. 'Seurat' aims to enable users to identify and interpret sources of heterogeneity from single cell transcriptomic measurements, and to integrate diverse types of single cell data. See Satija R, Farrell J, Gennert D, et al (2015) [doi:10.1038/nbt.3192](https://doi.org/10.1038/nbt.3192) , Macosko E, Basu A, Satija R, et al (2015) [doi:10.1016/j.cell.2015.05.002](https://doi.org/10.1016/j.cell.2015.05.002) , Stuart T, Butler A, et al (2019) [doi:10.1016/j.cell.2019.05.031](https://doi.org/10.1016/j.cell.2019.05.031) , Hao, Hao, et al (2020) [doi:10.1101/2020.10.12.335331](https://doi.org/10.1101/2020.10.12.335331) , Jiang, et al (2026) for more details.

## Package options

Seurat uses the following \[options()\] to configure behaviour:

`Seurat.memsafe`
global option to call gc() after many operations. This can be helpful in cleaning up the memory status of the R session and prevent use of swap space. However, it does add to the computational overhead and setting to FALSE can speed things up if you're working in an environment where RAM availability is not a concern.

`Seurat.warn.umap.uwot`
Show warning about the default backend for [`RunUMAP`](/seurat/reference/runumap) changing from Python UMAP via reticulate to UWOT

`Seurat.checkdots`
For functions that have ... as a parameter, this controls the behavior when an item isn't used. Can be one of warn, stop, or silent.

`Seurat.limma.wilcox.msg`
Show message about more efficient Wilcoxon Rank Sum test available via the limma package

`Seurat.Rfast2.msg`
Show message about more efficient Moran's I function available via the Rfast2 package

`Seurat.warn.vlnplot.split`
Show message about changes to default behavior of split/multi violin plots

`Seurat.warn.findmarkers.bpcells.colmajor`
Show message about improving memory usage when running FindMarkers with a column-major ordered BPCells IterableMatrix.

## See also

Useful links:

- <https://satijalab.org/seurat>

- [https://github.com/satijalab/seurat](https://github.com/satijalab/seurat)

- Report bugs at [https://github.com/satijalab/seurat/issues](https://github.com/satijalab/seurat/issues)

## Author

**Maintainer**: Rahul Satija <seurat@nygenome.org> ([ORCID](https://orcid.org/0000-0001-9448-8833))

Other contributors:

- Andrew Butler <abutler@nygenome.org> ([ORCID](https://orcid.org/0000-0003-3608-0463)) \[contributor\]

- Saket Choudhary <schoudhary@nygenome.org> ([ORCID](https://orcid.org/0000-0001-5202-7633)) \[contributor\]

- David Collins <dcollins@nygenome.org> ([ORCID](https://orcid.org/0000-0001-9243-7821)) \[contributor\]

- Charlotte Darby <cdarby@nygenome.org> ([ORCID](https://orcid.org/0000-0003-2195-5300)) \[contributor\]

- Jeff Farrell <jfarrell@g.harvard.edu> \[contributor\]

- Isabella Grabski <igrabski@nygenome.org> ([ORCID](https://orcid.org/0000-0002-0616-5469)) \[contributor\]

- Christoph Hafemeister <chafemeister@nygenome.org> ([ORCID](https://orcid.org/0000-0001-6365-8254)) \[contributor\]

- Yuhan Hao <yhao@nygenome.org> ([ORCID](https://orcid.org/0000-0002-1810-0822)) \[contributor\]

- Austin Hartman <ahartman@nygenome.org> ([ORCID](https://orcid.org/0000-0001-7278-1852)) \[contributor\]

- Paul Hoffman <hoff0792@umn.edu> ([ORCID](https://orcid.org/0000-0002-7693-8957)) \[contributor\]

- Jaison Jain <jjain@nygenome.org> ([ORCID](https://orcid.org/0000-0002-9478-5018)) \[contributor\]

- Longda Jiang <ljiang@nygenome.org> ([ORCID](https://orcid.org/0000-0003-4964-6497)) \[contributor\]

- Madeline Kowalski <mkowalski@nygenome.org> ([ORCID](https://orcid.org/0000-0002-5655-7620)) \[contributor\]

- Skylar Li <sli@nygenome.org> \[contributor\]

- Gesmira Molla <gmolla@nygenome.org> ([ORCID](https://orcid.org/0000-0002-8628-5056)) \[contributor\]

- Efthymia Papalexi <epapalexi@nygenome.org> ([ORCID](https://orcid.org/0000-0001-5898-694X)) \[contributor\]

- Patrick Roelli <proelli@nygenome.org> \[contributor\]

- Karthik Shekhar <kshekhar@berkeley.edu> \[contributor\]

- Anagha Shenoy <ashenoy@nygenome.org> ([ORCID](https://orcid.org/0000-0002-0537-6862)) \[contributor\]

- Avi Srivastava <asrivastava@nygenome.org> ([ORCID](https://orcid.org/0000-0001-9798-2079)) \[contributor\]

- Tim Stuart <tstuart@nygenome.org> ([ORCID](https://orcid.org/0000-0002-3044-0897)) \[contributor\]

- Kristof Torkenczy ([ORCID](https://orcid.org/0000-0002-4869-7957)) \[contributor\]

- Brian Zhang <brianzhang@nygenome.org> ([ORCID](https://orcid.org/0009-0008-1011-5983)) \[contributor\]

- Shiwei Zheng <szheng@nygenome.org> ([ORCID](https://orcid.org/0000-0001-6682-6743)) \[contributor\]

- Satija Lab and Collaborators \[funder\]
