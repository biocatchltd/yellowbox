.. _installation:

Installation
------------

Yellowbox is available on PyPI:

.. code-block:: console

    $ pip install yellowbox

Python 3.11 or later is required.

Most services are in their own packages. To install one together with Yellowbox, use its extra, for example:

.. code-block:: console

    $ pip install yellowbox[redis]

These packages require Python 3.14 or later, except for ``kafka``. On older versions, the other extras install nothing.

See :ref:`extras` for the full list. For development purposes, you can also install the ``dev`` extra, which will install
all of the extras.
