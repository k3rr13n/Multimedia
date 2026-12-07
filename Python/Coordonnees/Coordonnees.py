#!/usr/bin/env python
import svgwrite
from math import *

# 2D Functions
def Mattranslation(Vect): # Maj
  return ((1,0,Vect[0]),
          (0,1, Vect[1]),
          (0,0,1))

def prodMatVect(Mat, Vect ):
    x, y = Vect
    ( (a11,a12), (a21, a22) ) = Mat

    x2 = a11 * x + a12 * y
    y2 = a21 * x + a22 * y

    return (x2,y2)

def Matrotation(angle): # Maj
     return ((cos(angle), -sin(angle),0),
            (sin(angle), cos(angle),0),
            (0,0,1))

def Matdilatation(coefDilatation): # Maj
  return ((coefDilatation,0,0),
          (0, coefDilatation,0),
          (0,0,1))

def prodMatMat(MatA, MatB ):

   ( (a11,a12), (a21, a22) ) = MatA
   ( (B11,B12), (B21, B22) ) = MatB

   return ( (a11*B11+a12*B21 , a11*B12+a12*B22 ), (  a21*B11+a22*B21 , a21*B12+a22*B22   ) )


# 3D Functions
def projection(point3d):
  return((point3d[0], point3d[1]))

def translation3D(point, direction):
    x, y, z = point
    dx, dy, dz = direction
    return (x + dx, y + dy, z + dz)

def prodMatVect3D(Mat, Vect):
    x, y,z = Vect
    ( (a11,a12,a13), (a21, a22,a23), (a31, a32,a33) ) = Mat

    x2 = a11 * x + a12 * y+ a13 * z
    y2 = a21 * x + a22 * y+ a23 * z
    z2 = a31 * x + a32 * y+ a33 * z

    return (x2,y2,z2)

def prodMatMat3D(MatA, MatB):

    ( (a11,a12,a13),
    (a21, a22,a23),
    (a31, a32,a33) )  = MatA

    ( (b11,b12,b13),
    (b21, b22,b23),
    (b31, b32,b33) )  = MatB

    return ( (a11*b11+a12* b21+a13*b31 , a11*b12+a12* b22+a13*b32,a11*b13+a12* b23+a13*b33  ),
     (  a21*b11+a22* b21+ a23*b31, a21*b12+a22* b22 +a23*b32,  a21*b13+a22* b23+a23*b33),
     (  a31*b11+a32* b21+ a33*b31, a31*b12+a32* b22 +a33*b32,  a31*b13+a32* b23+a33*b33))

def Matdilatation3D(coefDilatation):
  return ((coefDilatation,0,0), (0,coefDilatation,0), (0,0,coefDilatation))

def Matrotation3DX(angle):
     return (
            (1,0,0),
            (0,cos(angle),-sin(angle)),
            (0,sin(angle),cos(angle)))

def Matrotation3DY(angle):
     return (
            (cos(angle),0,sin(angle)),
            (0,1,0),
            (-sin(angle),0,cos(angle)))

def Matrotation3DZ(angle):
     return (
            (cos(angle),-sin(angle),0),
            (sin(angle),cos(angle),0,),
            (0,0,1))
# ==============================================================================

def compose(points,triangles):
  dessin  = svgwrite.Drawing('Coordonnees.svg', size=(1500,1500))
  colors=("#2B0948","#461846","#612844","#7D3742","#98463F","#B3563D","#CE653B")
  for j in range(len(points)):
    for i in range(0,len(triangles)//3):
      print(triangles[3*i],triangles[3*i+1],triangles[3*i+2])
      dessin.add(dessin.polygon((points[j][triangles[3*i]],points[j][triangles[3*i+1]],points[j][triangles[3*i+2]]), fill=colors[(i%(len(colors)*2))//2],  opacity=0.7,stroke='black'))
  dessin.save()

def chat(angle, nb_dill=0, coef=1):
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
      points_mod=[Mattranslation(prodMatVect(matModelisation,sommet), trans) for sommet in points]
      liste_point.append(points_mod)

      # Img
      # compose(liste_point, triangles)

    return points, triangles
# chat(pi/16, 50)

def cube_3d(nb_dill, add_angle, angleX=0, angleY=0, angleZ=0):
  aux=100
  trans=(500, 300)

  points=[
    [-aux, -aux, aux],  #point 0 (face devant)
    [-aux, aux, aux],   #point 1 (face devant)
    [aux, -aux, aux],   #point 2 (face devant)
    [aux, aux, aux],    #point 3 (face devant)
    [-aux, -aux, -aux], #point 4 (face arrière)
    [-aux, aux, -aux],  #point 5 (face arrière)
    [aux, -aux, -aux],  #point 6 (face arrière)
    [aux, aux, -aux]    #point 7 (face arrière)
    ]
  
  cube=[
    0,1,2,     #triangle 1 face 1 (devant);
    1,2,3,     #triangle 2 face 1
    4,5,6,     #triangle 1 face 2 (arriere);
    5,6,7,     #triangle 2 face 2 
    1,3,7,     #triangle 3 face 1 (dessus);
    1,7,5,     #triangle 3 face 2
    0,2,4,     #triangle 4 face 1 (dessous);
    2,4,6,     #triangle 4 face 2
    2,6,3,     #triangle 5 face 1 (droite);
    3,6,7,     #triangle 5 face 2
    0,1,5,     #triangle 6 face 1 (gauche);
    0,5,4,     #triangle 6 face 2
    ]

  # Déplacement du carre
  cube_list=[]

  for i in range(nb_dill):
    direction=(300+100*i, 300+5*i, 0)

    mat_rot = prodMatMat3D(Matrotation3DX(angleX+i*add_angle), Matrotation3DY(angleY+i*add_angle))
    mat_rot = prodMatMat3D(mat_rot, Matrotation3DZ(angleZ+i*add_angle))
    mat_mod = prodMatMat3D(mat_rot,Matdilatation3D(1-i*0.1))
    points_mod = [translation3D(prodMatVect3D(mat_mod, point), direction) for point in points]

    #Projection des points
    points_proj = [projection(sommet) for sommet in points_mod]
    cube_list.append(points_proj)

  #Affichage
  # compose(cube_list, cube)
# cube_3d(10, pi/16, pi/12, pi/4, pi/5)


def coord():
  points_chat, triangles_chat = chat(0)
  chatf=[(sommet[0],sommet[1],1) for sommet in points_chat]

  for i in range(1,10):
    list_aff = []

    Matrot=Matrotation(i*pi/24)
    Mattrans=Mattranslation((i*100,200))
    Matdil=Matdilatation(2/i)

    Mat=prodMatMat3D(Mattrans, Matrot )
    Mat=prodMatMat3D(Mat, Matdil)

    points_out=[projection(prodMatVect3D(Mat, sommet)) for sommet in chatf]
    list_aff.append(points_out)

    compose(list_aff, triangles_chat)

coord()
