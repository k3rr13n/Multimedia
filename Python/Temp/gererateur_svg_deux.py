#!/usr/bin/env python
import svgwrite
from math import *

# def rotation10(angle):
#  return (cos(angle), -sin(angle))

# def rotation01(angle):
#  return (sin(angle), cos(angle))

# def rotation(point, angle):
#  x, y = point
#  v1x,v1y =rotation10(angle)
#  v2x,v2y = rotation01(angle)

#  out=(x*v1x+y*v1y,x*v2x+y*v2y)
#  return out

def translater(input, vectTrans):
  x,y=input
  tx,ty=vectTrans
  return ((tx+x,ty+y))

def prodMatVect(Mat, Vect ):
    x, y = Vect
    ( (a11,a12), (a21, a22) ) = Mat

    x2 = a11 * x + a12 * y
    y2 = a21 * x + a22 * y

    return (x2,y2)

def Matrotation(angle):
     return (((cos(angle), -sin(angle)), (sin(angle), cos(angle))))

def Matdilatation(coefDilatation):
  return ((coefDilatation,0), (0, coefDilatation))

def prodMatMat(MatA, MatB ):

   ( (a11,a12), (a21, a22) ) = MatA
   ( (B11,B12), (B21, B22) ) = MatB

   return ( (a11*B11+a12*B21 , a11*B12+a12*B22 ), (  a21*B11+a22*B21 , a21*B12+a22*B22   ) )

# ==============================================================================

def carre(angle, nb_dill, coef=1, dill_dec=0.5):
    carre=[(-100,-100),(100,-100),(100,100),(-100,100)]
    carre_out = []

    for i in range(nb_dill):
      trans=(200+100*i, 200)
      matModelisation=prodMatMat(Matrotation(angle*i),Matdilatation(coef))
      # matDill=Matdilatation(coef)
      coef = coef*dill_dec
      carre_dill=[translater(prodMatVect(matModelisation,sommet), trans) for sommet in carre]
      carre_out.append(carre_dill)

    return carre_out

def gen_carre(nb_carre, dill_dec=0.5):
  dessin  = svgwrite.Drawing('DilatationV2.svg', size=(1500,1500))
  for i in range(nb_carre):
    dessin.add(dessin.polygon(carre(pi/12, nb_carre, 1, dill_dec)[i], fill="#97CEDB",\
                              stroke="#000000", opacity=0.7 ))
  dessin.save()


gen_carre(10, 0.7)

# dessin.add(dessin.polygon(carre(pi/12,2)[1], fill="#7EB1C4",\
#                           stroke="#000000", opacity=0.7 ))
# dessin.add(dessin.polygon(carre(pi/12,3)[2], fill="#6594AD",\
#                           stroke="#000000", opacity=0.7 ))
# dessin.add(dessin.polygon(carre(pi/12,4)[3], fill="#4C7797",\
#                           stroke="#000000", opacity=0.7 ))
# dessin.add(dessin.polygon(carre(pi/12,5), fill="#325980",\
#                           stroke="#000000", opacity=0.7 ))
# dessin.add(dessin.polygon(carre(pi/12,6), fill="#193C69",\
#                           stroke="#000000", opacity=0.7 ))
# dessin.add(dessin.polygon(carre(pi/12,7), fill="#001F52",\
#                           stroke="#000000", opacity=0.7 ))

#6F7BF7
#9BF8F4