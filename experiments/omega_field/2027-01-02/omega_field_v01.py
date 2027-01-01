import numpy as np

omega = 0.8
L, dx, dt, T = 100.0, 0.1, 0.04, 80.0
x = np.arange(-L, L + dx, dx)
k = np.sqrt(1.0 - omega**2)
check_steps = {0, 250, 500, 1000, 2000}

def acceleration(field):
    return (np.roll(field, -1) - 2*field + np.roll(field, 1))/dx**2 - np.sin(field)

def energy_density(field, velocity):
    gradient = (np.roll(field, -1) - np.roll(field, 1))/(2*dx)
    return 0.5*velocity**2 + 0.5*gradient**2 + 1 - np.cos(field)

def integrate(initial_velocity):
    phi = np.zeros_like(x)
    vh = initial_velocity + 0.5*dt*acceleration(phi)
    rows = []
    for step in range(int(T/dt) + 1):
        vel = vh - 0.5*dt*acceleration(phi)
        if step in check_steps:
            density = energy_density(phi, vel)
            total = density.sum()*dx
            local = density[np.abs(x) < 5].sum()*dx
            rows.append((step*dt, total, 100*local/total))
        phi_new = phi + dt*vh
        vh = vh + dt*acceleration(phi_new)
        phi = phi_new
    return rows

# Coherent exact sine-Gordon breather initial data.
v_breather = 4*k/np.cosh(k*x)
print("BREATHER")
for row in integrate(v_breather):
    print("time, total_energy, local_energy_percent:", row)

# Ten random localized multi-frequency controls, each normalized
# to the same initial energy (9.6) as the breather.
all_controls = []
for seed in range(1, 11):
    rng = np.random.default_rng(seed)
    noise = rng.normal(size=x.size)
    wave_numbers = np.fft.fftfreq(x.size, d=dx)*2*np.pi
    smooth = np.fft.ifft(np.fft.fft(noise)*np.exp(-0.5*(wave_numbers/2.0)**2)).real
    velocity = np.exp(-(x/3.0)**2)*smooth
    velocity *= np.sqrt(9.6/(np.sum(0.5*velocity**2)*dx))
    all_controls.append(integrate(velocity))

print("\\nRANDOM CONTROLS (local energy %; 10 seeds)")
for i, time in enumerate((0, 10, 20, 40, 80)):
    values = np.array([run[i][2] for run in all_controls])
    print(time, "median=", np.median(values),
          "min=", np.min(values), "max=", np.max(values))
