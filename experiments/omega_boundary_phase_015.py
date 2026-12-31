#!/usr/bin/env python3
"""Ω-BOUNDARY-PHASE-015: periodic marching-squares contour metric validation.
Tests geometric perimeter recovery on analytic periodic circles and ellipses.
No material PDE is solved in this experiment.
"""
import json, math
import numpy as np
L=32.0
GRIDS=(64,128,256,512)
ANGLES_DEG=(0,15,30,45,60,75,90)

def marching_squares_length(field,dx,level=0.0):
    n,m=field.shape
    total=0.0
    segment_count=0
    edge_defs=((0,1,(0.,0.),(1.,0.)),(1,2,(1.,0.),(1.,1.)),
               (2,3,(1.,1.),(0.,1.)),(3,0,(0.,1.),(0.,0.)))
    for i in range(n):
        ip=(i+1)%n
        for j in range(m):
            jp=(j+1)%m
            v=[field[i,j]-level,field[ip,j]-level,
               field[ip,jp]-level,field[i,jp]-level]
            points=[]
            for a,b,p0,p1 in edge_defs:
                if (v[a]<0<=v[b]) or (v[b]<0<=v[a]):
                    t=v[a]/(v[a]-v[b])
                    points.append((p0[0]+t*(p1[0]-p0[0]),
                                   p0[1]+t*(p1[1]-p0[1])))
            if len(points)==2:
                total+=math.dist(points[0],points[1])*dx
                segment_count+=1
            elif len(points)==4:
                center_value=sum(v)/4.0
                pairs=((0,1),(2,3)) if center_value>=0 else ((0,3),(1,2))
                for a,b in pairs:
                    total+=math.dist(points[a],points[b])*dx
                    segment_count+=1
    return total,segment_count

def periodic_delta(x,center,length):
    return (x-center+length/2)%length-length/2

def circle_field(n,radius,center):
    dx=L/n
    x=(np.arange(n)+.5)*dx
    X,Y=np.meshgrid(x,x,indexing="ij")
    xx,yy=periodic_delta(X,center[0],L),periodic_delta(Y,center[1],L)
    return radius-np.sqrt(xx*xx+yy*yy)

def ellipse_field(n,a,b,angle,center):
    dx=L/n
    x=(np.arange(n)+.5)*dx
    X,Y=np.meshgrid(x,x,indexing="ij")
    xx,yy=periodic_delta(X,center[0],L),periodic_delta(Y,center[1],L)
    c,s=math.cos(angle),math.sin(angle)
    xr,yr=c*xx+s*yy,-s*xx+c*yy
    return 1-(xr/a)**2-(yr/b)**2

def ellipse_perimeter_ramanujan(a,b):
    h=((a-b)/(a+b))**2
    return math.pi*(a+b)*(1+3*h/(10+math.sqrt(4-3*h)))

def main():
    r,a,b=5.0,5.0,3.0
    pc=2*math.pi*r
    pe=ellipse_perimeter_ramanujan(a,b)
    out={"experiment":"Ω-BOUNDARY-PHASE-015","date":"2027-01-01",
      "method":"periodic marching-squares local segment sum","domain_length":L,
      "grids":list(GRIDS),
      "circle":{"radius":r,"analytic_perimeter":pc,"tests":[]},
      "ellipse":{"a":a,"b":b,"reference_perimeter_ramanujan":pe,
                 "angles_degrees":list(ANGLES_DEG),"tests":[]},
      "periodic_seam_test":{"center":[0.2,16.0],"tests":[]},
      "limitations":[
       "Analytic geometry validation only; no Allen-Cahn or Cahn-Hilliard PDE is solved.",
       "Marching-squares segments are local linear interpolants, not exact curved contours.",
       "Four-edge saddle cells use a bilinear-center ambiguity rule; topology near exact saddles is convention-dependent.",
       "Tests cover smooth isolated shapes on a periodic square, not noisy or near-percolating phase fields."]}
    for n in GRIDS:
        dx=L/n
        p,s=marching_squares_length(circle_field(n,r,(16.,16.)),dx)
        out["circle"]["tests"].append({"N":n,"measured_perimeter":p,"segments":s,"relative_error":(p-pc)/pc})
        for deg in ANGLES_DEG:
            p,_=marching_squares_length(ellipse_field(n,a,b,math.radians(deg),(16.,16.)),dx)
            out["ellipse"]["tests"].append({"N":n,"angle_degrees":deg,"measured_perimeter":p,"relative_error":(p-pe)/pe})
        p,s=marching_squares_length(circle_field(n,r,(0.2,16.)),dx)
        out["periodic_seam_test"]["tests"].append({"N":n,"measured_perimeter":p,"segments":s,"relative_error":(p-pc)/pc})
    out["circle"]["max_abs_relative_error"]=max(abs(x["relative_error"]) for x in out["circle"]["tests"])
    out["periodic_seam_test"]["max_abs_relative_error"]=max(abs(x["relative_error"]) for x in out["periodic_seam_test"]["tests"])
    out["ellipse"]["max_abs_relative_error_by_grid"]={str(n):max(abs(x["relative_error"]) for x in out["ellipse"]["tests"] if x["N"]==n) for n in GRIDS}
    print(json.dumps(out,ensure_ascii=False,indent=2))

if __name__=="__main__":
    main()
