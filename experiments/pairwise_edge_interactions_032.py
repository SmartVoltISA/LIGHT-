"""OMEGA-LIGHT-032: pairwise edge-interaction screen.
Run from repository root: python experiments/pairwise_edge_interactions_032.py
Requires numpy, scipy, pandas; imports the model/generators from experiment 031.
"""
import json
import numpy as np
import pandas as pd
from scipy.stats import spearmanr
from temporal_edge_influence_031 import BASE, adj, initial, init_new, metric, rk4

def damage(p, C, gamma, edges, window=(0,30), horizon=200):
    A0=adj(BASE); A1=A0.copy()
    for u,v in edges: A1[u,v]=A1[v,u]=0.0
    z=p.copy(); ref=p.copy()
    for k in range(1,horizon+1):
        A=A1 if window[0] < k <= window[1] else A0
        z=rk4(z,A,C,gamma); ref=rk4(ref,A0,C,gamma)
    return float(1-metric(ref,z))

def build_cases():
    train=[]
    for t in range(4):
        for C in (.7,1.4):
            p=initial(61000+100*t+int(C*10),t); train.append((p,C,.25))
    all_test=[]
    for t in range(4):
        for g in (.15,.35):
            for C in (.5,1.8):
                for s in range(3):
                    p=init_new(72000+1000*t+int(g*100)+int(C*10)+s,t)
                    all_test.append((p,C,g))
    idx=np.linspace(0,len(all_test)-1,12,dtype=int)
    return train,[all_test[i] for i in idx],idx.tolist()

def run():
    train,test,heldout_indices=build_cases()
    ids=np.linspace(0,len(BASE)-1,24,dtype=int)
    edges24=[BASE[i] for i in ids]
    edges=[edges24[i] for i in np.linspace(0,len(edges24)-1,12,dtype=int)]
    def screen(cases,split):
        rows=[]
        for ci,(p,C,g) in enumerate(cases):
            singles={e:damage(p,C,g,[e]) for e in edges}
            for e,d in singles.items():
                rows.append(dict(split=split,case=ci,kind="single",e1=str(e),e2="",damage=d,additive=d,interaction=0.))
            for i in range(len(edges)):
                for j in range(i+1,len(edges)):
                    e1,e2=edges[i],edges[j]
                    d=damage(p,C,g,[e1,e2]); add=singles[e1]+singles[e2]
                    rows.append(dict(split=split,case=ci,kind="pair",e1=str(e1),e2=str(e2),damage=d,additive=add,interaction=d-add))
        return pd.DataFrame(rows)
    tr=screen(train,"train"); te=screen(test,"heldout")
    def summarize(df):
        return df[df.kind=="pair"].groupby(["e1","e2"]).agg(
            pair_damage=("damage","mean"), additive=("additive","mean"),
            interaction=("interaction","mean"), interaction_sd=("interaction","std"),
            positive_fraction=("interaction",lambda x:float((x>0).mean()))
        ).reset_index()
    a=summarize(tr); b=summarize(te)
    m=a.merge(b,on=["e1","e2"],suffixes=("_train","_heldout"))
    r1=spearmanr(m.interaction_train,m.interaction_heldout)
    r2=spearmanr(m.pair_damage_train,m.pair_damage_heldout)
    return {
      "experiment":"OMEGA-LIGHT-PAIRWISE-EDGE-INTERACTIONS-032",
      "model":"2D periodic DNLS 8x8, 64 nodes, 128 edges; RK4 dt=.01",
      "protocol":{"probe_edges":[list(e) for e in edges],"training_cases":len(train),
        "heldout_cases":len(test),"heldout_indices":heldout_indices,
        "intervention":"Remove one edge or pair during steps 1-30, restore, evolve to step 200.",
        "damage_metric":"1 - 0.5*(absolute intensity-pattern Pearson correlation + global-phase-invariant complex-state overlap)",
        "interaction":"pair damage minus sum of corresponding single-edge damages; positive is super-additive, negative is sub-additive."},
      "summary":{"pairs_tested":len(b),"train_heldout_spearman_interaction_rank":float(r1.statistic),
        "train_heldout_spearman_interaction_p":float(r1.pvalue),
        "train_heldout_spearman_pair_damage_rank":float(r2.statistic),
        "train_heldout_spearman_pair_damage_p":float(r2.pvalue),
        "mean_heldout_interaction":float(b.interaction.mean()),
        "median_heldout_interaction":float(b.interaction.median()),
        "positive_mean_interaction_pairs":int((b.interaction>0).sum()),
        "negative_mean_interaction_pairs":int((b.interaction<0).sum())},
      "heldout_top_positive":b.sort_values("interaction",ascending=False).head(8).to_dict("records"),
      "heldout_top_negative":b.sort_values("interaction").head(8).to_dict("records"),
      "train_heldout_pair_table":m.to_dict("records"),
      "limits":"Exploratory screen: 12 edges/66 pairs, 8 training and 12 held-out cases (evenly spaced from 48). Interaction depends on metric, intervention window and endpoint; sub-additivity may reflect metric saturation or dynamical overlap. Not a universal law."
    }

if __name__=="__main__":
    print(json.dumps(run(),indent=2))
