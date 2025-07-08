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

allcoords=[]
#allcoords.append(str(coords[0])+','+str(coords[1]))

for i in range(len(route)):
    dir=route[i][0]
    print(f'{i}\t{coords}')
    actqty=int(route[i][1:])
    if (actvect=='n' and dir=='R') or (actvect=='s' and dir=='L'):
        # x+
        coords[0]=coords[0]+actqty
        dif=abs(abs(coords[0])-abs(actqty))
        for j in range(0,dif):
            actval=coords[0]+j
            allcoords.append(str(actval)+','+str(coords[1]))
        changeto='e'    
    if (actvect=='n' and dir=='L') or (actvect=='s' and dir=='R'):
        # x-
        coords[0]=coords[0]+(actqty*-1)        
        dif=abs(abs(coords[0])-abs(actqty))
        for j in range(0,dif):
            actval=coords[0]+(j*-1)
            allcoords.append(str(actval)+','+str(coords[1]))
        changeto='w'
    if (actvect=='e' and dir=='R') or (actvect=='w' and dir=='L'):
        # y-
        coords[1]=coords[1]+(actqty*-1)        
        dif=abs(abs(coords[1])-abs(actqty))
        for j in range(0,dif):
            actval=coords[1]+(j*-1)
            allcoords.append(str(coords[0])+','+str(actval))
        changeto='s'
    if (actvect=='e' and dir=='L') or (actvect=='w' and dir=='R'):
        # y+
        coords[1]=coords[1]+actqty
        dif=abs(abs(coords[1])-abs(actqty))
        for j in range(0,dif):
            actval=coords[1]+j
            allcoords.append(str(coords[0])+','+str(actval))
        changeto='n'
    actvect=changeto

print(abs(coords[0])+abs(coords[1]))
