# Solo

> Source: https://docs.scvi-tools.org/en/stable/user_guide/models/solo.html

# Solo

**Solo** \[[Bernstein *et al.*, 2020](https://docs.scvi-tools.org/en/stable/references.html#id11 "Nicholas J. Bernstein, Nicole L. Fong, Irene Lam, Margaret A. Roy, David G. Hendrickson, and David R. Kelley. Solo: doublet identification in single-cell RNA-seq via semi-supervised deep learning. Cell Systems, 11(1):95–101.e5, July 2020. doi:10.1016/j.cels.2020.05.010.")\] (Python class [`SOLO`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO "scvi.external.SOLO")) posits a flexible generative model of scRNA-seq count data that can subsequently be used for many common downstream tasks.

The advantages of Solo are:

- Can perform doublet detection on pre-trained [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") models

- Scalable to very large datasets (\>1 million cells).

The limitations of Solo include:

- For an analysis seeking to only do doublet detection, Solo will be slower than other methods.

Tutorials:

- Work in progress.

## Overview

Solo starts with a trained [`SCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.SCVI.html#scvi.model.SCVI "scvi.model.SCVI") instance. First Solo simulates doublets using the original data, and second Solo trains a classifier on the model latent space.

### Doublet simulation

A simulated doublet \\d_n\\ is generated via the following process:

\begin{align} d_n = x\_{1} + x\_{2}, \end{align}

where \\x\_{1}\\ and \\x\_{2}\\ are drawn i.i.d from the empirical data distribution \\p\_{\textrm{data}}(x)\\ over single-cell transcriptomes (count data).

The number of doublets to generate is controlled by the `doublet_ratio` parameter of [`from_scvi_model()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.SOLO.html#scvi.external.SOLO.from_scvi_model "scvi.external.SOLO.from_scvi_model").

### Classifier training

After doublet simulation, the doublets are encoded through the scVI encoder, which outputs latent representations \\z'\_{1:D}\\ if there are \\D\\ doublets.

These vectors are assigned a label of 1, while the latent representations of the original data \\z\_{1:N}\\ are assigned a label of 0. A simple multilayer perceptron classifier ([`scvi.module.Classifier`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.Classifier.html#scvi.module.Classifier "scvi.module.Classifier")) is trained and the doublet score for each originally observed cell is the doublet probability according to this classifier.
