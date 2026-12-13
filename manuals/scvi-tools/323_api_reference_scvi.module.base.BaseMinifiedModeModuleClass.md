# scvi.module.base.BaseMinifiedModeModuleClass

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseMinifiedModeModuleClass.html

# scvi.module.base.BaseMinifiedModeModuleClass

class scvi.module.base.BaseMinifiedModeModuleClass(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L263-L298)
Bases: [`BaseModuleClass`](https://docs.scvi-tools.org/en/stable/api/reference/scvi.module.base.BaseModuleClass.html#scvi.module.base.BaseModuleClass "scvi.module.base._base_module.BaseModuleClass")

Abstract base class for scvi-tools modules that can handle minified data.

## Attributes table

|                                                                                                                                                            |                                                                       |
|------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------|
| [`minified_data_type`](#scvi.module.base.BaseMinifiedModeModuleClass.minified_data_type "scvi.module.base.BaseMinifiedModeModuleClass.minified_data_type") | The type of minified data associated with this module, if applicable. |
| [`training`](#scvi.module.base.BaseMinifiedModeModuleClass.training "scvi.module.base.BaseMinifiedModeModuleClass.training")                               |                                                                       |

## Methods table

|                                                                                                                                                     |                           |
|-----------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------|
| [`inference`](#scvi.module.base.BaseMinifiedModeModuleClass.inference "scvi.module.base.BaseMinifiedModeModuleClass.inference")(\*args, \*\*kwargs) | Main inference call site. |

## Attributes

BaseMinifiedModeModuleClass.minified_data_type[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L270-L278)
The type of minified data associated with this module, if applicable.

<!-- -->

BaseMinifiedModeModuleClass.training: [bool](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)")

## Methods

BaseMinifiedModeModuleClass.inference(*\*args*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/module/base/_base_module.py#L288-L298)
Main inference call site.

Branches off to regular or cached inference depending on whether we have a minified adata that contains the latent posterior parameters.
