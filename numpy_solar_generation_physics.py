import numpy as np

def calculate_solar_radiation(tilt_angle, azimuth, lat, day_of_year):
    """
    Advanced Solar Radiation Intensity Calculation using NumPy vectorization.
    Simulates the beam radiation on a tilted surface.
    """
    # 1. Declination Angle (delta)
    delta = 23.45 * np.sin(np.deg2rad(360/365 * (284 + day_of_year)))
    
    # 2. Convert angles to radians
    phi = np.deg2rad(lat)  # Latitude
    beta = np.deg2rad(tilt_angle) # Tilt
    gamma = np.deg2rad(azimuth) # Azimuth
    
    # 3. Time vector: Hour angles (omega) from 6am to 6pm
    omega = np.deg2rad(np.linspace(-90, 90, 48)) # Every 15 mins
    
    # 4. Solar Zenith Angle (theta_z)
    cos_theta_z = (np.sin(phi) * np.sin(delta) + 
                  np.cos(phi) * np.cos(delta) * np.cos(omega))
    
    # Clip values to ensure we only count daylight hours
    cos_theta_z = np.clip(cos_theta_z, 0, 1)
    
    # 5. Incident Angle on Tilted Surface (theta)
    # Using the standard collector radiation formula
    cos_theta = (np.sin(delta) * (np.sin(phi)*np.cos(beta) - np.cos(phi)*np.sin(beta)*np.cos(gamma)) + 
                 np.cos(delta) * np.cos(omega) * (np.cos(phi)*np.cos(beta) + np.sin(phi)*np.sin(beta)*np.cos(gamma)) + 
                 np.cos(delta) * np.sin(beta) * np.sin(gamma) * np.sin(omega))
    
    # Daylight clipping
    cos_theta = np.clip(cos_theta, 0, 1)
    
    # 6. Global Irradiance Simulation (I_total)
    I_sc = 1367 # Solar Constant W/m^2
    I_beam = I_sc * cos_theta
    
    return omega, I_beam

# --- Simulation Input ---
TILT = 30    # Optimal for most regions
AZIMUTH = 0  # Facing South
LAT = 34.05  # Los Angeles Latitude
DAY = 172    # Summer Solstice

omega, radiation = calculate_solar_radiation(TILT, AZIMUTH, LAT, DAY)

# NumPy Matrix Stats
print(f"☀️ --- Solar Physics Simulation (Day {DAY}) --- ☀️")
print(f"Max Irradiance: {np.max(radiation):.2f} W/m²")
print(f"Average Irradiance: {np.mean(radiation):.2f} W/m²")
print(f"Total Theoretical Daily Energy: {np.trapz(radiation, omega):.2f} kWh/m² equivalent")

# Matrix Transformation Example
# Rotate radiation vectors for a dynamic tracker
rotation_matrix = np.array([[np.cos(0.1), -np.sin(0.1)], 
                           [np.sin(0.1),  np.cos(0.1)]])
tracked_vector = np.dot(rotation_matrix, np.array([np.mean(radiation), np.max(radiation)]))

print(f"\n⚡ Tracker Displacement Vector: {tracked_vector}")
print("--- NumPy Operations Complete ---")
