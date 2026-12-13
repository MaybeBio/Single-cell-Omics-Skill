# scvi.module.base.auto_move_data

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.auto_move_data.html

# scvi.module.base.auto_move_data

class scvi.module.base.auto_move_data(*fn*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_decorators.py#L9-L38)
Bases:

Decorator for [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))") methods to move data to correct device.

Input arguments are moved automatically to the correct device. It has no effect if applied to a method of an object that is not an instance of [`Module`](https://docs.pytorch.org/docs/master/generated/torch.nn.Module.html#torch.nn.Module "(in PyTorch main (2.13.0a0+git7e49a76 ))") and is typically applied to `__call__` or `forward`.

Parameters:
**fn** [`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")
A nn.Module method for which the arguments should be moved to the device the parameters are on.

Return type:
[`Callable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Callable "(in Python v3.15)")
