import os
import platform


if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day01-input.txt')

for l in f:
    route=l.split(', ')
f.close()

coords=[0,0]
#   R4, R4, L1, R3, L5, R2, R5,
actvect='n'

for i in range(len(route)):
    dir=route[i][0]
    actqty=int(route[i][1:])
    if actvect=='n' and dir=='R':
        # x+
        coords[0]=coords[0]+actqty
        changeto='e'    
    if actvect=='n' and dir=='L':
        # x-
        coords[0]=coords[0]+(actqty*-1)
        changeto='w'
    if actvect=='e' and dir=='R':
        # y-
        coords[1]=coords[1]+(actqty*-1)        
        changeto='s'
    if actvect=='e' and dir=='L':
        # y-
        coords[1]=coords[1]+actqty
        changeto='n'
    if actvect=='s' and dir=='R':
        # x-
        coords[0]=coords[0]+(actqty*-1)
        changeto='w'
    if actvect=='s' and dir=='L':
        # x+
        coords[0]=coords[0]+actqty    
        changeto='e'
    if actvect=='w' and dir=='R':
        # y+
        coords[1]=coords[1]+actqty
        changeto='n'
    if actvect=='w' and dir=='L':
        # y-
        coords[1]=coords[1]+(actqty*-1)
        changeto='s'
    
    print(dir,actqty,coords,actvect,changeto)
    actvect=changeto


print(coords)