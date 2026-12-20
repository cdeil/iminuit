.. include:: bibliography.txt

.. _contribute:

Contribute
==========

Please report bugs, missing documentation and feature requests on
`GitHub <https://github.com/scikit-hep/iminuit/issues>`_. A small example
that reproduces the problem helps us investigate.

Building from source
--------------------

You need a C++17 compiler. To try the latest development version in a
Python environment, run

.. code-block:: bash

    python -m pip install "iminuit @ git+https://github.com/scikit-hep/iminuit.git@develop"

To contribute a change, fork the repository on GitHub and clone your fork
with its Minuit2 submodule. Replace ``YOUR-USERNAME`` with your GitHub username.

.. code-block:: bash

    git clone --recurse-submodules -b develop https://github.com/YOUR-USERNAME/iminuit.git
    cd iminuit
    git switch -c my-change

Open your pull request against ``scikit-hep/iminuit`` on the ``develop`` branch.

Development workflow
--------------------

Run the tests in an isolated environment with `nox <https://nox.thea.codes/>`_.

.. code-block:: bash

    nox -s test

This installs your version of ``iminuit`` locally and all the dependencies needed to run the tests, and then runs the tests.

If you prefer to manage the virtual environment yourself, the dependency groups ``test``, ``doc``, and ``dev`` (both) in ``pyproject.toml`` list what you need. For example, with ``uv``:

.. code-block:: bash

    uv run pytest -n auto

Generate a coverage report:

.. code-block:: bash

    nox -s cov

Open ``build/htmlcov/index.html`` in a browser.

If you change something on the C++ side, then ``nox`` is not ideal. In this case you should install the build dependencies ``build``, ``pybind11``, ``scikit-build-core``.

Then you can run

.. code-block:: bash

    python -m build --no-isolation

Note, however, that this only builds the package and does not install it.

For verbose build output or debugging symbols, uncomment the corresponding
settings in the existing ``[tool.scikit-build]`` section of ``pyproject.toml``
and rebuild.

Build the documentation
-----------------------

The Docs workflow builds the site on pull requests and publishes it on
pushes to ``main``. To preview it locally, install Python 3.11,
`Pandoc <https://pandoc.org/installing.html>`_ and nox, then run

.. code-block:: bash

    nox -s doc

Open ``build/html/index.html`` in a browser. Set ``FAST=1`` to skip notebook
execution while editing prose. Run ``nox -s links`` to check links.

Making a release
----------------

Prepare the version and changelog on ``develop``. A push to ``main`` starts
the GitHub Actions workflow that publishes to PyPI and creates the GitHub
release. Follow the `release checklist
<https://github.com/scikit-hep/iminuit/blob/develop/doc/release.md>`_.
