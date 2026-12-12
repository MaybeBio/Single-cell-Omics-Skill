# scanpy.Preset.override

> Source: https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.override.html

Preset.override(*preset*)[\[source\]](https://github.com/scverse/scanpy/blob/1.13.0/src/scanpy/_settings/presets.py#L302-L322)  
Temporarily override [`scanpy.settings.preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.settings.html#scanpy.settings.preset "scanpy.settings.preset").

    >>> import scanpy as sc
    >>> sc.settings.preset = sc.Preset.ScanpyV1
    >>> with sc.settings.preset.override(sc.Preset.ScanpyV2Preview):
    ...     sc.settings.preset
    <Preset.ScanpyV2Preview: 'scanpy-v2-preview'>
    >>> sc.settings.preset
    <Preset.ScanpyV1: 'scanpy-v1'>

Return type:  
[`Generator`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Generator "(in Python v3.15)")\[[`Preset`](https://scanpy.scverse.org/en/stable/api/generated/scanpy.Preset.html#scanpy.Preset "scanpy.Preset")\]
