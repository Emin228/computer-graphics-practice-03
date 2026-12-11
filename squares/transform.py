import numpy as np
from math import cos,sin

def translate(dx,dy):
    return np.array([[1,0,0],[0,1,0],[dx,dy,1]],dtype=float)

def scale(sx,sy):
    return np.diag([sx,sy,1.0])

def rotate(angle):
    c,s=cos(angle),sin(angle)
    return np.array([[c,s,0],[-s,c,0],[0,0,1]],dtype=float)

def around_center(cx,cy,sx,sy,angle):
    return translate(-cx,-cy) @ scale(sx,sy) @ rotate(angle) @ translate(cx,cy)

def slope(segment):
    dx,dy=segment[1]-segment[0]
    return float(dy/dx) if dx else float("inf")
