.. include:: bibliography.txt

.. _faq:

.. currentmodule:: iminuit

FAQ
===

How do I interpret the parameter errors?
----------------------------------------

After :meth:`Minuit.migrad` finds a minimum, check :attr:`Minuit.valid`.
Then choose the kind of uncertainty you need.

* :meth:`Minuit.hesse` estimates a covariance matrix from the local
  curvature. Check :attr:`Minuit.accurate` before using the symmetric
  uncertainties in :attr:`Minuit.errors`.
* :meth:`Minuit.minos` varies a parameter and minimizes over the others.
  Its lower and upper errors in :attr:`Minuit.merrors` can differ.
  Check the validity and limit flags on each side.

Both methods use :attr:`Minuit.errordef` to set the scale. Built-in costs
provide it. For your own cost, use ``Minuit.LEAST_SQUARES`` (1) for a
chi-square or ``Minuit.LIKELIHOOD`` (0.5) for a negative log-likelihood.

See the :doc:`comparison of HESSE and MINOS <notebooks/hesse_and_minos>`.
For troubleshooting, see sections 5.6 and 5.7 of the
`Fortran MINUIT manual <https://cds.cern.ch/record/2296388>`_ or the
:download:`Minuit2 user's guide <mnusersguide.pdf>`.

What happens to uncertainties near a limit?
-------------------------------------------

Near a parameter limit, an accurate covariance matrix can still give a
symmetric HESSE interval that extends outside the allowed range. For example,
consider a least-squares fit to one observation, 0.2, with unit uncertainty
and a non-negative parameter.

.. code-block:: python

    from iminuit import Minuit


    def chi2(x):
        return (x - 0.2) ** 2


    m = Minuit(chi2, x=0.5)
    m.errordef = Minuit.LEAST_SQUARES
    m.limits["x"] = (0, None)
    m.migrad().hesse()
    print(m.valid, m.fmin.has_accurate_covar)  # True True
    print(f"{m.values['x'] - m.errors['x']:.2f}")  # -0.69

    m.minos("x")
    err = m.merrors["x"]
    print(err.lower_valid, err.at_lower_limit)  # True True

The lower MINOS scan ends at zero, where the cost has risen by only about
0.04. The upper scan reaches the target rise of 1 near 1.2. Check the limit
flags alongside the scan validity flags when interpreting the result. A scan
can report success after reaching a parameter limit before the target rise.

Can one parameter limit depend on another parameter?
----------------------------------------------------

:attr:`Minuit.limits` sets independent bounds on each parameter.
For a constraint such as :math:`x^2 + y^2 \leq 3`, you can

* fit in polar coordinates with the radius bounded by :math:`\sqrt{3}`, or
* pass a nonlinear constraint to :meth:`Minuit.scipy`. See the
  :doc:`SciPy constraints tutorial <notebooks/scipy_and_constraints>`.

A sharp penalty outside the allowed region can mislead a gradient-based
minimizer. A constraint passed to SciPy does not carry over to a
subsequent HESSE or MINOS calculation.

What happens when I change the strategy?
----------------------------------------

:attr:`Minuit.strategy` controls how much work MIGRAD spends checking
derivatives and refining its estimate of the curvature.

* **0** skips the final Hessian calculation. Run :meth:`Minuit.hesse`
  separately if you need a reliable covariance matrix.
* **1** (default) recomputes the Hessian when the estimated change in
  the covariance matrix is large.
* **2** makes more checks and recomputes the Hessian even when the
  estimated change is small.

Try different strategies on a representative fit. Compare the minimum,
uncertainties and :attr:`Minuit.nfcn`. See :doc:`benchmark` for an example.

How do I get two- or three-sigma intervals?
-------------------------------------------

For a symmetric HESSE interval, multiply the one-sigma uncertainty by
two or three. For profile intervals, use ``m.minos(cl=2)`` or
``m.minos(cl=3)`` with the usual one-sigma ``errordef``.

Why do debug messages appear in the terminal?
---------------------------------------------

With ``print_level=2`` or higher, Minuit2 writes diagnostics from C++.
In Jupyter, some messages may appear in the terminal running the kernel.

How does MIGRAD decide when to stop?
------------------------------------

MIGRAD estimates how much further the cost could fall using a local
quadratic approximation. This estimate is the *estimated distance to
minimum* (EDM). :attr:`Minuit.tol` controls the EDM goal. It does not
specify a step size or a change between consecutive function values.

Inspect ``m.fmin`` for the EDM, its goal and whether the fit reached
the call limit. If the result is unexpected, draw the
:meth:`profile <Minuit.draw_mnprofile>` and check that the fitted
value is at the bottom. See also the :doc:`basic tutorial <notebooks/basic>`.

How do I cite iminuit?
----------------------

See Zenodo_ for the software citation. You can also select the exact
version used in your analysis. For the algorithms, cite the `MINUIT paper`_.
