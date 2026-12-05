Circular Waste Recovery Tracker Documentation
=============================================

**Circular Waste Recovery Tracker** is a reproducible Python analytics and visualization pipeline for evaluating municipal waste diversion, material recovery rates, and greenhouse-gas abatement across urban and peri-urban collection zones.

.. toctree::
   :maxdepth: 2
   :caption: Contents

   quickstart
   reference

Overview & Architecture
-----------------------

Municipal solid-waste monitoring in rapidly growing peri-urban districts often suffers from fragmented records. This pipeline standardizes zone-level collection logs, computes material recovery efficiency, and generates diagnostic charts for community and policy reporting.

Core Analytical Stages
~~~~~~~~~~~~~~~~~~~~~~

1. **Schema Validation:** Enforces standardized zone identifiers, material categories, and non-negative tonnage checks.
2. **Diversion & Carbon Modelling:** Calculates zone-level recovery percentages and estimated metric tons of |CO2e| avoided using material-specific emission factors.
3. **Visual Diagnostics:** Exports publication-ready summary charts via ``matplotlib``.

.. |CO2e| replace:: CO\ :sub:`2`\ e
