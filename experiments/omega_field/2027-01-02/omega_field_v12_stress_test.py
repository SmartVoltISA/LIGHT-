"""Ω-FIELD v1.2 stress harness. Run: python omega_field_v12_stress_test.py"""
import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
GATE, MAX_GAP, MAX_COST, AMBIGUITY_MARGIN = 1.7, 3, 4.5, .18
SEEDS = range(40)
def simulate(seed, mode, frames=60):
    rng=np.random.default_rng(seed); rows=[]
    for f in range(frames):
        if mode=="noisy_crossing": specs=[("A",-3+.10*f,1.,.8),("B",3-.10*f,1.05,.82)]
        elif mode=="variable_mass": specs=[("A",-2+.035*f,1+.35*np.sin(f/7),.8+.12*np.sin(f/9)),("B",2-.035*f,1.1+.30*np.cos(f/8),.9+.10*np.cos(f/11))]
        elif mode=="near_symmetric": specs=[("A",-1.5+.05*f,1.,.8),("B",1.5-.05*f,1.,.8)]
        else: raise ValueError(mode)
        for entity,x,mass,width in specs:
            miss={"noisy_crossing":.08,"variable_mass":.06,"near_symmetric":.03}[mode]
            if rng.random()<miss: continue
            noise=.22 if mode=="near_symmetric" else .13
            rows.append(dict(frame=f,truth_id=entity,x=x+rng.normal(0,noise),mass=max(.1,mass*np.exp(rng.normal(0,.12))),width=max(.1,width+rng.normal(0,.06))))
        if mode in ("noisy_crossing","variable_mass") and rng.random()<.25:
            rows.append(dict(frame=f,truth_id="FALSE",x=rng.uniform(-3,3),mass=rng.uniform(.12,.4),width=rng.uniform(.2,.5)))
    return rows
def track(rows):
    by={}
    for row in rows: by.setdefault(row["frame"],[]).append(row)
    active={}; dormant={}; next_id=1; records=[]
    for frame in range(max(by)+1):
        obs=by.get(frame,[]); pool={**dormant,**active}; tids=list(pool)
        cost=np.full((len(tids),len(obs)),1e6)
        for i,tid in enumerate(tids):
            old=pool[tid]; dt=frame-old["frame"]; pred=old["x"]+old["v"]*dt
            for j,o in enumerate(obs):
                d=abs(o["x"]-pred)
                if dt<=MAX_GAP and d<=GATE:
                    cost[i,j]=d/.5+.25*abs(np.log(o["mass"]/old["mass"]))+.2*abs(o["width"]-old["width"])
        matches={}
        if tids and obs:
            ri,ci=linear_sum_assignment(cost)
            for i,j in zip(ri,ci):
                if cost[i,j]>=MAX_COST: continue
                col=np.sort(cost[:,j][cost[:,j]<1e5]); row=np.sort(cost[i,:][cost[i,:]<1e5])
                ambiguous=((len(col)>1 and col[1]-col[0]<AMBIGUITY_MARGIN) or (len(row)>1 and row[1]-row[0]<AMBIGUITY_MARGIN))
                if not ambiguous: matches[j]=tids[i]
        new_dormant={tid:old for tid,old in pool.items() if tid not in matches.values() and frame-old["frame"]<=MAX_GAP}
        new_active={}
        for j,o in enumerate(obs):
            if j in matches:
                tid=matches[j]; old=pool[tid]; dt=max(1,frame-old["frame"]); velocity=(o["x"]-old["x"])/dt
                feasible=np.sort(cost[tids.index(tid)][cost[tids.index(tid)]<1e5]); margin=feasible[1]-feasible[0] if len(feasible)>1 else 1.
                confidence=float(np.clip(.55+.12*margin,.05,.95)); status="matched" if dt==1 else "reidentified"
            else:
                tid=next_id; next_id+=1; velocity=0.; confidence=.35; status="new_or_ambiguous"
            records.append(dict(frame=frame,truth_id=o["truth_id"],track_id=tid,confidence=confidence,status=status))
            new_active[tid]=dict(x=o["x"],v=velocity,mass=o["mass"],width=o["width"],frame=frame)
        active,dormant=new_active,new_dormant
    return pd.DataFrame(records)
def score(df):
    truth=df[df.truth_id!="FALSE"]; switches=frags=0
    for _,g in truth.groupby("truth_id"):
        ids=g.sort_values("frame").track_id.to_numpy(); switches+=int(np.sum(ids[1:]!=ids[:-1])); frags+=max(0,len(set(ids))-1)
    return switches,frags,int(df[df.truth_id=="FALSE"].track_id.nunique()),int(df.track_id.nunique())
def main():
    output=[]
    for mode in ("noisy_crossing","variable_mass","near_symmetric"):
        m=np.array([score(track(simulate(seed,mode))) for seed in SEEDS])
        output.append(dict(scenario=mode,runs=len(SEEDS),mean_identity_switches=m[:,0].mean(),mean_fragmentations=m[:,1].mean(),mean_false_detection_track_ids=m[:,2].mean(),mean_total_track_ids=m[:,3].mean()))
    result=pd.DataFrame(output); result.to_csv("omega_field_v12_stress_summary.csv",index=False)
    print(result.round(2).to_string(index=False))
if __name__=="__main__": main()
