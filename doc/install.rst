.. _install:

Installation
============

Choose one command for your project or environment.

.. list-table::
   :header-rows: 1

   * - Package source
     - Tool
     - Command
   * - `PyPI <https://pypi.org/project/iminuit/>`_
     - `uv <https://docs.astral.sh/uv/>`_ project
     - ``uv add iminuit``
   * - PyPI
     - pip
     - ``python -m pip install iminuit``
   * - `conda-forge <https://anaconda.org/conda-forge/iminuit>`_
     - `Pixi <https://pixi.sh/>`_ project
     - ``pixi add iminuit``
   * - conda-forge
     - conda
     - ``conda install -c conda-forge iminuit``

For Pixi, use a workspace with the ``conda-forge`` channel.
If no wheel is available for your platform, installing from PyPI
requires a C++ compiler. See :ref:`contribute` for source builds.

Optional features
-----------------

NumPy is the only required Python dependency. For example, to add SciPy
and plotting support to a uv project, run

.. code-block:: bash

    uv add "iminuit[scipy,plot]"

With pip, use ``python -m pip install "iminuit[scipy,plot]"``. With Pixi or
conda, install ``scipy`` and ``matplotlib`` alongside ``iminuit``.

Other PyPI extras are ``numba``, ``ipywidgets`` (Jupyter), ``qt`` (desktop),
``interactive`` (both interfaces), ``unicode`` and ``all``.

Next, try the :doc:`basic tutorial <notebooks/basic>`.
