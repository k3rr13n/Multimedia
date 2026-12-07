#!/usr/bin/env python
import svgwrite
from math import *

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

# def carre(angle, nb_dill, coef=1, dill_dec=0.5):
#     carre=[(-100,-100),(100,-100),(100,100),(-100,100)]
#     carre_out = []

#     for i in range(nb_dill):
#       trans=(200+100*i, 200)
#       matModelisation=prodMatMat(Matrotation(angle*i),Matdilatation(coef))
#       coef = coef*dill_dec
#       carre_dill=[translater(prodMatVect(matModelisation,sommet), trans) for sommet in carre]
#       carre_out.append(carre_dill)

#     return carre_out

def compose(points,triangles):
  dessin  = svgwrite.Drawing('Le Chat.svg', size=(1500,1500))
  colors=("#30C5D2","#34A7C1","#3889AF","#3C6B9E","#3F4C8C","#432E7B","#471069")
  for point in points:
    for i in range(0,len(triangles)//3):
      print(triangles[3*i],triangles[3*i+1],triangles[3*i+2])
      dessin.add(dessin.polygon((point[triangles[3*i]],point[triangles[3*i+1]],point[triangles[3*i+2]]), fill=colors[(i%(len(colors)))],  opacity=0.7,stroke='black'))
  dessin.save()

def gen(angle, nb_dill, coef=1):
    #List
    liste_point=[]

    # Vars
    aux=100
    trans=(500, 300)
    points=[(-100, -70), (-50, 0), (-100, 0), (0, -30), (50, 0), (100, 0), (100, -70), (0, 50)]

    # Triangle
    triangles=[0,1,2, 1,3,4, 4,5,6, 2,7,5]

    # Points
    for i in range(nb_dill):
      trans=(500+10*i, 300)
      matModelisation=prodMatMat(Matrotation(angle*i),Matdilatation(coef - i*0.02))
      points_mod=[translater(prodMatVect(matModelisation,sommet), trans) for sommet in points]
      liste_point.append(points_mod)

      # Img
      compose(liste_point, triangles)


gen(pi/16, 50)


