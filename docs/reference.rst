Technical Reference
===================

Input Data Schema
-----------------

.. list-table:: Expected CSV Columns
   :widths: 20 15 65
   :header-rows: 1

   * - Column
     - Type
     - Description
   * - ``zone_id``
     - ``string``
     - Unique identifier for the municipal collection zone.
   * - ``material``
     - ``string``
     - Waste stream category (``plastics``, ``organics``, ``metals``, ``paper``).
   * - ``collected_tons``
     - ``float``
     - Total waste collected in metric tons.
   * - ``recovered_tons``
     - ``float``
     - Total material diverted from landfill in metric tons.

Command-Line Arguments
----------------------

``--input <path>``
   Path to the input CSV file containing zone-level waste records.

``--output <dir>``
   Directory where summary tables and diagnostic charts are saved.
