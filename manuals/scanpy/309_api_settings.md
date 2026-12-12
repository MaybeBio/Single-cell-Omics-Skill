# Settings

> Source: https://scanpy.scverse.org/en/stable/api/settings.html

A convenience function for setting some default [`matplotlib.rcParams`](https://matplotlib.org/stable/api/matplotlib_configuration_api.html#matplotlib.rcParams "(in Matplotlib v3.11.2)") and a high-resolution jupyter display backend useful for use in notebooks.

|                                                                                                                                                             |                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------|
| [`set_figure_params`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.set_figure_params.html#scanpy.set_figure_params "scanpy.set_figure_params") | Set resolution/size, styling and format of figures. |

An object that allows configuring Scanpy.

|                                                                                                                                                             |                                                                     |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------|
| [`settings`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings "scanpy.settings")                                     | Allows users to customize settings for the `scanpy` package.        |
| [`settings.override`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.override.html#scanpy.settings.override "scanpy.settings.override") | Provides local override via keyword arguments as a context manager. |

Some selected settings are discussed in the following.

Presets allow to set the behavior of many scanpy functions at once:

|                                                                                                                 |                                                                                                                                                                  |
|-----------------------------------------------------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`Preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset "scanpy.Preset") | Presets for [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset"). |

Verbosity controls the amount of logging output:

|                                                                                                                             |                                                                                                                                                                                            |
|-----------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| [`Verbosity`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Verbosity.html#scanpy.Verbosity "scanpy.Verbosity") | Logging verbosity levels for [`scanpy.settings.verbosity`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.verbosity "scanpy.settings.verbosity"). |

Influence the global behavior of plotting functions. In non-interactive scripts, you’d usually want to set [`settings.autoshow`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.autoshow "scanpy.settings.autoshow") to `False`.

|                                                                                                                                                    |     |
|----------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`settings.autoshow`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.autoshow "scanpy.settings.autoshow") |     |
| [`settings.autosave`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.autosave "scanpy.settings.autosave") |     |

IO related settings for saving figures, caching files and storing datasets.

|                                                                                                                                                                            |     |
|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----|
| [`settings.figdir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.figdir "scanpy.settings.figdir")                               |     |
| [`settings.cachedir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.cachedir "scanpy.settings.cachedir")                         |     |
| [`settings.datasetdir`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.datasetdir "scanpy.settings.datasetdir")                   |     |
| [`settings.file_format_figs`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.file_format_figs "scanpy.settings.file_format_figs") |     |
| [`settings.file_format_data`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.file_format_data "scanpy.settings.file_format_data") |     |

Print versions of packages that might influence numerical results.

|                                                                                                                                                                         |                                                      |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------|------------------------------------------------------|
| [`logging.print_header`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.logging.print_header.html#scanpy.logging.print_header "scanpy.logging.print_header") | Versions that might influence the numerical results. |
