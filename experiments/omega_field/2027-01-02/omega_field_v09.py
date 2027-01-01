"""Ω-FIELD v0.9: provisional identity/history/relation tracker.
Run: python omega_field_v09.py
Dependencies: numpy, pandas, scipy.
The tracker is deliberately conservative: a detected peak is not automatically a physical entity.
"""
import numpy as np
import pandas as pd
from scipy.signal import find_peaks
from scipy.ndimage import gaussian_filter1d
from scipy.optimize import linear_sum_assignment

L,N,DT,T=80.0,2048,0.002,24.0
DX=2*L/N
X=np.linspace(-L,L-DX,N)
K=2*np.pi*np.fft.fftfreq(N,d=DX)
KIN=np.exp(-0.25j*K*K*DT)
SAMPLE=20
MIN_COMPONENT_MASS=0.08

def soliton(eta,x0,v,phase=0.0):
    return eta/np.cosh(eta*(X-x0))*np.exp(1j*(v*(X-x0)+phase))

def detect(psi):
    rho=np.abs(psi)**2
    smooth=gaussian_filter1d(rho,2.0)
    peaks,_=find_peaks(smooth,prominence=max(smooth.max()*0.015,1e-7),
                       distance=int(2.0/DX))
    peaks=sorted(peaks,key=lambda p:smooth[p],reverse=True)[:4]
    peaks=sorted(peaks,key=lambda p:X[p])
    derivative=np.fft.ifft(1j*K*np.fft.fft(psi))
    current=np.imag(np.conj(psi)*derivative)
    result=[]
    for j,p in enumerate(peaks):
        lo=0 if j==0 else (peaks[j-1]+p)//2
        hi=N if j==len(peaks)-1 else (p+peaks[j+1])//2
        r=rho[lo:hi]; xx=X[lo:hi]
        mass=float(r.sum()*DX)
        if mass<MIN_COMPONENT_MASS: continue
        centroid=float((xx*r).sum()*DX/mass)
        momentum=float(current[lo:hi].sum()*DX)
        width=float(np.sqrt(max(0.0,((xx-centroid)**2*r).sum()*DX/mass)))
        result.append(dict(peak_x=float(X[p]),centroid=centroid,mass=mass,
            momentum=momentum,width_rms=width,phase_at_peak=float(np.angle(psi[p])),
            peak_density=float(rho[p])))
    return result

def run_case(V0,kind,phase0):
    psi=soliton(.55,-9,1) if kind=="single" else soliton(.55,-9,1)+soliton(.8,9,-1,phase0)
    potential=V0*np.exp(-(X/2.0)**2)
    next_id=1; active={}; previous=[]; history=[]; events=[]
    initial_mass=float(np.sum(np.abs(psi)**2)*DX)
    for step in range(round(T/DT)+1):
        if step%SAMPLE==0:
            t=step*DT
            obs=detect(psi)
            # Hungarian assignment with predicted position, mass and width continuity.
            tids=list(active); assigned={}; unmatched=set(range(len(obs)))
            if tids and obs:
                cost=np.full((len(tids),len(obs)),1e6)
                for a,tid in enumerate(tids):
                    old=active[tid]
                    predicted=old["centroid"]+old["velocity"]*(t-old["t"])
                    for b,o in enumerate(obs):
                        distance=abs(o["centroid"]-predicted)
                        mass_change=abs(np.log((o["mass"]+1e-9)/(old["mass"]+1e-9)))
                        width_change=abs(o["width_rms"]-old["width_rms"])
                        if distance<7.0:
                            cost[a,b]=distance/3+0.35*mass_change+0.25*width_change
                ri,ci=linear_sum_assignment(cost)
                for a,b in zip(ri,ci):
                    if cost[a,b]<3.0:
                        assigned[b]=tids[a]; unmatched.discard(b)
            for b in sorted(unmatched):
                assigned[b]=next_id
                events.append(dict(t=t,event="birth_candidate",track_id=next_id,
                    other_id="",detail="new mass-qualified peak; not proof of physical birth"))
                next_id+=1
            current=[]; new_active={}
            for b,o in enumerate(obs):
                tid=assigned[b]; old=active.get(tid)
                velocity=0.0 if old is None else (o["centroid"]-old["centroid"])/(t-old["t"])
                history.append(dict(V0=V0,kind=kind,initial_phase=phase0,t=t,
                    track_id=tid,**o,velocity=velocity,total_mass=float(np.sum(np.abs(psi)**2)*DX)))
                current.append(dict(track_id=tid,centroid=o["centroid"]))
                new_active[tid]={**o,"t":t,"velocity":velocity}
            for tid in set(tids)-set(assigned.values()):
                events.append(dict(t=t,event="track_gap",track_id=tid,other_id="",
                    detail="unmatched in this frame; identity not declared destroyed"))
            # Pair relation transitions: approach and separation.
            oldmap={q["track_id"]:q for q in previous}
            for i in range(len(current)):
                for j in range(i+1,len(current)):
                    a,b=current[i],current[j]
                    if a["track_id"] in oldmap and b["track_id"] in oldmap:
                        d0=abs(oldmap[a["track_id"]]["centroid"]-oldmap[b["track_id"]]["centroid"])
                        d1=abs(a["centroid"]-b["centroid"])
                        if d0>4 and d1<=4:
                            events.append(dict(t=t,event="close_approach",track_id=a["track_id"],
                                other_id=b["track_id"],detail=f"separation={d1:.5f}"))
                        if d0<=4 and d1>4:
                            events.append(dict(t=t,event="separation",track_id=a["track_id"],
                                other_id=b["track_id"],detail=f"separation={d1:.5f}"))
            previous=current; active=new_active
        if step==round(T/DT): break
        psi=np.fft.ifft(np.fft.fft(psi)*KIN)
        psi*=np.exp(-1j*(potential-np.abs(psi)**2)*DT)
        psi=np.fft.ifft(np.fft.fft(psi)*KIN)
    final_mass=float(np.sum(np.abs(psi)**2)*DX)
    return pd.DataFrame(history),pd.DataFrame(events),100*(final_mass-initial_mass)/initial_mass

def main():
    histories=[]; event_frames=[]; summaries=[]
    for V0 in (.2,.8):
        for kind,phase in (("single",0.0),("pair",0.0),("pair",np.pi)):
            h,e,drift=run_case(V0,kind,phase)
            histories.append(h); event_frames.append(e)
            summaries.append(dict(V0=V0,kind=kind,phase=phase,
                frames=int(h.t.nunique()),history_rows=len(h),
                distinct_track_ids=int(h.track_id.nunique()),
                max_tracks_in_frame=int(h.groupby("t").track_id.nunique().max()),
                min_tracks_in_frame=int(h.groupby("t").track_id.nunique().min()),
                mass_drift_pct=drift))
    H=pd.concat(histories,ignore_index=True)
    E=pd.concat(event_frames,ignore_index=True)
    H.to_csv("omega_field_v09_identity_history.csv",index=False)
    E.to_csv("omega_field_v09_relation_events.csv",index=False)
    pd.DataFrame(summaries).to_csv("omega_field_v09_summary.csv",index=False)
    print(pd.DataFrame(summaries).to_string(index=False))
    print("Events:",E.event.value_counts().to_dict())
if __name__=="__main__": main()
