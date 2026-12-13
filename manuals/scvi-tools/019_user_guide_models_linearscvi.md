# LDVAE

> Source: https://docs.scvi-tools.org/en/stable/user_guide/models/linearscvi.html

# LDVAE

**LDVAE** \[[Svensson *et al.*, 2020](https://docs.scvi-tools.org/en/stable/references.html#id33 "Valentine Svensson, Adam Gayoso, Nir Yosef, and Lior Pachter. Interpretable factor models of single-cell RNA-seq via variational autoencoders. Bioinformatics, 36(11):3418–3421, March 2020. doi:10.1093/bioinformatics/btaa169.")\] (Linearly decoded Variational Auto-encoder, also called Linear scVI; Python class [`LinearSCVI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.LinearSCVI.html#scvi.model.LinearSCVI "scvi.model.LinearSCVI")) is a flavor of scVI with a linear decoder.

The advantages of LDVAE are:

- Can be used to interpret latent dimensions with factor loading matrix.

- Scalable to very large datasets (\>1 million cells).

The limitations of LDVAE include:

- Less capacity than scVI, which uses a neural network decoder.

- Less capable of integrating data with complex batch effects.

Tutorials:

- [Linearly decoded VAE](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/linear_decoder.html)

## Contrasting with scVI

Here we discuss the differences between LDVAE and scVI.

- In LDVAE, \\f_w(z_n, s_n)\\ is a linear function, and thus can be represented by a matrix \\W\\ of dimensions \\G\\ (genes) by \\(d + k)\\ (latent space dim plus covariate categories).

- This matrix \\W\\ can be accessed using [`get_loadings()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.LinearSCVI.html#scvi.model.LinearSCVI.get_loadings "scvi.model.LinearSCVI.get_loadings")

- LDVAE does not offer transfer learning capabilities currently.
