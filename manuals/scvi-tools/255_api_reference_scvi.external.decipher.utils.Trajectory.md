# scvi.external.decipher.utils.Trajectory

> Source: https://docs.scvi-tools.org/en/stable/api/reference/scvi.external.decipher.utils.Trajectory.html

# scvi.external.decipher.utils.Trajectory

class scvi.external.decipher.utils.Trajectory(*rep_key*, *cluster_locations*, *cluster_ids*, *point_density=50*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/utils/_trajectory.py#L6-L138)
A class that defines a trajectory through a latent space.

This class creates a trajectory through a latent space by connecting a sequence of points (e.g., cluster centroids) with straight lines. The trajectory is parameterized by time, where time 0 corresponds to the first point and increases linearly with distance along the trajectory.

Parameters:
**rep_key** [`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")
Obsm key for the latent representation being used

**cluster_locations** [`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")
Array of coordinates for points to connect, shape (n_points, n_dimensions)

**cluster_ids** [`list`](https://docs.python.org/3/builtins/stdtypes.html#list "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)")\]
List of cluster IDs corresponding to the locations

**point_density** [`int`](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)") (default: `50`)
Number of interpolated points per unit distance in the latent space, 50 by default

trajectory_latent
Coordinates of points along the interpolated trajectory

Type:
[numpy.ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

trajectory_time
Time values corresponding to each point in trajectory_latent

Type:
[numpy.ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

cumulative_length
Cumulative distance along the trajectory at each cluster location

Type:
[numpy.ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

cluster_locations
Original cluster locations used to create the trajectory

Type:
[numpy.ndarray](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

n_points
Total number of points in the interpolated trajectory

Type:
[int](https://docs.python.org/3/builtins/functions.html#int "(in Python v3.15)")

## Methods table

|                                                                                                                          |                                                                    |
|--------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------|
| [`at_time`](#scvi.external.decipher.utils.Trajectory.at_time "scvi.external.decipher.utils.Trajectory.at_time")(t)       | Get the coordinates at a specific time point along the trajectory. |
| [`from_dict`](#scvi.external.decipher.utils.Trajectory.from_dict "scvi.external.decipher.utils.Trajectory.from_dict")(d) | Create a Trajectory object from a dictionary representation.       |
| [`to_dict`](#scvi.external.decipher.utils.Trajectory.to_dict "scvi.external.decipher.utils.Trajectory.to_dict")()        | Convert trajectory object to dictionary representation.            |

## Methods

Trajectory.at_time(*t*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/utils/_trajectory.py#L75-L98)
Get the coordinates at a specific time point along the trajectory.

Parameters:
**t** [`float`](https://docs.python.org/3/builtins/functions.html#float "(in Python v3.15)")
Time point along the trajectory.

Return type:
[`ndarray`](https://numpy.org/doc/stable/reference/generated/numpy.ndarray.html#numpy.ndarray "(in NumPy v2.5)")

Returns:
numpy.ndarray Coordinates at the specified time point.

<!-- -->

static Trajectory.from_dict(*d*)[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/utils/_trajectory.py#L118-L138)
Create a Trajectory object from a dictionary representation.

Parameters:
**d** [`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]
Dictionary containing trajectory data.

Return type:
[`Trajectory`](#scvi.external.decipher.utils.Trajectory "scvi.external.decipher.utils._trajectory.Trajectory")

Returns:
Trajectory New Trajectory object initialized with data from dictionary.

<!-- -->

Trajectory.to_dict()[\[source\]](https://github.com/scverse/scvi-tools/blob/1.5.3/src/scvi/external/decipher/utils/_trajectory.py#L100-L116)
Convert trajectory object to dictionary representation.

Return type:
[`dict`](https://docs.python.org/3/builtins/stdtypes.html#dict "(in Python v3.15)")\[[`str`](https://docs.python.org/3/builtins/stdtypes.html#str "(in Python v3.15)"), [`Any`](https://docs.python.org/3/library/typing.html#typing.Any "(in Python v3.15)")\]

Returns:
Dict\[str, Any\] Dictionary containing trajectory data including cluster locations, cluster IDs, trajectory points, times, point density and representation key.
