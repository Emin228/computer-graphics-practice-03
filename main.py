import argparse
import pygame
from squares.graphics import Drawer, ReferenceFrame, Origin, Unit
from squares.tasks import render,describe

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("task",type=int,nargs="?",default=1,choices=range(1,12))
    parser.add_argument("--coords",type=float,nargs="+")
    parser.add_argument("--homogeneous",action="store_true")
    args=parser.parse_args()
    task=args.task
    coords=args.coords
    if coords is not None and (task not in (1,3) or len(coords)!=(2 if task==1 else 4)):
        parser.error("Task 1 takes 2 coordinates, task 3 takes 4.")
    if task in (1,3) and coords is None:
        try:
            raw=input("Coordinates (space separated, Enter for default): ").strip()
            if raw:
                coords=list(map(float,raw.split()))
                if len(coords)!=(2 if task==1 else 4): parser.error("Wrong number of coordinates")
        except (EOFError,ValueError):
            parser.error("Invalid coordinates")
    if task not in (2,10,11):
        print(*describe(task,coords),sep="\n")
    d=Drawer(1000,650,32,ReferenceFrame(Origin(500,325),Unit()))
    d.initialize("Computer graphics - practice 3")
    clock=pygame.time.Clock()
    homogeneous=args.homogeneous
    step=0
    running=True
    while running:
        for e in pygame.event.get():
            if e.type==pygame.QUIT or (e.type==pygame.KEYDOWN and e.key==pygame.K_ESCAPE):
                running=False
            elif e.type==pygame.KEYDOWN:
                if e.key in (pygame.K_RIGHT,pygame.K_LEFT):
                    task=(task-1+(1 if e.key==pygame.K_RIGHT else -1))%11+1
                    coords=None; step=0
                elif e.key==pygame.K_h: homogeneous=not homogeneous; step=0
                elif e.key==pygame.K_r: step=0
        render(d,task,coords,homogeneous,step)
        d.screen.blit(d.font.render("Left / Right: task | H: homogeneous squares | R: restart | Esc: exit",True,(50,60,75)),(20,625))
        pygame.display.flip()
        step+=1
        clock.tick(30)
    pygame.quit()

if __name__=="__main__":
    main()
