# Circular Waste Recovery Tracker

A Python data analytics and visualization pipeline for tracking municipal solid waste streams, landfill diversion performance, and greenhouse gas (`CO2e`) reductions across urban and peri-urban collection zones.


## Overview

Rapidly urbanizing municipalities often lack granular, zone-level visibility into how much recoverable waste is diverted from landfills versus lost as residual waste. This tool models 12 weeks of multi-zone collection logs across four distinct urban profiles (`Commercial Core`, `Peri-Urban North`, `Residential East`, and `Market Hub`), quantifying material recovery rates across organic compost, plastics, metals, and paper alongside estimated carbon savings.

## Key Analytics & Features

- **Multi-Zone Waste Telemetry (`recovery_tracker.py`):** Models weekly waste generation and sorting efficiency across four urban/peri-urban collection zones (`187,945.29 kg` total tracked volume).
- **Circularity & Carbon Accounting:** Applies material-specific emission reduction factors (`kg CO2e` avoided per `kg` diverted) to quantify climate mitigation impact.
- **Automated CSV Logging:** Exports structured, audit-ready collection logs (`waste_recovery_logs.csv`) upon execution.
- **Visual Diagnostic Dashboard:** Generates a two-panel comparative chart highlighting zone-by-zone diversion percentages and recovered metric tonnage by material stream.

## Project Structure

- `recovery_tracker.py` - Data simulation, circularity KPI calculation, CSV exporter, and Matplotlib dashboard generator
- `waste_recovery_dashboard.png` - Generated two-panel circularity performance chart
- `README.md` - Project documentation and sample metrics

## Quick Start

1. **Clone the repository:**
   ```bash
   git clone https://github.com
   ```
2. **Navigate into the project directory:**
   ```bash
   cd circular-waste-recovery-tracker
   ```
3. **Install dependencies and run the tracker:**
   ```bash
   pip install pandas matplotlib
   python recovery_tracker.py
   ```

## Sample Output (12-Week Simulation)

- **Total Waste Tracked:** `187,945.29 kg`
- **Total Diverted Material:** `109,927.31 kg` (`58.5%` overall diversion rate)
- **Estimated CO2e Avoided:** `104.63 metric tonnes`

### Circular Material Diversion & Recovered Volume Dashboard
![Circular Waste Recovery Dashboard](waste_recovery_dashboard.png)

## Author

**Awura Ama Safo**
