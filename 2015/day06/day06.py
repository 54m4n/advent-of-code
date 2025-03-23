
import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)


lights=[]

f=open(f'{path}{os.sep}day06-input.txt')

#list struct: state[on=O, off=X, toggle=T], fromx, fromy, tox,toy

for l in f:
    actline=l.strip().split()
    if actline[0]=="toggle":
        state="T"
        fromx=int(actline[1].split(',')[0])
        fromy=int(actline[1].split(',')[1])
        tox=int(actline[3].split(',')[0])
        toy=int(actline[3].split(',')[1])
    else:
        if actline[1]=="on":
            state="O"
        else:
            state="X"
        fromx=int(actline[2].split(',')[0])
        fromy=int(actline[2].split(',')[1])
        tox=int(actline[4].split(',')[0])
        toy=int(actline[4].split(',')[1])
    lights.append([state,fromx,fromy,tox,toy])

f.close()

#creating a multidimensional matrix to store the leds
#ex.: ['O', 887, 9, 959, 629]

matrix=[]

for i in range(1000):
    tmp=[]
    for j in range(1000):
        tmp.append("X")
    matrix.append(tmp)



for i in range(len(lights)):
    actstate=lights[i][0]
    row1=lights[i][1]
    col1=lights[i][2]
    row2=lights[i][3]
    col2=lights[i][4]
    for j in range(row1,row2+1,1):        
        for k in range(col1,col2+1,1):
            if actstate=="T":
                if matrix[j][k]=="O":
                    matrix[j][k]="X"
                else:
                    matrix[j][k]="O"
            elif actstate=="O":
                matrix[j][k]="O"
            else:
                matrix[j][k]="X"


o=0

for i in range(len(matrix)):
    o=o+matrix[i].count('O')
print(o)

#--2--
print('--2--')


matrix=[]
for i in range(1000):
    tmp=[]
    for j in range(1000):
        tmp.append('X')
    matrix.append(tmp)

matrix2=[]
for i in range(1000):
    tmp=[]
    for j in range(1000):
        tmp.append(0)
    matrix2.append(tmp)






br=0

for i in range(len(lights)):
    actstate=lights[i][0]
    row1=lights[i][1]
    col1=lights[i][2]
    row2=lights[i][3]
    col2=lights[i][4]
    for j in range(row1,row2+1):
        for k in range(col1,col2+1):
            if actstate=="T":
                matrix2[j][k]+=2
            elif actstate=="O":
                matrix2[j][k]+=1
            else:
                matrix2[j][k]=max(0,matrix2[j][k]-1)

o=0

for i in range(len(matrix)):
    o=o+matrix[i].count('O')
print(o)


s=0
for i in range(len(matrix2)):
    for j in range(len(matrix2[i])):
        s=s+matrix2[i][j]


print(s)


#13396307   <-  too low
#14110788
#7981601    <-  too low (faszom tudja miert probaltam be...)





'''

CGPT optimalization

import numpy as np
import re

# Init
grid = np.zeros((1000, 1000), dtype=int)

# Input fájl
with open("[PATH]day06-input.txt") as f:
    lines = f.readlines()

for line in lines:
    # Állapot + koordináták kiszedése regex-szel
    if "turn on" in line:
        cmd = "on"
    elif "turn off" in line:
        cmd = "off"
    else:
        cmd = "toggle"

    coords = list(map(int, re.findall(r'\d+', line)))
    x1, y1, x2, y2 = coords

    # Művelet végrehajtása numpy slicing-gel
    if cmd == "on":
        grid[y1:y2+1, x1:x2+1] += 1
    elif cmd == "off":
        grid[y1:y2+1, x1:x2+1] -= 1
        grid = np.clip(grid, 0, None)  # Brightness nem lehet negatív
    else:  # toggle
        grid[y1:y2+1, x1:x2+1] += 2

# Összes fényerő kiszámítása
print(np.sum(grid))
'''