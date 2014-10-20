- How do I report a bug?
    - Feel free to send a message to [pyamg-user](http://groups.google.com/group/pyamg-user) or submit a [bug report](https://github.com/pyamg/pyamg/issues?state=open) (or both).
- I have a question that isn't answered here, where go for help?
    - Send a message to [pyamg-user](http://groups.google.com/group/pyamg-user).
- How do I contact the PyAMG developers?
    - Send a message to [pyamg-user](http://groups.google.com/group/pyamg-user).
- How do I cite PyAMG?
    - https://github.com/pyamg/pyamg/wiki/Citing-PyAMG
- I'd like to know more about AMG.  What references and resources do you recommend?
    - _A Multigrid Tutorial_, by Briggs, Henson, McCormick 
    -  [Slides](https://computation.llnl.gov/casc/people/henson/mgtut/ps/mgtut.pdf)
    - _Multigrid_ by Trottenberg, Oosterlee, Schuller 
    - _Algebraic Multigrid By Smoothed Aggregation For Second And Fourth Order Elliptic Problems_ by Vanek , Mandel, Brezina [CiteSeer](http://citeseer.ist.psu.edu/viewdoc/summary?doi=10.1.1.30.5161)
    - Refer to docstrings for more specific references.
- I'd like to know more about iterative methods.  What references and resources do you recommend?
    - [Iterative methods for sparse linear systems](http://www-users.cs.umn.edu/~saad/books.html)
- Where can I find examples of how to use PyAMG?
    - First follow the [[Tutorial]]
    - Then look at the [[Examples]]
    - [Generate](https://github.com/pyamg/pyamg/wiki/Generating-Sphinx-Documentation) the Sphinx documentation in pyamg/Docs 
- How do I count downloads for PyAMG?
    - PyPi download counts are available at https://crate.io/packages/pyamg/#description
    - Github traffic page (only available to developers from the Graphs page) gives clone statistics.
    - Download counts for release assets are available through two commands.
      First, type

           curl -i https://api.github.com/repos/pyamg/pyamg/releases

      which describes all the release IDs for pyamg.  And then once you've chosen an ID 
      (say 17520 for PyAMG 2.1), typing

          curl -i https://api.github.com/repos/pyamg/pyamg/releases/17520/assets
      
      tells you how many downloads have happened for that ID.  Note that you have to upload a specific file
      for the release to do this.  This will not count clones.  To upload release assets, see
      https://developer.github.com/v3/repos/releases/#upload-a-release-asset

      Other useful websites here are,
      - http://developer.github.com/v3/repos/releases/#create-a-release, 
      - https://github.com/blog/1547-release-your-software, 
      - http://developer.github.com/v3/repos/releases/#list-assets-for-a-release, 