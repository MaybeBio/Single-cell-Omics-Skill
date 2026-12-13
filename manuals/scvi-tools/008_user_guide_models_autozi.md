# AUTOZI

> Source: https://docs.scvi-tools.org/en/stable/user_guide/models/autozi.html

# AUTOZI

**AUTOZI** \[[Clivio *et al.*, 2019](https://docs.scvi-tools.org/en/stable/references.html#id18 "Oscar Clivio, Romain Lopez, Jeffrey Regier, Adam Gayoso, Michael I. Jordan, and Nir Yosef. Detecting zero-inflated genes in single-cell transcriptomics data. Machine Learning in Computational Biology, October 2019. doi:10.1101/794875.")\] (Python class [`scvi.model.AUTOZI`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.model.AUTOZI.html#scvi.model.AUTOZI "scvi.model.AUTOZI")) is a model for assessing gene-specific levels of zero-inflation in scRNA-seq data.

Tutorials:

- [Identification of zero-inflated genes](https://docs.scvi-tools.org/en/stable/tutorials/notebooks/scrna/AutoZI_tutorial.html)

## Generative process

AUTOZI is very similar to scVI but employs a spike-and-slab prior to the zero-inflation mixture assignment for each gene. Whether the zero-inflation rate (\\\pi\_{ng}\\ in the original scVI model) is sampled from a set of non-negligible values (the “slab” component) or the set of negligible values (the “spike” component) is defined by \\m_g \sim Bernoulli(\delta_g)\\ where \\\delta_g \sim Beta(\alpha, \beta)\\. Thus, for each gene \\g\\, the zero-inflation rate is defined, \\\pi\_{ng} = (1-m_g)\pi\_{ng}^{slab} + m_g \pi\_{ng}^{spike}\\.

The full generative model is as follows:

\begin{align} z_n &\sim N(0,I)\\ l_n &\sim LogNormal(l_u, l\_\sigma^2)\\ \delta_g &\sim Beta(\alpha^g,\beta^g)\\ m_g &\sim Bernoulli(\delta_g)\\ \pi \_{ng} &=( 1-m\_{g}) \delta \_{\\0\\} +m\_{g} \delta \_{\\h^{g}( z\_{n})\\}\\ x\_{ng}\|z_n,l_n,m_g &\sim ZINB(l_nw_g(z_n), \theta_g, \pi\_{ng})\\ \end{align}

Where \\w^g\\ and \\h^g\\ are neural networks taking in \\z_n\\ and outputting the dropout rate and library size frequency respectively. The priors \\l_u\\ and \\l\_{\sigma^2}\\ are the empirical mean and variance of the log library size per batch, respectively. The priors for \\\delta_g\\ are \\\alpha^g\\ and \\\beta^g\\ which by default are both set to 0.5 to enforce sparsity while maintaining symmetry. Finally, \\\delta\_{\\x\\}\\ denotes the Dirac distribution on \\x\\.

## Inference Procedure

To learn the parameters, we use variational inference (see [Variational Inference](https://docs.scvi-tools.org/en/stable/user_guide/background/variational_inference.html)) with the following approximate posterior distribution:

\begin{align\*} \bar{q} &= \prod ^{G}\_{g=1} q( \delta \_{g})\prod ^{N}\_{n=1} q( z\_{n} \|x\_{n}) q( l\_{n} \|x\_{n}) \end{align\*}

## Tasks

To classify whether a gene \\g\\ is or is not zero inflated, we call:

    >>> outputs = model.get_alpha_betas()
    >>> alpha_posterior = outputs['alpha_posterior']
    >>> beta_posterior = outputs['beta_posterior']

Then Bayesian decision theory suggests the posterior probability of zero-inflation is \\q(\delta_g \< 0.5)\\.

    >>> from scipy.stats import beta
    >>> threshold = 0.5
    >>> zi_probs = beta.cdf(0.5, alpha_posterior, beta_posterior)
