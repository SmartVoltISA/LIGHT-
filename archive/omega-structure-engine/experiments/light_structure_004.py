"""OMEGA-LIGHT-STRUCTURE-004: phase-shaped light driving a 3-site interacting system."""
import json
import numpy as np

NQ=3
DIM=2**NQ
DT=0.01
N_STEPS=8192
SIGMA=0.8
PEAK_REFERENCE=2.5
CHIRPS=[0.0,0.5,1.0,2.0,4.0,8.0]
EPS=[0.0,0.32,0.71]
HOPPING=[0.22,0.18]
INTERACTION=[0.10,0.07]
PAIRS=[(0,1),(1,2),(0,2)]

def operators():
    plus=[]; minus=[]; number=[]
    for i in range(NQ):
        sp=np.zeros((DIM,DIM),dtype=complex)
        for state in range(DIM):
            if not ((state>>i)&1): sp[state|(1<<i),state]=1.0
        plus.append(sp); minus.append(sp.conj().T); number.append(plus[-1]@minus[-1])
    return plus,minus,number
SP,SM,NUM=operators()

def material_hamiltonian(include_interactions=True):
    h=sum(EPS[i]*NUM[i] for i in range(NQ))
    if include_interactions:
        for i in range(2):
            h+=HOPPING[i]*(SP[i]@SM[i+1]+SM[i]@SP[i+1])
            h+=INTERACTION[i]*(NUM[i]@NUM[i+1])
    return np.asarray(h,dtype=complex)

def pulse(chirp):
    omega=2*np.pi*np.fft.fftfreq(N_STEPS,d=DT)
    base=np.exp(-(omega**2)/(2*SIGMA**2))
    spectrum=base*np.exp(1j*chirp*omega**2)
    field=np.fft.fftshift(np.fft.ifft(spectrum))
    field/=np.sqrt(np.sum(np.abs(field)**2)*DT)
    reference=np.fft.fftshift(np.fft.ifft(base))
    reference/=np.sqrt(np.sum(np.abs(reference)**2)*DT)
    field*=PEAK_REFERENCE/np.max(np.abs(reference))
    return field,spectrum

def evolve(chirp,include_interactions=True,include_drive=True):
    field,spectrum=pulse(chirp)
    h0=material_hamiltonian(include_interactions)
    psi=np.zeros(DIM,dtype=complex); psi[0]=1.0
    def derivative(state,drive):
        h=h0.copy()
        if include_drive:
            for i in range(NQ): h+=0.5*(drive*SP[i]+np.conj(drive)*SM[i])
        return -1j*(h@state)
    for k in range(N_STEPS-1):
        a=field[k]; b=(field[k]+field[k+1])/2; c=field[k+1]
        k1=derivative(psi,a); k2=derivative(psi+DT*k1/2,b)
        k3=derivative(psi+DT*k2/2,b); k4=derivative(psi+DT*k3,c)
        psi+=DT*(k1+2*k2+2*k3+k4)/6
    populations=np.array([np.vdot(psi,NUM[i]@psi).real for i in range(NQ)])
    coherences=[]; connected=[]
    for i,j in PAIRS:
        coherences.append(abs(np.vdot(psi,SP[i]@SM[j]@psi)))
        joint=np.vdot(psi,(NUM[i]@NUM[j])@psi).real
        connected.append(joint-populations[i]*populations[j])
    amplitudes=psi.reshape(2,4)
    singular=np.linalg.svd(amplitudes,compute_uv=False)
    entropy=-sum(x*x*np.log2(x*x) for x in singular if x*x>1e-14)
    return {"chirp":float(chirp),"populations":populations.tolist(),
      "pair_coherence_abs":coherences,"connected_number_correlations":connected,
      "entanglement_entropy_site0_vs_sites12_bits":float(entropy),
      "state_norm":float(np.vdot(psi,psi).real),
      "fluence":float(np.sum(np.abs(field)**2)*DT),
      "peak_field":float(np.max(np.abs(field))),"spectral_magnitude":np.abs(spectrum)}

def run_experiment():
    runs=[evolve(c) for c in CHIRPS]
    ref=runs[0]["spectral_magnitude"]
    specdev=max(float(np.max(np.abs(r["spectral_magnitude"]-ref))) for r in runs)
    controls=[evolve(c,include_interactions=False) for c in (0.0,1.0,4.0)]
    return {"experiment":"OMEGA-LIGHT-STRUCTURE-004",
      "model":"three-site interacting XY chain with density interaction and prescribed classical complex drive",
      "parameters":{"dt":DT,"steps":N_STEPS,"duration":(N_STEPS-1)*DT,"sigma":SIGMA,
        "peak_reference":PEAK_REFERENCE,"site_energies":EPS,"hopping":HOPPING,
        "density_interaction":INTERACTION,"chirps":CHIRPS},
      "max_spectral_magnitude_deviation":specdev,
      "fluence_min":min(r["fluence"] for r in runs),"fluence_max":max(r["fluence"] for r in runs),
      "runs":[{k:v for k,v in r.items() if k!="spectral_magnitude"} for r in runs],
      "noninteracting_controls":[{k:v for k,v in r.items() if k!="spectral_magnitude"} for r in controls],
      "interpretation":"Phase shaping changes final many-body correlations and entanglement in this interacting toy model at equal fluence and spectral magnitude. The fixed graph does not undergo physical bond rearrangement."}

if __name__=="__main__": print(json.dumps(run_experiment(),indent=2))
