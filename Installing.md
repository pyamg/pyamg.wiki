### Prerequisites

The suggested installation method is to use pip:

```
  pip install --upgrade pyamg
```

PyAMG requires the following packages:

- [NumPy](http://www.numpy.org) 1.4.1 or later
- [SciPy](http://www.scipy.org) 0.7.0 or later
- [nose](http://code.google.com/p/python-nose/) 0.10.1 or later

We highly recommend the following optional packages:

- [matplotlib](http://matplotlib.sourceforge.net/) 0.99.0 or later
- [IPython](http://ipython.scipy.org/moin/) 0.8.4 or later

Some of the visualization features use the optional package:

- [Paraview](http://www.paraview.org/) 3.4.0 or later

PyAMG has been tested on [Python](http://www.python.org/download/) v2.6 and v2.7.

### Binary Installers of Prerequisites

While the above prerequisites can each be installed from source, there are simpler ways to get up and running.

**Linux**

  - Standard package installers should have the above packages

**Windows**

  - Some users have had success with [Anaconda](http://www.continuum.io/downloads), which installs all the prerequisites with one executable.

**Mac OSX**

  - Some users have had success with [Anaconda](http://www.continuum.io/downloads) or [Canopy Express by Enthought](https://www.enthought.com/products/canopy/compare-subscriptions/), which installs all the prerequisites with one executable.


Refer to the [SciPy website](http://www.scipy.org/Download) for NumPy and SciPy installation methods.  Please contact [pyamg-user](http://groups.google.com/group/pyamg-user) if you would like to contribute a binary package or installer for your platform.

### Installing PyAMG from Source

- [Download Source Code](https://github.com/pyamg/pyamg/zipball/master)
- Install PyAMG 

    From the command prompt (in Windows, Mac or Nix) type

    ```
    cd pyamg
    python setup.py build
    sudo python setup.py install
    ```

- Test Installation

    Using Python or IPython (recommended) to run the following commands

    ```python
    import pyamg
    pyamg.test()
    ```

    should have output similar to

    ```
    Running unit tests for pyamg
    NumPy version 1.6.1
    NumPy is installed in /Library/Frameworks/Python.framework/Versions/2.6/lib/python2.6/site-packages/numpy
    SciPy version 0.10.0
    SciPy is installed in /Library/Frameworks/Python.framework/Versions/2.6/lib/python2.6/site-
      packages/scipy
    Python version 2.6.5 (r265:79359, Mar 24 2010, 01:32:55) [GCC 4.0.1 (Apple Inc. build 5493)]
    nose version 0.11.2
    PyAMG version 2.1.0
    PyAMG is installed in /Library/Frameworks/Python.framework/Versions/2.6/lib/python2.6/site-
      packages/pyamg
    ./Library/Frameworks/Python.framework/Versions/2.6/lib/python2.6/site-
      packages/pyamg/aggregation/adaptive.py:227: SparseEfficiencyWarning: Implicit conversion of A to CSR
      scipy.sparse.SparseEfficiencyWarning)
    ...................................................................................................
    ...................................................................................................          
    ............
    ----------------------------------------------------------------------
    Ran 191 tests in 87.782s

    OK
    ```

### Installing to a local directory 

On Linux systems we usually install PyAMG with

```
cd pyamg
python setup.py build
sudo python setup.py install
```

which places PyAMG in the standard site-packages directory (e.g. `/usr/local/lib/python2.5/site-packages/pyamg`).  However, if you lack super-user access on your system (i.e. you cannot `sudo`) then you'll need to install PyAMG to a local directory.  For example

```
mkdir $HOME/.local
cd pyamg
python setup.py build
python setup.py install --home=$HOME/.local
export PYTHONPATH=$HOME/.local/lib/python2.6/site-packages/
```

installs PyAMG to a `$HOME/.local/lib/python2.6/site-packages/` and adds the local site-packages directory to the list of directories to search for python packages.
