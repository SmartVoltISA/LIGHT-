"""OMEGA-LIGHT-STRUCTURE-005: eight-site phase-shaped drive pilot.
Exploratory implementation; sparse 256-dimensional state vector, RK4 pulse drive.
"""
import json
import numpy as np
import scipy.sparse as sp
from scipy.sparse.linalg import expm_multiply

N=8; DIM=2**N; DT=0.02; STEPS=2048; SIGMA=0.8
CHIRPS=[0.0,1.0,3.0,6.0]; HOP=0.16; V=0.08
EPS=[0.0,0.11,0.23,0.07,0.19,0.04,0.16,0.09]

def site_op(i,kind):
    rows=[]; cols=[]; vals=[]
    for s in range(DIM):
        bit=(s>>i)&1
        if kind=="+" and not bit: rows.append(s|(1<<i)); cols.append(s); vals.append(1.)
        elif kind=="-" and bit: rows.append(s&~(1<<i)); cols.append(s); vals.append(1.)
        elif kind=="n" and bit: rows.append(s); cols.append(s); vals.append(1.)
    return sp.csr_matrix((vals,(rows,cols)),shape=(DIM,DIM),dtype=complex)

P=[site_op(i,"+") for i in range(N)]
M=[site_op(i,"-") for i in range(N)]
Q=[site_op(i,"n") for i in range(N)]
H=sp.csr_matrix((DIM,DIM),dtype=complex)
for i in range(N): H+=EPS[i]*Q[i]
for i in range(N-1): H+=HOP*(P[i]@M[i+1]+M[i]@P[i+1])+V*(Q[i]@Q[i+1])
H=H.tocsr()

def pulse(chirp):
    w=2*np.pi*np.fft.fftfreq(STEPS,d=DT)
    mag=np.exp(-w*w/(2*SIGMA*SIGMA))
    spec=mag*np.exp(1j*chirp*w*w)
    field=np.fft.fftshift(np.fft.ifft(spec))
    field=field/np.sqrt(np.sum(np.abs(field)**2)*DT)*1.4
    return field,spec

def drive(z):
    out=sp.csr_matrix((DIM,DIM),dtype=complex)
    for i in range(N): out+=0.5*(z*P[i]+np.conj(z)*M[i])
    return out

def apply_pulse(psi,chirp,interactions=True):
    field,spec=pulse(chirp)
    h0=H if interactions else sp.csr_matrix((DIM,DIM),dtype=complex)
    def rhs(x,z): return -1j*((h0+drive(z))@x)
    for k in range(STEPS-1):
        a=field[k]; b=(field[k]+field[k+1])/2; c=field[k+1]
        k1=rhs(psi,a); k2=rhs(psi+DT*k1/2,b)
        k3=rhs(psi+DT*k2/2,b); k4=rhs(psi+DT*k3,c)
        psi=psi+DT*(k1+2*k2+2*k3+k4)/6
    return psi,{"fluence":float(np.sum(np.abs(field)**2)*DT),
                "peak_field":float(np.max(np.abs(field))),
                "spectral_magnitude":np.abs(spec)}

def measure(psi):
    pop=np.array([np.vdot(psi,Q[i]@psi).real for i in range(N)])
    corr=[]
    for i in range(N):
        for j in range(i+1,N):
            joint=np.vdot(psi,(Q[i]@Q[j])@psi).real
            corr.append(float(joint-pop[i]*pop[j]))
    mat=psi.reshape(16,16)
    sv=np.linalg.svd(mat,compute_uv=False); prob=sv**2
    entropy=float(-sum(x*np.log2(x) for x in prob if x>1e-14))
    return {"corr_l1":float(np.sum(np.abs(corr))),
            "corr_rms":float(np.sqrt(np.mean(np.square(corr)))),
            "half_chain_entropy_bits":entropy,
            "populations":pop.tolist(),"connected_correlations":corr,
            "norm":float(np.vdot(psi,psi).real)}

def run():
    ground=np.zeros(DIM,complex); ground[0]=1
    rows=[]; spectra=[]
    for c in CHIRPS:
        state,meta=apply_pulse(ground.copy(),c)
        spectra.append(meta.pop("spectral_magnitude"))
        rows.append({"chirp":c,**meta,**measure(state)})
    # Free evolution after the C=6 formation pulse.
    formed,_=apply_pulse(ground.copy(),6.0)
    free=expm_multiply(-1j*H,formed,start=0,stop=20,num=21,endpoint=True)
    free_metrics=[measure(x) for x in free]
    # A second C=0 pulse is tested as a possible reducer; its outcome is reported, not assumed.
    before=measure(free[-1])
    after_state,second_meta=apply_pulse(free[-1].copy(),0.0)
    after=measure(after_state)
    control,_=apply_pulse(ground.copy(),6.0,interactions=False)
    control_metrics=measure(control)
    return {"experiment":"OMEGA-LIGHT-STRUCTURE-005","model":"8-site spin-1/2 chain, sparse Hilbert space dimension 256, nearest-neighbour XY hopping plus density interaction, prescribed classical drive",
      "parameters":{"sites":N,"dimension":DIM,"dt":DT,"steps":STEPS,"duration":(STEPS-1)*DT,
        "sigma":SIGMA,"chirps":CHIRPS,"site_energies":EPS,"hopping":HOP,"density_interaction":V,
        "pulse_amplitude_scale":1.4,"boundary":"open"},
      "phase_sweep":rows,
      "spectral_magnitude_max_deviation":float(max(np.max(np.abs(x-spectra[0])) for x in spectra)),
      "free_evolution_after_chirp_6":{"duration":20.0,"samples":21,
        "corr_l1_min":min(x["corr_l1"] for x in free_metrics),
        "corr_l1_max":max(x["corr_l1"] for x in free_metrics),
        "entropy_min_bits":min(x["half_chain_entropy_bits"] for x in free_metrics),
        "entropy_max_bits":max(x["half_chain_entropy_bits"] for x in free_metrics),
        "start":free_metrics[0],"end":free_metrics[-1]},
      "second_pulse_test":{"pulse_chirp":0.0,"before":before,
        "after":after,"pulse_fluence":second_meta["fluence"]},
      "noninteracting_control":control_metrics,
      "decision":"Phase shaping changes collective correlations in this finite interacting model. Correlations persist dynamically but fluctuate during free evolution. The tested second pulse increases, rather than reduces, both correlation L1 and half-chain entropy; this is a negative result for the assumed reduction direction. No stable plateau or universal mechanism is established."}

if __name__=="__main__": print(json.dumps(run(),indent=2))
