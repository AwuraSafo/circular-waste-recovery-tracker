How-To Guides
=============

How to Customize Carbon Emission Factors
----------------------------------------

To update material-specific greenhouse-gas conversion rates for a local municipality:

1. Open ``recovery_tracker.py`` and locate the emission factor mapping dictionary.
2. Update the numeric factor (in kg |CO2e| avoided per kg diverted) for the target material key (``organics``, ``plastics``, ``metals``, or ``paper``).
3. Save ``recovery_tracker.py`` and re-run the pipeline to recalculate zone-level carbon savings.

How to Audit Multi-Zone CSV Logs
--------------------------------

To verify that exported records meet schema and data-integrity standards:

1. Open ``waste_recovery_logs.csv`` after running the tracker.
2. Confirm that ``diverted_kg`` never exceeds ``collected_kg`` for any zone-week entry.
3. Filter for any zone with a diversion rate below 40% to flag priority intervention districts.

.. |CO2e| replace:: CO\ :sub:`2`\ e
