import numpy as np
import pandas as pd
from scipy.optimize import linear_sum_assignment
SEEDS=range(40); BEAM=8; GATE=1.8; MAX_GAP=4
def simulate(seed, mode, frames=60):
    rng=np.random.default_rng(seed); out=[]
    for f in range(frames):
        if mode=="noisy_crossing": specs=[("A",-3+.10*f,1.,.8),("B",3-.10*f,1.05,.82)]; miss,noise,fp=.08,.13,.25
        elif mode=="variable_mass": specs=[("A",-2+.035*f,1+.35*np.sin(f/7),.8+.12*np.sin(f/9)),("B",2-.035*f,1.1+.30*np.cos(f/8),.9+.10*np.cos(f/11))]; miss,noise,fp=.06,.13,.25
        elif mode=="near_symmetric": specs=[("A",-1.5+.05*f,1.,.8),("B",1.5-.05*f,1.,.8)]; miss,noise,fp=.03,.22,0.
        else: raise ValueError(mode)
        for e,x,m,w in specs:
            if rng.random()>=miss: out.append(dict(frame=f,truth=e,x=x+rng.normal(0,noise),mass=max(.1,m*np.exp(rng.normal(0,.12))),width=max(.1,w+rng.normal(0,.06))))
        if rng.random()<fp: out.append(dict(frame=f,truth="FALSE",x=rng.uniform(-3,3),mass=rng.uniform(.12,.4),width=rng.uniform(.2,.5)))
    return out
def solve_frame(tracks,obs,frame):
    n,m=len(tracks),len(obs)
    if not n or not m: return [(0.,{})]
    cost=np.full((n,m),1e4)
    for i,t in enumerate(tracks):
        dt=frame-t["frame"]; pred=t["x"]+t["v"]*dt
        for j,o in enumerate(obs):
            d=abs(o["x"]-pred)
            if dt<=MAX_GAP and d<=GATE: cost[i,j]=(d/.35)**2+.35*abs(np.log(o["mass"]/t["mass"]))+.25*abs(o["width"]-t["width"])
    aug=np.full((n+m,n+m),2.5); aug[:n,:m]=cost; aug[n:,:m]=2.; aug[:n,m:]=2.; aug[n:,m:]=0.
    candidates=[]
    def add(mat):
        rr,cc=linear_sum_assignment(mat); pairs={j:i for i,j in zip(rr,cc) if i<n and j<m and mat[i,j]<1e3}; candidates.append((float(mat[rr,cc].sum()),pairs))
    add(aug)
    for j,i in list(candidates[0][1].items()):
        alt=aug.copy(); alt[i,j]=1e4; add(alt)
    unique={tuple(sorted(p.items())):(c,p) for c,p in candidates}
    return sorted(unique.values(),key=lambda z:z[0])[:BEAM]
def track(rows):
    by={}
    for o in rows: by.setdefault(o["frame"],[]).append(o)
    beam=[(0.,{},1,[])]
    for f in range(max(by)+1):
        obs=by.get(f,[]); expanded=[]
        for total,state,nxt,history in beam:
            tids=list(state); ts=[state[k] for k in tids]
            for local,pairs in solve_frame(ts,obs,f):
                ns={}; nh=history.copy(); nn=nxt
                for j,o in enumerate(obs):
                    if j in pairs:
                        tid=tids[pairs[j]]; old=state[tid]; dt=max(1,f-old["frame"]); v=(o["x"]-old["x"])/dt
                        ns[tid]=dict(x=o["x"],v=v,mass=o["mass"],width=o["width"],frame=f)
                        rec=dict(frame=f,truth=o["truth"],track_id=tid,obs_id=f"{f}:{j}",status="linked")
                    else:
                        tid=nn; nn+=1; ns[tid]=dict(x=o["x"],v=0.,mass=o["mass"],width=o["width"],frame=f)
                        rec=dict(frame=f,truth=o["truth"],track_id=tid,obs_id=f"{f}:{j}",status="new_candidate")
                    nh.append(rec)
                for tid,old in state.items():
                    if tid not in ns and f-old["frame"]<=MAX_GAP: ns[tid]=old
                expanded.append((total+local,ns,nn,nh))
        expanded.sort(key=lambda z:z[0]); seen=set(); beam=[]
        for item in expanded:
            _,st,_,hist=item; current=hist[-len(obs):] if obs else []
            sig=(tuple(sorted((k,round(v["x"],2),v["frame"]) for k,v in st.items())),tuple((x["obs_id"],x["track_id"]) for x in current))
            if sig not in seen:
                seen.add(sig); beam.append(item)
            if len(beam)>=BEAM: break
    best=beam[0][3]; unresolved=set()
    for alt in beam[1:]:
        mapping={x["obs_id"]:x["track_id"] for x in alt[3]}
        for x in best:
            if x["obs_id"] in mapping and mapping[x["obs_id"]]!=x["track_id"]: unresolved.add(x["obs_id"])
    for x in best: x["identity_status"]="UNRESOLVED" if x["obs_id"] in unresolved else "HYPOTHESIS_ONLY"
    return pd.DataFrame(best),len(beam)
def metrics(df):
    g=df[df.truth!="FALSE"]; sw=fr=0
    for _,x in g.groupby("truth"):
        ids=x.sort_values("frame").track_id.to_numpy(); sw+=int(np.sum(ids[1:]!=ids[:-1])); fr+=max(0,len(set(ids))-1)
    return sw,fr,int(df[df.truth=="FALSE"].track_id.nunique()),int((df.identity_status=="UNRESOLVED").sum()),len(set(df.track_id))
def main():
    for mode in ("noisy_crossing","variable_mass","near_symmetric"):
        a=np.array([metrics(track(simulate(s,mode))[0]) for s in SEEDS]); print(mode,np.round(a.mean(0),2),"beam",BEAM)
if __name__=="__main__": main()
