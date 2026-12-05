Quickstart & How-To Guides
==========================

Installation
------------

Clone the repository and install the required Python packages:

.. code-block:: bash

   git clone https://github.com
   cd circular-waste-recovery-tracker
   pip install -r requirements.txt

Running the Pipeline
--------------------

Execute the main analysis script to process sample zone data and generate summary metrics:

.. code-block:: bash

   python tracker.py --input data/sample_waste_logs.csv --output outputs/

How to Add Custom Emission Factors
----------------------------------

To update material-specific carbon conversion rates:

1. Open the configuration dictionary in ``tracker.py``.
2. Update the numeric factor (in metric tons |CO2e| per ton diverted) for the target material key.
3. Re-run the pipeline to regenerate updated zone summaries.

.. |CO2e| replace:: CO\ :sub:`2`\ e
