from dataclasses import dataclass
import pygame
import pygame.gfxdraw
import numpy as np

@dataclass
class Origin:
    x: float
    y: float

@dataclass
class Unit:
    pixels: float = 1.0

@dataclass
class ReferenceFrame:
    origin: Origin
    unit: Unit

def get_x(rf: ReferenceFrame, x: float) -> int:
    return round(rf.origin.x + x * rf.unit.pixels)

def get_y(rf: ReferenceFrame, y: float) -> int:
    return round(rf.origin.y - y * rf.unit.pixels)

def get_length(unit: Unit, dl: float) -> int:
    return round(abs(dl) * unit.pixels)

class Drawer:
    def __init__(self, res_x: int, res_y: int, color_depth: int, rf: ReferenceFrame):
        self.res_x, self.res_y = res_x, res_y
        self.color_depth, self.rf = color_depth, rf
        self.__color = (30, 45, 60)

    def initialize(self, caption: str):
        pygame.init()
        self.screen = pygame.display.set_mode((self.res_x, self.res_y), depth=self.color_depth)
        pygame.display.set_caption(caption)
        self.font = pygame.font.SysFont("arial", 18)

    @property
    def color(self):
        return self.__color

    @color.setter
    def color(self, color: tuple):
        self.__color = color

    def pixel(self, p):
        return get_x(self.rf,p[0]), get_y(self.rf,p[1])

    def draw_text(self, x, y, text):
        self.screen.blit(self.font.render(str(text), True, self.color), self.pixel((x,y)))

    def draw_line(self, x1,y1,x2,y2,width=2):
        pygame.draw.line(self.screen,self.color,self.pixel((x1,y1)),self.pixel((x2,y2)),width)

    def draw_polygon(self, points, width=2):
        pygame.draw.polygon(self.screen,self.color,[self.pixel(p) for p in points],width)

    def draw_point(self, p, radius=5):
        x,y=self.pixel(p)
        pygame.gfxdraw.filled_circle(self.screen,x,y,radius,self.color)
        pygame.gfxdraw.aacircle(self.screen,x,y,radius,self.color)

    def draw_axes(self,x_min,x_max,y_min,y_max):
        old=self.color
        self.color=(165,174,186)
        self.draw_line(x_min,0,x_max,0,1)
        self.draw_line(0,y_min,0,y_max,1)
        self.draw_text(x_max,0,"x")
        self.draw_text(0,y_max,"y")
        self.color=old

    def fit(self, points, area=(45,125,955,570)):
        p=np.asarray(points,dtype=float)[:,:2]
        lo,hi=p.min(axis=0),p.max(axis=0)
        lo=np.minimum(lo,0); hi=np.maximum(hi,0)
        span=np.maximum(hi-lo,1)
        left,top,right,bottom=area
        s=min((right-left)/span[0],(bottom-top)/span[1])*0.88
        center=(lo+hi)/2
        self.rf=ReferenceFrame(Origin((left+right)/2-center[0]*s,(top+bottom)/2+center[1]*s),Unit(s))
        return lo,hi
