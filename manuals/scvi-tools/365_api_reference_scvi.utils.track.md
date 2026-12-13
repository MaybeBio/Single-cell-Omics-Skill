# scvi.utils.track

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.utils.track.html

# scvi.utils.track

scvi.utils.track(*sequence*, *description='Working...'*, *disable=False*, *style=None*, *\*\*kwargs*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/utils/_track.py#L12-L59)
Progress bar with `'rich'` and `'tqdm'` styles.

Parameters:
**sequence** [`Iterable`](https://docs.python.org/3/library/collections.abc.html#collections.abc.Iterable "(in Python v3.15)")
Iterable sequence.

**description** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)") (default: `'Working...'`)
First text shown to left of progress bar.

**disable** [`bool`](https://docs.python.org/3/builtins/functions.html#bool "(in Python v3.15)") (default: `False`)
Switch to turn off progress bar.

**style** [`Literal`](https://docs.python.org/3/library/typing.html#typing.Literal "(in Python v3.15)")\[`'rich'`, `'tqdm'`\] (default: `None`)
One of \[“rich”, “tqdm”\]. “rich” is interactive and is not persistent after close.

**\*\*kwargs**
Keyword args to tqdm or rich.

Examples

    >>> from scvi.utils import track
    >>> my_list = [1, 2, 3]
    >>> for i in track(my_list):
    ...     print(i)
