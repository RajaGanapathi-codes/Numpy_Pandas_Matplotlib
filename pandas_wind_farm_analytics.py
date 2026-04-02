import pandas as pd
import numpy as np

# 1. Create Synthetic Wind Power Dataset
def generate_wind_data(n_days=30):
    """Generates synthetic hourly wind speed and power generation data."""
    dates = pd.date_range(start='2025-01-01', periods=n_days*24, freq='h')
    
    # Wind speed follows a Weibull distribution (modeled here with random normal/gamma mix)
    wind_speed = np.abs(np.random.normal(7.5, 2.8, n_days*24))
    
    # Wind power = Cut-in speed (3 m/s), Rated speed (12 m/s), Cut-out (25 m/s)
    # Power is proportional to wind speed cubed (simplified model)
    power = np.where((wind_speed > 3) & (wind_speed < 25), 
                     (wind_speed**3) * 0.5, 0)
    
    # Add noise & missing data
    power += np.random.normal(0, 5, n_days*24)
    power[np.random.randint(0, n_days*24, 20)] = np.nan # Simulate faulty sensor

    return pd.DataFrame({
        "timestamp": dates,
        "wind_speed_ms": wind_speed,
        "power_kw": power
    })

df = generate_wind_data(n_days=60)

# --- Pandas Data Wrangling ---
print("💨 --- Wind Farm Analytics (Pandas) --- 💨")

# 1. Set index and Handle missing data
df.set_index('timestamp', inplace=True)
df['power_kw'] = df['power_kw'].interpolate(method='time').clip(lower=0)

# 2. Resample logic (Hourly to Daily)
daily_farm_report = df.resample('D').agg({
    'wind_speed_ms': ['mean', 'max'],
    'power_kw': ['sum', 'mean']
})

# 3. Custom Analytics Features
df['efficiency_metric'] = df['power_kw'] / (df['wind_speed_ms'] + 1) # Avoid div by zero
high_performance_days = daily_farm_report[daily_farm_report[('power_kw', 'sum')] > 1200]

# 4. Filtered Outputs
print(f"Total Dataset Rows: {len(df)}")
print(f"Total Power Generated (60 days): {df['power_kw'].sum():,.2f} kWh")
print("\n🔍 Top 5 Peak Performance Days:")
print(high_performance_days.head(5))

# 5. Export Summary using Pandas
# daily_farm_report.to_csv('wind_performance_report.csv')
print("\n✅ Daily Report Generated and Interpolated Successfully.")
