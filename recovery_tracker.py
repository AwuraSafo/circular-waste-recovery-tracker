import random
import pandas as pd
import matplotlib.pyplot as plt


# Emission reduction factors (kg CO2e avoided per kg diverted from landfill)
DIVERSION_CO2_FACTORS = {
    "Organic Compost": 0.45,
    "PET & HDPE Plastics": 1.50,
    "Scrap Metals": 2.10,
    "Paper & Cardboard": 0.90,
    "Residual Landfill": 0.00,
}

ZONES = ["Zone A - Commercial Core", "Zone B - Peri-Urban North", "Zone C - Residential East", "Zone D - Market Hub"]


def generate_waste_logs(weeks=12, seed=42):
    """Generate 12 weeks of municipal waste collection and recovery logs across 4 zones."""
    random.seed(seed)
    records = []

    for week in range(1, weeks + 1):
        for zone in ZONES:
            base_tonnage = {
                "Zone A - Commercial Core": 4200,
                "Zone B - Peri-Urban North": 3100,
                "Zone C - Residential East": 3600,
                "Zone D - Market Hub": 4800,
            }[zone]

            # Recovery rates vary by zone infrastructure and community sorting adoption
            organic_share = random.uniform(0.28, 0.42) if "Market" in zone or "Peri-Urban" in zone else random.uniform(0.18, 0.28)
            plastic_share = random.uniform(0.10, 0.18)
            metal_share = random.uniform(0.04, 0.08)
            paper_share = random.uniform(0.06, 0.12)
            landfill_share = max(0.0, 1.0 - (organic_share + plastic_share + metal_share + paper_share))

            streams = {
                "Organic Compost": round(base_tonnage * organic_share * random.uniform(0.95, 1.05), 2),
                "PET & HDPE Plastics": round(base_tonnage * plastic_share * random.uniform(0.95, 1.05), 2),
                "Scrap Metals": round(base_tonnage * metal_share * random.uniform(0.95, 1.05), 2),
                "Paper & Cardboard": round(base_tonnage * paper_share * random.uniform(0.95, 1.05), 2),
                "Residual Landfill": round(base_tonnage * landfill_share * random.uniform(0.95, 1.05), 2),
            }

            for stream, kg in streams.items():
                co2_saved = round(kg * DIVERSION_CO2_FACTORS[stream], 2)
                records.append({
                    "week": week,
                    "zone": zone,
                    "material_stream": stream,
                    "weight_kg": kg,
                    "diverted": stream != "Residual Landfill",
                    "co2e_avoided_kg": co2_saved,
                })

    return pd.DataFrame(records)


def summarize_and_plot(df, csv_out="waste_recovery_logs.csv", img_out="waste_recovery_dashboard.png"):
    """Compute circularity KPIs, export CSV logs, and generate a visual recovery chart."""
    df.to_csv(csv_out, index=False)

    total_kg = df["weight_kg"].sum()
    diverted_kg = df[df["diverted"]]["weight_kg"].sum()
    diversion_rate = (diverted_kg / total_kg) * 100
    total_co2_tonnes = df["co2e_avoided_kg"].sum() / 1000.0

    print("=== 12-Week Circular Waste Recovery Summary ===")
    print(f"Total Waste Tracked:     {total_kg:,.2f} kg")
    print(f"Total Diverted Material: {diverted_kg:,.2f} kg ({diversion_rate:.1f}% diversion rate)")
    print(f"Estimated CO2e Avoided:  {total_co2_tonnes:.2f} metric tonnes")

    # Prepare data for 2-panel visualization
    zone_summary = (
        df.groupby(["zone", "diverted"])["weight_kg"]
        .sum()
        .unstack(fill_value=0)
    )
    zone_summary["Diversion Rate (%)"] = (zone_summary[True] / (zone_summary[True] + zone_summary[False])) * 100

    stream_summary = (
        df[df["diverted"]]
        .groupby("material_stream")["weight_kg"]
        .sum()
        .sort_values(ascending=True)
    )

    fig, axes = plt.subplots(1, 2, figsize=(12, 5.2))

    # Left Panel: Landfill Diversion Rate by Urban Zone
    short_zones = [z.split(" - ")[1].replace(" ", "\n") for z in zone_summary.index]
    bars = axes[0].bar(short_zones, zone_summary["Diversion Rate (%)"], color="#2e7d32", alpha=0.85)
    axes[0].set_ylim(0, 80)
    axes[0].set_ylabel("Landfill Diversion Rate (%)")
    axes[0].set_title("Circular Material Diversion by Urban Zone")
    axes[0].grid(axis="y", linestyle="--", alpha=0.5)
    for bar in bars:
        height = bar.get_height()
        axes[0].text(bar.get_x() + bar.get_width() / 2.0, height + 1.5, f"{height:.1f}%", ha="center", fontsize=9)

    # Right Panel: Total Recovered Weight by Material Stream
    axes[1].barh(stream_summary.index, stream_summary.values / 1000.0, color="#00838f", alpha=0.85)
    axes[1].set_xlabel("Recovered Volume (Metric Tonnes)")
    axes[1].set_title("12-Week Recovered Volume by Material Stream")
    axes[1].grid(axis="x", linestyle="--", alpha=0.5)

    plt.tight_layout()
    plt.savefig(img_out, dpi=300)
    print(f"Saved analytical dashboard to {img_out}")


if __name__ == "__main__":
    logs_df = generate_waste_logs(weeks=12)
    summarize_and_plot(logs_df)
