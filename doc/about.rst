.. include:: bibliography.txt

.. _about:

About
=====

What is iminuit?
----------------

iminuit is a Python interface to the Minuit2_ C++ library maintained by
the ROOT team at CERN. See :ref:`install` to get started.

* Find a minimum with :meth:`iminuit.Minuit.migrad` or :meth:`iminuit.Minuit.simplex`.
* Estimate uncertainties from the local curvature with :meth:`iminuit.Minuit.hesse`
  or find profile intervals with :meth:`iminuit.Minuit.minos`.
* Pass parameters as individual arguments or as a NumPy array.
  Access fitted values and uncertainties by name.

Start with the :doc:`basic tutorial <notebooks/basic>` or the
:doc:`guide to built-in cost functions <notebooks/cost_functions>`.
The :doc:`error bands tutorial <notebooks/error_bands>` shows how to propagate
uncertainties with `jacobi <https://github.com/scikit-hep/jacobi>`_.

Who is using iminuit?
---------------------

This is a list of known users of iminuit. Please let us know if you use iminuit.
We'd like to keep in touch.

* **Scikit-HEP** – hist_, pyhf_ and cabinetry_
* **Modeling and fitting** – evermore_, zfit_, TensorWaves_ and sweights_
* **Astronomy** – Gammapy_, ctapipe_ and threeML_
* **Particle physics** – flavio_, PISA_ and pyerrors_
* **Detector data analysis** – pygama_ and waffles_
* **Scientific plotting** – Veusz_

Earlier users include lauztat_, probfit_ and TensorProb_.

Further reading
---------------

* The `MINUIT paper`_ by Fred James and Matts Roos (1975).
* The :download:`Minuit2 user's guide <mnusersguide.pdf>` by Fred James.
* Background on MIGRAD, including the `Quasi Newton Method`_,
  the `DFP formula`_ and William Davidon's
  `Variable Metric Method for Minimization`_.

Team
----

Piti Ongmongkolkul created iminuit as a successor to Jim Pivarski's
PyMinuit and PyMinuit2. Earlier maintainers include Piti Ongmongkolkul
and Chih-hsiang Cheng.

The Scikit-HEP_ community maintains iminuit. See the list of current
maintainers in `pyproject.toml
<https://github.com/scikit-hep/iminuit/blob/develop/pyproject.toml>`_.

Thank you to everyone who has contributed code, documentation, bug reports
and reviews! Explore the `contributors
<https://github.com/scikit-hep/iminuit/graphs/contributors>`_ and
`commit history <https://github.com/scikit-hep/iminuit/commits/develop/>`_.
