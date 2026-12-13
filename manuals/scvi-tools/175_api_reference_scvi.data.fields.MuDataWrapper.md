# scvi.data.fields.MuDataWrapper

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.MuDataWrapper.html

# scvi.data.fields.MuDataWrapper

scvi.data.fields.MuDataWrapper(*adata_field_cls*, *preregister_fn=None*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/data/fields/_mudata.py#L112-L143)
Wraps an AnnDataField with [`BaseMuDataWrapperClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass "scvi.data.fields.BaseMuDataWrapperClass").

Parameters:
**adata_field_cls** [`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`BaseAnnDataField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html#scvi.data.fields.BaseAnnDataField "scvi.data.fields._base_field.BaseAnnDataField")\]
AnnDataField class to wrap.

**preregister_fn** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)") \| [`None`](https://docs.python.org/3/builtins/constants.html#None "(in Python v3.15)") (default: `None`)
Function that will be called at the beginning of [`register_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.register_field "scvi.data.fields.BaseMuDataWrapperClass.register_field") and [`transfer_field()`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseMuDataWrapperClass.html#scvi.data.fields.BaseMuDataWrapperClass.transfer_field "scvi.data.fields.BaseMuDataWrapperClass.transfer_field").

Return type:
[`type`](https://docs.python.org/3/builtins/functions.html#type "(in Python v3.15)")\[[`BaseAnnDataField`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.data.fields.BaseAnnDataField.html#scvi.data.fields.BaseAnnDataField "scvi.data.fields._base_field.BaseAnnDataField")\]
