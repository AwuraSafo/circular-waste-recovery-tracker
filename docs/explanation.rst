Explanation
===========

Why Peri-Urban Waste Telemetry Matters
--------------------------------------

Rapidly urbanizing districts frequently lack granular, zone-level visibility into how much recoverable material is diverted from landfills versus lost as residual waste. Aggregating waste metrics at the zone and material-stream level helps municipal planners identify underperforming collection hubs and target sorting infrastructure where it yields the highest diversion gain.

Three-Stage Pipeline Architecture
---------------------------------

The pipeline separates data processing into three modular stages to keep validation, modeling, and reporting independent:

1. **Schema Validation:** Enforces standardized zone identifiers, material categories, and non-negative mass checks before aggregation.
2. **Diversion & Carbon Accounting:** Computes zone-level recovery ratios and multiplies diverted mass by material-specific emission factors to estimate metric tons of |CO2e| avoided.
3. **Visual Diagnostics:** Separates plotting logic (``matplotlib``) from raw calculations so summary CSV logs remain reproducible even in headless server environments.

.. |CO2e| replace:: CO\ :sub:`2`\ e
