"""
Ω-FIELD v0.2
1D sine-Gordon field experiments:
A) exact breather frequency sweep
B) localized field perturbations
C) localized multi-frequency initial conditions (10 random seeds)

Dependencies: numpy, pandas, matplotlib
"""
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

L, dx, dt, T = 100.0, 0.1, 0.03, 60.0
x = np.arange(-L, L + dx/2, dx)
steps = int(round(T/dt))
eval_times = [0, 10, 20, 40, 60]
eval_steps = {int(round(t/dt)): t for t in eval_times}

def acceleration(phi):
    return (np.roll(phi, -1) - 2*phi + np.roll(phi, 1))/dx**2 - np.sin(phi)

def energy_density(phi, vel):
    grad = (np.roll(phi, -1) - np.roll(phi, 1))/(2*dx)
    return 0.5*vel**2 + 0.5*grad**2 + 1 - np.cos(phi)

def simulate(phi0, vel0, radius):
    phi = phi0.copy()
    vh = vel0 + 0.5*dt*acceleration(phi)
    rows, snapshots = [], {}
    mask = np.abs(x) < radius
    for step in range(steps + 1):
        vel = vh - 0.5*dt*acceleration(phi)
        if step in eval_steps:
            t = eval_steps[step]
            ed = energy_density(phi, vel)
            total = ed.sum()*dx
            local = ed[mask].sum()*dx
            rows.append((t, total, 100*local/total, np.max(np.abs(phi))))
            snapshots[t] = phi.copy()
        if step < steps:
            new_phi = phi + dt*vh
            vh = vh + dt*acceleration(new_phi)
            phi = new_phi
    return rows, snapshots

records = []

# A) Exact sine-Gordon breather family.
for omega in [0.30, 0.50, 0.70, 0.80, 0.90, 0.95]:
    k = np.sqrt(1-omega**2)
    radius = 8/k
    rows, _ = simulate(np.zeros_like(x), 4*k/np.cosh(k*x), radius)
    for t, energy, local_pct, max_phi in rows:
        records.append(("frequency_sweep", omega, t, energy, local_pct,
                        np.nan, np.nan, max_phi))

# B) Localized perturbations to an omega=0.8 breather.
omega = 0.8
k = np.sqrt(1-omega**2)
radius = 8/k
v_exact = 4*k/np.cosh(k*x)
for eps in [0, 0.01, 0.03, 0.05, 0.10, 0.20]:
    phi0 = eps*np.exp(-(x/2)**2)
    rows, snapshots = simulate(phi0, v_exact, radius)
    for t, energy, local_pct, max_phi in rows:
        exact = 4*np.arctan((k/omega)*np.sin(omega*t)/np.cosh(k*x))
        error = np.sqrt(np.sum((snapshots[t]-exact)**2)*dx /
                        (np.sum(exact**2)*dx + 1e-12))
        records.append(("perturbation", omega, t, energy, local_pct,
                        100*error, eps, max_phi))

# C) Multi-frequency initial fields with random phases and amplitudes.
for seed in range(10):
    rng = np.random.default_rng(seed+100)
    envelope = np.exp(-(x/5)**2)
    velocity = np.zeros_like(x)
    for q in [0.35, 0.80, 1.35]:
        phase = rng.uniform(0, 2*np.pi)
        amplitude = rng.uniform(0.5, 1.5)
        velocity += amplitude*envelope*np.cos(q*x+phase)
    initial_energy = np.sum(0.5*velocity**2)*dx
    velocity *= np.sqrt(9.6/initial_energy)
    rows, _ = simulate(np.zeros_like(x), velocity, 10.0)
    for t, energy, local_pct, max_phi in rows:
        records.append(("multifrequency_formation", np.nan, t, energy,
                        local_pct, np.nan, np.nan, max_phi))

df = pd.DataFrame(records, columns=[
    "experiment", "omega", "time", "total_energy",
    "local_energy_percent", "relative_field_error_percent",
    "perturbation", "max_abs_phi"
])
df.to_csv("omega_field_v02_all_results.csv", index=False)

print("\\nFrequency sweep: local energy at t=60")
print(df[df.experiment=="frequency_sweep"].query("time==60")
      [["omega", "local_energy_percent"]].to_string(index=False))

print("\\nPerturbation response at t=60")
print(df[df.experiment=="perturbation"].query("time==60")
      [["perturbation", "local_energy_percent",
        "relative_field_error_percent"]].to_string(index=False))

print("\\nMulti-frequency runs: median and range")
print(df[df.experiment=="multifrequency_formation"]
      .groupby("time").local_energy_percent
      .agg(["median", "min", "max"]).to_string())

# Plot summary.
fig, axes = plt.subplots(1, 3, figsize=(15, 4.6))
for omega, group in df[df.experiment=="frequency_sweep"].groupby("omega"):
    axes[0].plot(group.time, group.local_energy_percent, label=f"ω={omega:.2f}")
axes[0].set_title("Frequency sweep")
axes[0].set_xlabel("Time")
axes[0].set_ylabel("Local energy (%)")
axes[0].grid(True, alpha=.3)
axes[0].legend(fontsize=7)

p = df[(df.experiment=="perturbation") & (df.time==60)]
axes[1].plot(p.perturbation, p.relative_field_error_percent, marker="o")
axes[1].set_title("Perturbation response")
axes[1].set_xlabel("Initial field perturbation")
axes[1].set_ylabel("Relative error (%)")
axes[1].grid(True, alpha=.3)

m = df[df.experiment=="multifrequency_formation"]
summary = m.groupby("time").local_energy_percent.agg(["median","min","max"])
axes[2].plot(summary.index, summary["median"], marker="o", label="Median")
axes[2].fill_between(summary.index, summary["min"], summary["max"],
                     alpha=.2, label="Min–max")
axes[2].set_title("Multi-frequency formation")
axes[2].set_xlabel("Time")
axes[2].set_ylabel("Energy inside |x| < 10 (%)")
axes[2].grid(True, alpha=.3)
axes[2].legend()

fig.tight_layout()
fig.savefig("omega_field_v02_summary.png", dpi=160)
plt.show()
