# scvi.module.AmortizedLDAPyroModule

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.AmortizedLDAPyroModule.html

# scvi.module.AmortizedLDAPyroModule

*class* scvi.module.AmortizedLDAPyroModule(*n_input*, *n_topics*, *n_hidden*, *cell_topic_prior=None*, *topic_feature_prior=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L214-L361)
Bases: [`PyroBaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.PyroBaseModuleClass.html#scvi.module.base.PyroBaseModuleClass "scvi.module.base._base_module.PyroBaseModuleClass")

An amortized implementation of Latent Dirichlet Allocation \[[Blei *et al.*, 2003](https://docs.scvi-tools.org/en/stable/references.html#id7 "David M. Blei, Andrew Y. Ng, and Michael I. Jordan. Latent dirichlet allocation. Journal of Machine Learning Research, 3:993-1022, March 2003.")\].

This module uses auto encoding variational Bayes to optimize the latent variables in the model. In particular, a fully-connected neural network is used as an encoder, which takes in feature counts as input and outputs the parameters of cell topic distribution. To employ the reparametrization trick stably, the Dirichlet priors are approximated by a Logistic-Normal distribution. The input feature counts tensor is a cell by features Bag-of-Words(BoW) representation of the counts. I.e. the model treats each cell’s feature vector as ordered, not as unordered as in a Multinomial distribution.

Parameters:
- **n_input** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Number of input features.

- **n_topics** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Number of topics/topics to model.

- **n_hidden** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Number of nodes in the hidden layer of the encoder.

- **cell_topic_prior** ([`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.13)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.13)")\[[`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.13)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.13)") (default: `None`)) – Prior of cell topic distribution. If None, defaults to 1 / n_topics.

- **topic_feature_prior** ([`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.13)") \| [`Sequence`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Sequence "(in Python v3.13)")\[[`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.13)")\] \| [`None`](https://docs.python.org/3/library/constants.html#None "(in Python v3.13)") (default: `None`)) – Prior of topic feature distribution. If None, defaults to 1 / n_topics.

## Attributes table

|                                                                                                          |     |
|----------------------------------------------------------------------------------------------------------|-----|
| [`guide`](#scvi.module.AmortizedLDAPyroModule.guide "scvi.module.AmortizedLDAPyroModule.guide")          |     |
| [`model`](#scvi.module.AmortizedLDAPyroModule.model "scvi.module.AmortizedLDAPyroModule.model")          |     |
| [`training`](#scvi.module.AmortizedLDAPyroModule.training "scvi.module.AmortizedLDAPyroModule.training") |     |

## Methods table

|                                                                                                                                                                  |                                                                                |
|------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------|
| [`get_elbo`](#scvi.module.AmortizedLDAPyroModule.get_elbo "scvi.module.AmortizedLDAPyroModule.get_elbo")(x, library, n_obs)                                      | Computes ELBO.                                                                 |
| [`get_topic_distribution`](#scvi.module.AmortizedLDAPyroModule.get_topic_distribution "scvi.module.AmortizedLDAPyroModule.get_topic_distribution")(x, n_samples) | Converts x to its inferred topic distribution.                                 |
| [`topic_by_feature`](#scvi.module.AmortizedLDAPyroModule.topic_by_feature "scvi.module.AmortizedLDAPyroModule.topic_by_feature")(n_samples)                      | Gets a Monte-Carlo estimate of the expectation of the topic by feature matrix. |

## Attributes

AmortizedLDAPyroModule.guide[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L280-L282)

<!-- -->

AmortizedLDAPyroModule.model[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L276-L278)

<!-- -->

AmortizedLDAPyroModule.training*: bool*

## Methods

AmortizedLDAPyroModule.get_elbo(*x*, *library*, *n_obs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L343-L361)
Computes ELBO.

Parameters:
- **x** (`Tensor`) – Counts tensor.

- **library** (`Tensor`) – Library sizes for each cell.

- **n_obs** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Size of full batch. If n_obs \< x.shape\[0\], ELBO is scaled by (n_obs / x.shape\[0\]).

Return type:
[`float`](https://docs.python.org/3/library/functions.html#float "(in Python v3.13)")

Returns:
The positive ELBO.

<!-- -->

AmortizedLDAPyroModule.get_topic_distribution(*x*, *n_samples*)[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L313-L341)
Converts x to its inferred topic distribution.

Parameters:
- **x** (`Tensor`) – Counts tensor.

- **n_samples** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Number of samples to take for the Monte-Carlo estimate of the mean.

Return type:
`Tensor`

Returns:
A x.shape\[0\] x n_topics tensor containing the normalized topic distribution.

<!-- -->

AmortizedLDAPyroModule.topic_by_feature(*n_samples*)[\[source\]](https://github.com/scverse/scvi-tools/blob/935b56b334460bbe21ba5efd1422f6a84850b1ec/src/scvi/module/_amortizedlda.py#L284-L311)
Gets a Monte-Carlo estimate of the expectation of the topic by feature matrix.

Assumes the module has already been trained.

Parameters:
**n_samples** ([`int`](https://docs.python.org/3/library/functions.html#int "(in Python v3.13)")) – Number of samples to take for the Monte-Carlo estimate of the mean.

Return type:
`Tensor`

Returns:
A n_topics x n_input tensor containing the topic by feature matrix.
