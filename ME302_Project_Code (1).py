import math
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Problem Constants (given in the question)
gamma = 1.4           # Specific heat ratio (air)
R = 287.0             # Gas constant (J/kg-K)
T01 = 293.0           # Inlet stagnation temperature (K)
mu = 1.83e-5          # Dynamic viscosity (kg/m-s)

M4 = 0.5              # Mach number at test section
Re = 3.0e6            # Reynolds number requirement

l_proto = 0.2         # Prototype length (m)
D3 = 0.6              # Upstream pipe diameter (m)
L = 1.5               # Diffuser length (m)

P_ref = 101325.0      # Reference pressure (Pa)
P_min = 200e3         # Minimum allowed pressure (Pa)

# Load compressor map data

# Columns: mdot_ref, T0_ratio, p0_ratio
df = pd.read_excel("Compressor_operation_map.xlsx")
df.columns = ["mdot_ref", "T0_ratio", "p0_ratio"]

# Flow relations at station 4 (M = 0.5)

T04_T4 = 1 + (gamma - 1) / 2 * M4**2      # Temp ratio
p04_p4 = T04_T4 ** (gamma / (gamma - 1))  # P ratio

# Closed-form expression for scale

mdot_coeff = Re * mu * math.pi * l_proto

# Intermediate const. from derived eq.
C_Re = Re * mu * p04_p4 / (
    M4 * math.sqrt(gamma * T04_T4 / R) * l_proto
)

K_scale = math.sqrt(
    C_Re * math.sqrt(T01) / (0.985 * mdot_coeff * P_ref)
)

# Evaluate scale for each compressor operating point

df["scale"] = K_scale * np.sqrt(
    df["mdot_ref"] * np.sqrt(df["T0_ratio"]) / df["p0_ratio"]
)

best = df[df["scale"] <= 1.0].loc[df["scale"].idxmax()]

scale = best["scale"]
mdot_ref = best["mdot_ref"]
T0_ratio = best["T0_ratio"]
p0_ratio = best["p0_ratio"]


# Back-calculate flow properties and pressures

l_model = scale * l_proto
D4 = 2 * l_model

T04 = T01 * T0_ratio
T4 = T04 / T04_T4

a4 = math.sqrt(gamma * R * T4)   # Speed of sound
C4 = M4 * a4                     # Flow velocity

rho4 = Re * mu / (C4 * l_model)  # Density from Reynolds number
p4 = rho4 * R * T4               # Static P
p04 = p4 * p04_p4                # Stagnation P


theta = math.degrees(math.atan((D4 - D3) / (2 * L)))


p03 = p04

# P losses
p02 = p03 / 0.985        # 1.5% loss
p01 = p02 / p0_ratio     # compressor relation
p05 = 0.95 * p04         # throttle loss

# Actual mass flow
mdot = mdot_coeff * scale

# Display results
print("ME302 COURSE PROJECT — FINAL RESULTS \n")

print(f"Maximum scale              : {scale:.4f}")
print(f"Model length (cm)          : {l_model*100:.2f}")
print(f"Test section diameter (cm) : {D4*100:.2f}")
print(f"Diffuser angle (deg)       : {theta:.2f}  (negative ⇒ nozzle)")

print("\n--- Flow properties at station 4 ---")
print(f"T04 (after compressor)     : {T04:.2f} K")
print(f"T4                         : {T4:.2f} K")
print(f"Speed of sound a4          : {a4:.2f} m/s")
print(f"Velocity C4                : {C4:.2f} m/s")

print("\n--- Pressure distribution ---")
print(f"p4   (static)              : {p4/1e3:.2f} kPa")
print(f"p04  (stagnation)          : {p04/1e3:.2f} kPa")
print(f"p02  (compressor outlet)   : {p02/1e3:.2f} kPa")
print(f"p05  (throttle exit)       : {p05/1e3:.2f} kPa")
print(f"p01  (compressor inlet)    : {p01/1e3:.2f} kPa")

print("\n--- Compressor operating point ---")
print(f"mdot_ref                   : {mdot_ref:.4f} kg/s")
print(f"P0 ratio                  : {p0_ratio:.4f}")
print(f"T0 ratio                  : {T0_ratio:.4f}")
print(f"Actual mass flow          : {mdot:.4f} kg/s")

print("\n--- Constraint checks ---")
print(f"p4  >= 200 kPa -  {p4/1e3:.2f}  {'PASS' if p4 >= P_min else 'FAIL'}")
print(f"p01 >= 200 kPa -  {p01/1e3:.2f}  {'PASS' if p01 >= P_min else 'FAIL'}")
print(f"p05 >= p01     -  {p05/1e3:.2f} >= {p01/1e3:.2f}  {'PASS' if p05 >= p01 else 'FAIL'}")

# Plots
# Plot 1: compressor map with operating point

plt.figure(figsize=(8, 5))

plt.scatter(df["mdot_ref"], df["p0_ratio"],
            s=15, label="Compressor map")

plt.scatter(mdot_ref, p0_ratio,
            s=150, marker="X", zorder=5,
            label="Selected operating point")

plt.xlabel("Reference mass flow (kg/s)")
plt.ylabel("Pressure ratio (p02/p01)")
plt.title("Compressor Map with Operating Point")

plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("compressor_operating_point.png", dpi=150)
plt.show()

# Plot 2: Scale vs mdot_ref 
plt.figure(figsize=(8, 5))

plt.scatter(df["mdot_ref"], df["scale"],
            s=20, label="All compressor points")

plt.scatter(mdot_ref, scale,
            s=150, marker="X", zorder=5,
            label=f"Selected point (scale={scale:.4f})")

plt.axhline(1.0, linestyle="--", label="Scale limit = 1")

plt.xlabel("Reference mass flow (kg/s)")
plt.ylabel("Scale")
plt.title("Scale vs Compressor Mass Flow")

plt.legend()
plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("scale_vs_mdot.png", dpi=150)
plt.show()


# Plot 3: Pressure Cascade 
stations = ["p01", "p02", "p03", "p04", "p05"]
pressures = [p01/1e3, p02/1e3, p03/1e3, p04/1e3, p05/1e3]

plt.figure(figsize=(8, 5))

plt.plot(stations, pressures, marker='o')

for i, val in enumerate(pressures):
    plt.text(i, val + 2, f"{val:.1f}", ha='center')

plt.xlabel("Stations")
plt.ylabel("Pressure (kPa)")
plt.title("Pressure Variation Across System")

plt.grid(True, linestyle="--", alpha=0.5)
plt.tight_layout()

plt.savefig("pressure_cascade.png", dpi=150)
plt.show()