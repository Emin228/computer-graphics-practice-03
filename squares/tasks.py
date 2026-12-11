import numpy as np
from math import pi
from .transform import rotate,scale,around_center,slope

T1=np.array([[1,3],[4,1]],dtype=float)
T2=np.array([[1,2],[3,1]],dtype=float)
T6=np.array([[1,2],[1,-3]],dtype=float)
T7=np.array([[0,1],[-1,0]],dtype=float)
T8=np.array([[0,1],[1,0]],dtype=float)
T9=np.diag([2,2])
BLUE=(30,105,190)
RED=(220,65,65)
GREEN=(20,145,90)

def data(task, coords=None):
    if task==1:
        L=np.array([coords or [2,3]],dtype=float); T=T1
    elif task==3:
        L=np.array(coords or [1,2,4,3],dtype=float).reshape(2,2); T=T1
    elif task==4:
        L=np.array([[0,100],[200,300]],dtype=float); T=T2
    elif task==5:
        L=np.array([[50,100],[250,200],[50,200],[250,300]],dtype=float); T=T2
    elif task==6:
        L=np.array([[-1/2,3/2],[3,-2],[-1,-1],[3,5/3]],dtype=float); T=T6
    elif task==7:
        L=np.array([[3,-1],[4,1],[2,1]],dtype=float); T=T7
    elif task==8:
        L=np.array([[8,1],[7,3],[6,2]],dtype=float); T=T8
    elif task==9:
        L=np.array([[5,1],[5,2],[3,2]],dtype=float); T=T9
    else:
        raise ValueError("No matrix task")
    factor=100 if task in (6,7,8,9) else 1
    original=L.copy()*factor
    return L,original,original@T

def square_sequence(homogeneous=False):
    if homogeneous:
        L=np.array([[2,.5,1],[8,.5,1],[8,6.5,1],[2,6.5,1]],dtype=float)
        center=L[:,:2].mean(axis=0)
        T=around_center(*center,.95,.95,pi/64); count=50
    else:
        L=np.array([[2,-2],[-2,-2],[-2,2],[2,2]],dtype=float)*100
        T=(scale(.9,.9)@rotate(pi/32))[:2,:2]; count=20
    result=[L.copy()]
    for _ in range(count):
        result.append(result[-1]@T)
    return result

def limacon(a=100,b=100):
    theta=np.linspace(0,2*pi,1001)
    r=b+2*a*np.cos(theta)
    return np.column_stack((r*np.cos(theta),r*np.sin(theta)))

def describe(task,coords=None):
    L,A,B=data(task,coords)
    fmt=lambda x: np.array2string(x,precision=3,suppress_small=True)
    lines=["L = "+fmt(L).replace("\n"," "), "Result = "+fmt(B).replace("\n"," ")]
    if task==4:
        lines.append(f"Midpoints: {A.mean(axis=0)} -> {B.mean(axis=0)}")
    if task==5:
        lines.append(f"Slopes: {slope(A[:2]):.3f}, {slope(A[2:]):.3f} -> {slope(B[:2]):.3f}, {slope(B[2:]):.3f}")
    return lines

def render(d,task,coords=None,homogeneous=False,step=None):
    d.screen.fill((248,250,253))
    d.color=(30,45,60)
    title={1:"Point transformation",2:"Graphics primitives",3:"Segment transformation",
           4:"Segment midpoints",5:"Parallel segments and slopes",6:"Intersecting segments",
           7:"Rotation by 90 degrees",8:"Reflection across y = x",9:"Scaling by 2",
           10:"Pascal limacon",11:"Combined square transformations"}[task]
    d.screen.blit(d.font.render(f"Task {task}: {title}",True,d.color),(20,12))
    if task==2:
        import pygame
        pygame.draw.circle(d.screen,BLUE,(270,300),95,4)
        pygame.draw.line(d.screen,RED,(450,220),(780,400),5)
        pygame.draw.line(d.screen,GREEN,(450,400),(780,220),5)
        d.screen.blit(d.font.render("Pygame: circle, lines and text",True,(115,40,160)),(270,480))
        return
    if task==10:
        P=limacon()
        lo,hi=d.fit(P)
        d.draw_axes(*[lo[0],hi[0],lo[1],hi[1]])
        import pygame
        pygame.draw.lines(d.screen,BLUE,False,[d.pixel(p) for p in P],3)
        d.screen.blit(d.font.render("r = 100 + 200 cos(theta)",True,d.color),(20,45))
        return
    if task==11:
        seq=square_sequence(homogeneous)
        visible=len(seq)-1 if step is None else min(step,len(seq)-1)
        allp=np.vstack([x[:,:2] for x in seq])
        lo,hi=d.fit(allp)
        d.draw_axes(lo[0],hi[0],lo[1],hi[1])
        for i,P in enumerate(seq[:visible+1]):
            d.color=(30+int(170*i/(len(seq)-1)),95,190-int(100*i/(len(seq)-1)))
            d.draw_polygon(P[:,:2],2)
        d.screen.blit(d.font.render(f"{'Homogeneous: 50 steps, 0.95, pi/64' if homogeneous else '20 steps, 0.9, pi/32'} | step {visible}",True,(30,45,60)),(20,45))
        return
    L,A,B=data(task,coords)
    lo,hi=d.fit(np.vstack((A,B)))
    d.draw_axes(lo[0],hi[0],lo[1],hi[1])
    for P,color in ((A,BLUE),(B,RED)):
        d.color=color
        if task==1:
            d.draw_point(P[0])
        elif task in (3,4,5,6):
            for i in range(0,len(P),2):
                d.draw_line(*P[i],*P[i+1],3)
                d.draw_point(P[i],4); d.draw_point(P[i+1],4)
        else:
            d.draw_polygon(P,3)
        if task==4: d.draw_point(P.mean(axis=0),7)
    if task==4:
        d.color=GREEN
        d.draw_line(*A.mean(axis=0),*B.mean(axis=0),2)
    for i,line in enumerate(describe(task,coords)):
        d.screen.blit(d.font.render(line,True,(30,45,60)),(20,40+22*i))
    d.screen.blit(d.font.render("Blue: original   Red: transformed",True,(30,45,60)),(20,594))
