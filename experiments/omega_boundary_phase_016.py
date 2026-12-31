#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-016: remeasure Ω-013 trajectories with periodic marching squares.
Requires NumPy. Reproduces saved Ω-013 2-D periodic Allen–Cahn/Cahn–Hilliard
trajectories, then measures contour length at three order-parameter thresholds.
Dimensionless model; not calibrated material physics.
"""
import json, math
import numpy as np
N, BOX, DT, STEPS = 64, 64.0, 0.002, 5000
DX=BOX/N
SEEDS=range(5)
SAMPLE_STEPS=[0,100,250,500,1000,2000,3500,5000]
THRESHOLDS=(-0.02,0.0,0.02)
D,R,MOBILITY,KAPPA,A=1.0,1.0,1.0,1.0,1.0
k=2*np.pi*np.fft.fftfreq(N,d=DX); kx,ky=np.meshgrid(k,k,indexing="ij"); k2=kx*kx+ky*ky
def marching_squares_length(field,level):
    total=0.0; segments=0; saddles=0
    defs=((0,1,(0.,0.),(1.,0.)),(1,2,(1.,0.),(1.,1.)),(2,3,(1.,1.),(0.,1.)),(3,0,(0.,1.),(0.,0.)))
    for i in range(N):
        ip=(i+1)%N
        for j in range(N):
            jp=(j+1)%N
            v=[field[i,j]-level,field[ip,j]-level,field[ip,jp]-level,field[i,jp]-level]
            pts=[]
            for a,b,p0,p1 in defs:
                if (v[a]<0<=v[b]) or (v[b]<0<=v[a]):
                    t=v[a]/(v[a]-v[b]); pts.append((p0[0]+t*(p1[0]-p0[0]),p0[1]+t*(p1[1]-p0[1])))
            if len(pts)==2:
                total+=math.dist(pts[0],pts[1])*DX; segments+=1
            elif len(pts)==4:
                saddles+=1; pairs=((0,1),(2,3)) if sum(v)/4>=0 else ((0,3),(1,2))
                for a,b in pairs: total+=math.dist(pts[a],pts[b])*DX; segments+=1
    return total,segments,saddles
def edge_count(u,level):
    p=u>=level
    return int(np.count_nonzero(p!=np.roll(p,1,0))+np.count_nonzero(p!=np.roll(p,1,1)))
def evolve(model,seed):
    rng=np.random.default_rng(20261231+seed); u=.08*rng.normal(size=(N,N)); u-=u.mean(); samples=[]
    for step in range(STEPS+1):
        if step in SAMPLE_STEPS:
            rec={"time":step*DT,"thresholds":{}}
            for level in THRESHOLDS:
                length,segments,saddles=marching_squares_length(u,level); edges=edge_count(u,level)
                rec["thresholds"][f"{level:+.2f}"]={"marching_squares_length":length,"segments":segments,"saddle_cells":saddles,"edge_count":edges,"edge_length_proxy":edges*DX}
            samples.append(rec)
        if step==STEPS: break
        uh=np.fft.fft2(u)
        if model=="allen_cahn":
            linear=-D*k2+R; u=np.fft.ifft2((uh-DT*np.fft.fft2(u**3))/(1-DT*linear)).real
        else:
            linear=-MOBILITY*KAPPA*k2**2+MOBILITY*A*k2
            u=np.fft.ifft2((uh-DT*MOBILITY*k2*np.fft.fft2(u**3))/(1-DT*linear)).real
    return {"seed":seed,"samples":samples}
def main():
    runs={m:[evolve(m,s) for s in SEEDS] for m in ("allen_cahn","cahn_hilliard")}
    summary={}
    for model,group in runs.items():
        summary[model]=[]
        for j,step in enumerate(SAMPLE_STEPS):
            row={"time":step*DT}
            for level in THRESHOLDS:
                key=f"{level:+.2f}"; vals=[r["samples"][j]["thresholds"][key] for r in group]
                row[key]={metric:float(np.median([v[metric] for v in vals])) for metric in ("marching_squares_length","edge_length_proxy","saddle_cells","segments")}
            summary[model].append(row)
    print(json.dumps({"experiment":"Ω-BOUNDARY-PHASE-016","date":"2027-01-01","reanalysis_of":"Ω-BOUNDARY-PHASE-013 saved script specification","grid":{"N":N,"box_length":BOX,"dx":DX,"periodic":True},"integration":{"dt":DT,"steps":STEPS,"final_time":DT*STEPS,"method":"Fourier semi-implicit; nonlinear term explicit"},"seeds":list(SEEDS),"thresholds":list(THRESHOLDS),"equations":{"allen_cahn":"du/dt = D*lap(u) + R*u - u^3","cahn_hilliard":"du/dt = M*lap(-kappa*lap(u) - A*u + u^3)"},"parameters":{"D":D,"R":R,"M":MOBILITY,"kappa":KAPPA,"A":A,"initial_noise_sd":0.08},"summary":summary,"runs":runs,"metrics":{"marching_squares":"periodic local linear contour segment sum","edge_proxy":"periodic sign-changing nearest-neighbour edges times dx","saddle_rule":"four-crossing cells paired by bilinear centre-value sign"},"limitations":["Reuses Ω-013 model specification; reanalysis, not an independent PDE experiment.","Five seeds are exploratory only.","No grid refinement is performed here.","Contour segments are summed locally; connected components and loop counts are not reconstructed.","Saddle-cell topology depends on the centre-value ambiguity rule.","Threshold values are dimensionless and not physically calibrated."]},ensure_ascii=False,indent=2))
if __name__=="__main__": main()
