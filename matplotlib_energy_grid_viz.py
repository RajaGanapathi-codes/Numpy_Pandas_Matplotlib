import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

# 1. Setup Sample Grid Data
def generate_viz_data():
    """Generates synthetic hourly solar, wind, and demand data."""
    dates = pd.date_range('2025-06-01', periods=72, freq='h')
    
    # Solar: Bell curve (12pm peak)
    solar = np.sin(np.pi * (np.arange(72) % 24) / 24)**2 * 450
    solar[np.logical_not((np.arange(72) % 24).between(6, 18))] = 0
    
    # Wind: Random walk with 150 kW baseline
    wind = 150 + np.cumsum(np.random.normal(0, 15, 72)).clip(0, 500)
    
    # Demand: Double peak (8am and 7pm)
    demand = 400 + 100 * np.sin(np.pi * (np.arange(72) % 24) / 12) + \
             150 * np.sin(2 * np.pi * (np.arange(72) % 24) / 24)**2

    return pd.DataFrame({
        "timestamp": dates,
        "Solar Generation (kW)": solar,
        "Wind Generation (kW)": wind,
        "Grid Demand (kW)": demand
    }).set_index('timestamp')

df = generate_viz_data()

# --- Matplotlib Scientific Visualization ---
plt.style.use('bmh') # Scientific style
fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(14, 10), sharex=True)

# 1. Stacked Generation vs. Demand Plot
ax1.set_title('⚡ Smart Grid Analysis: Generation vs. Demand (72h Forecast)', color='#1e293b', fontsize=18, fontweight='bold', pad=20)

# Smooth fills for aesthetics
ax1.fill_between(df.index, df['Solar Generation (kW)'], color='#fbbf24', alpha=0.35, label='Solar')
ax1.fill_between(df.index, df['Solar Generation (kW)'] + df['Wind Generation (kW)'], df['Solar Generation (kW)'], color='#38bdf8', alpha=0.35, label='Wind')

# Demand line (Contrast color)
ax1.plot(df.index, df['Grid Demand (kW)'], color='#dc2626', linewidth=2.5, linestyle='--', label='Demand Load', alpha=0.8)

ax1.set_ylabel('Power (kW)', fontsize=12, labelpad=10)
ax1.legend(facecolor='white', frameon=True, fontsize=10)
ax1.grid(True, linestyle=':', alpha=0.6)

# 2. Percentage Contribution Over Time
total_gen = df['Solar Generation (kW)'] + df['Wind Generation (kW)']
solar_perc = (df['Solar Generation (kW)'] / total_gen).fillna(0) * 100
wind_perc = (df['Wind Generation (kW)'] / total_gen).fillna(0) * 100

ax2.stackplot(df.index, solar_perc, wind_perc, labels=['Solar %', 'Wind %'], colors=['#fbbf24', '#38bdf8'], alpha=0.7)
ax2.set_title('🔋 Renewable Energy Contribution Mix (%)', color='#1e293b', fontsize=14, fontweight='600', pad=15)
ax2.set_ylim(0, 100)
ax2.set_ylabel('Percentage (%)', fontsize=12, labelpad=10)
ax2.set_xlabel('Timeline (Forecast Period)', fontsize=12, labelpad=10)

plt.tight_layout()

# Save locally to be shown as artifact
# plt.savefig('grid_performance_dashboard.png', dpi=300)

print("🎨 --- Energy Grid Visualization Dashboard Created --- 🎨")
print("Report: Solar generation is peaking at 12pm, Wind provides stable baseline.")
print("Tip: Use battery storage to offset the demand peaks at 7pm.")

# Final Visualization Result (Mockup)
# plt.show()
