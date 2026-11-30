quasar-plotting
===============

Plotting routines for spectra and fitted models from the Quasar spectral
modeling framework. Split out of ``quasar-decrypt`` (previously
``quasar_decrypt.plotting``).

Structure
---------

The package is built from small, composable pieces, with every plotter
assembled from them:

- ``managers``: figure, colors, labels, limits, scales, legends and the
  ``Spectrum``/model being plotted.
- ``layers``: what is drawn (data, components, residuals, differences,
  templates, windows).
- ``annotation``: model-specific annotations (power law, Balmer, Fe II, host).
- ``diagnostics``: emission-line diagnostic helpers.
- ``plotters``: the public plotters, one module per model component
  (``standard``, ``continuum``, ``balmer``, ``host``, ``iron``,
  ``emission_lines``).

Only the plotters are exposed at the top level, and each is imported on first
access:

.. code-block:: python

    from quasar_plotting import QuickPlotter

    plotter = QuickPlotter(spectrum=spectrum).plot()

``Spectrum.plot()`` and the ``plot*`` methods of the window classes in
``quasar-decrypt`` call into this package.

Installation
------------

Install the packages in dependency order (see the repository root), then:

.. code-block:: bash

    pip install -e ./quasar-plotting
    pip install -e ./quasar-plotting[dev]   # adds pytest/black/isort

Requirements: Python 3.12+, ``quasar-typing``, ``quasar-utils``,
``quasar-models``, ``quasar-errors`` and ``quasar-decrypt`` (all pinned to
0.1.0), plus pydantic, astropy, numpy, matplotlib and lazy-imports.

Note that ``quasar-decrypt`` imports this package lazily, so it is only needed
at runtime when plotting.

Development
-----------

.. code-block:: bash

    pytest ./quasar-plotting
    black --line-length 79 src/ tests/
    isort src/ tests/
    ruff check .
