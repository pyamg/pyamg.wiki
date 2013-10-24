### Release notes and change list for v2.0

- A number of bug changes and minor enhancements
- Added support for Complex Matrices (see Examples/Complex)
- Expanded classical splitting routines to include PMIS, PMISc, CLJP, and CLJPc
- Included a so-called blackbox call that includes the best guess at a robust solver: pyamg.blackbox.solve
- Reduced the memory footprint of the MG hierarchy.
- Added new examples on the basics of PyAMG, blackbox support, complex support, nonsymmetric support, 
and attempts at diagnosing the matrix for the optimal solver.
- Added support for nonsymmetric matrices (see Examples/Nonsymmetric)

### Release notes and change list for v2.1, July 29, 2013
- A number of bug changes and minor enhancements
- Improved pep8 compliance
- Improved structure of the smoothed aggregation, rootnode and ruge_stuben solvers
    - Clearly blocked out strength, aggregation and interpolation routines
    - Unified the format of the strength of connection matrix (called C in the code).
      C is now a CSR matrix where each entry is either a float in [0,1] or bool
    - Simplified the preprocess_* routines
    - Renamed Bimprove() to improve_candidates() which is a more descriptive name