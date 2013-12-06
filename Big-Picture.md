### What is PyAMG?

How does PyAMG fit into the scientific computing world?
AMG is a multilevel technique for solving large-scale linear systems with optimal or near-optimal efficiency.  Unlike geometric multigrid, AMG requires little or no geometric information about the underlying problem and develops a sequence of coarser grids directly from the input matrix.  This feature is especially important for problems discretized on unstructured meshes and irregular grids.

- PyAMG is an open source Python-based implementation of multiple AMG variants
- PyAMG solves large linear systems with algebraic multigrid methods.
- PyAMG benefits from a wealth of scientific libraries in Python
- SciPy provides sparse linear algebra support (`scipy.sparse`) and IO
- NumPy provides dense linear algebra (`numpy.linalg`) and sophisticated array processing facilities
- Matplotlib provides extensive plotting functionality
- Conformance to Python conventions and modularity of design allows libraries, like PyAMG, to leverage these components without creating fragile dependencies

### PyAMG Software Ecosystem
[[https://raw.github.com/wiki/pyamg/pyamg/Images/SoftwareEcosystem_Small.png|width=500px|alt=Software Ecosystem Diagram]]

### PyAMG Application Anatomy
[[https://raw.github.com/wiki/pyamg/pyamg/Images/ApplicationAnatomy_Small.png|width=625px|alt=Application Anatomy Diagram]]

### Hybrid Language Approach with Python

- Python itself is not designed for HPC
- However, performance-sensitive portions of most applications are a small fraction of the total codebase (Pareto principle)
    - E.g. IO, handling configuration files, passing pointers around
    - Illustrate the point with some function in PyAMG
- Suggests hybrid strategy
- Flexible and friendly language (Python) by default
- 20% Natively compiled language (C\C++\Fortran) for performance sensitive parts
- Python is good "glue"
- Interfaces with C/C++/Fortran and many others
- Freely available and widely deployed
- Python comes with PIL, XML, email, networking protocols and file formats, etc.

### Related Software
- Core Libraries
    - NumPy
    - SciPy
- Finite Elements
    - FiPy
    - Dolfin
    - sfepy
- Graphs
    - Networks
    - PyMETIS
- Visualization
    - Matplotlib
   - Paraview

### PyAMG Features

PyAMG features implementations of:

- Ruge-Stuben (RS) or Classical AMG
- AMG based on Smoothed Aggregation (SA)
- AMG based on Rootnode Aggregation

and experimental support for:

- Adaptive Smoothed Aggregation (αSA)
- Compatible Relaxation (CR)

### PyAMG Objectives

- ease of use
    - interface is accessible to non-experts
    - extensive documentation and references
- speed
    - solves problems with millions of unknowns efficiently
    - core multigrid algorithms are implemented in C++ and translated through SWIG
    - sparse matrix support provided by scipy.sparse
- readability
    - source code is organized into intuitive components
- extensibility
    - core components can be reused to implement additional techniques
    - new features are easy integrated
- experimentation
    - facilitates rapid prototyping and analysis of multigrid methods
- portability
    - tested on several platforms
    - relies only on Python, NumPy, and SciPy

### Further Reading
- See the [FAQ](Frequently-Asked-Questions)
- Refer to [[Tutorial]] or [[Examples]] for simple examples and more complex applications of PyAMG
