Tutorials
=========

Getting Started: Running Your First Waste Diversion Analysis
------------------------------------------------------------

In this hands-on lesson, you will set up **Circular Waste Recovery Tracker** locally and run a 12-week municipal waste simulation to produce a structured CSV log and a two-panel diagnostic chart.

Prerequisites
~~~~~~~~~~~~~

- Python 3.9 or higher
- Git and a command-line terminal (Ubuntu/Linux, macOS, or Windows)

Step 1: Clone the Repository
~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Open your terminal and download the project files:

.. code-block:: bash

   git clone https://github/AwuraSafo/circular-waste-recovery-tracker.git.com
   cd circular-waste-recovery-tracker

Step 2: Install Required Packages
~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~

Install ``pandas`` and ``matplotlib``:

.. code-block:: bash

   pip install pandas matplotlib

Step 3: Run the Simulation
~~~~~~~~~~~~~~~~~~~~~~~~~~

Execute the main tracking script to generate sample zone logs and visual diagnostics:

.. code-block:: bash

   python recovery_tracker.py

When the script finishes, you will see two newly generated outputs in your project folder:

- ``waste_recovery_logs.csv``: Zone-by-zone weekly collection and recovery metrics.
- ``waste_recovery_dashboard.png``: A two-panel chart showing diversion percentages and recovered metric tonnage.
