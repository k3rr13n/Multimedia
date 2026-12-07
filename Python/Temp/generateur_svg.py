#!/usr/bin/env python
import svgwrite
from math import *

def rotation10(angle):
 return (cos(angle), -sin(angle))

def rotation01(angle):
 return (sin(angle), cos(angle))

def rotation(point, angle):
 x, y = point
 v1x,v1y =rotation10(angle)
 v2x,v2y = rotation01(angle)

 out=(x*v1x+y*v1y,x*v2x+y*v2y)
 return out

def translater(input, vectTrans):
  x,y=input
  tx,ty=vectTrans
  return ((tx+x,ty+y))

dessin  = svgwrite.Drawing('exercice_2.svg', size=(1500,1500))
# triangle=[(0,0),(400,0),(200,300)] Pointe en bas
# triangle=[(0,300),(400,300),(200,0)] Pointe en haut

def carre(angle, coef=1):
    carre=[(-100,-100),(100,-100),(100,100),(-100,100)]
    trans=(200+100*coef,200+100*coef)
    carre_rot=[rotation(sommet, angle) for sommet in carre]
    carre_trans=[translater(sommet,trans) for sommet in carre_rot]
    return carre_trans

dessin.add(dessin.polygon(carre(pi/12), fill="#97CEDB",\
                          stroke="#000000", opacity=0.7 ))

dessin.add(dessin.polygon(carre(pi/12,2), fill="#A8D5D7",\
                          stroke="#000000", opacity=0.7 ))
dessin.add(dessin.polygon(carre(pi/12,3), fill="#BADCD3",\
                          stroke="#000000", opacity=0.7 ))
dessin.add(dessin.polygon(carre(pi/12,4), fill="#CBE3CF",\
                          stroke="#000000", opacity=0.7 ))
dessin.add(dessin.polygon(carre(pi/12,5), fill="#DCEACA",\
                          stroke="#000000", opacity=0.7 ))
dessin.add(dessin.polygon(carre(pi/12,6), fill="#EEF1C6",\
                          stroke="#000000", opacity=0.7 ))
dessin.add(dessin.polygon(carre(pi/12,7), fill="#FFF8C2",\
                          stroke="#000000", opacity=0.7 ))
dessin.save()