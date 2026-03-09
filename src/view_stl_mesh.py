"""view_stl_mesh.py — Visualize STL mesh files using matplotlib and numpy-stl.

This script loads an STL geometry file and displays it as a 3D visualization
using matplotlib's mplot3d toolkit. It is designed for quick inspection of
STL mesh geometries used in FEM/PDE simulations.

Usage:
    python src/view_stl_mesh.py

    To use with a different mesh file, modify the 'from_file' path or run
    from Python:
    >>> from stl import mesh
    >>> my_mesh = mesh.Mesh.from_file('path/to/your.stl')

Author: Daniel Castillo-Castro
"""

import numpy
from stl import mesh
from mpl_toolkits import mplot3d
from matplotlib import pyplot

# Using an existing stl file:
your_mesh = mesh.Mesh.from_file("BracketWithHole.stl")

# Create a new plot
figure = pyplot.figure()
axes = mplot3d.Axes3D(figure)

# Load the STL files and add the vectors to the plot
# your_mesh = mesh.Mesh.from_file('tests/stl_binary/HalfDonut.stl')
axes.add_collection3d(mplot3d.art3d.Poly3DCollection(your_mesh.vectors))

# Auto scale to the mesh size
scale = your_mesh.points.flatten()
axes.auto_scale_xyz(scale, scale, scale)

# Show the plot to the screen
pyplot.show()