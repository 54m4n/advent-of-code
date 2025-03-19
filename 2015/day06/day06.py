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
    fromrow=lights[i][1]
    torow=lights[i][3]
    fromcol=lights[i][2]
    tocol=lights[i][4]
    for j in range(fromrow,torow,1):        
        for k in range(fromcol,tocol,1):
            if actstate=="T":
                if matrix[j][k]=="O":
                    matrix[j][k]="X"
                else:
                    matrix[j][k]="O"
            elif actstate=="O" and matrix[j][k]=="X":
                matrix[j][k]="O"
            else:
                matrix[j][k]="X"
            
#5365958    <- too high
#936444     <- too high
#293938     <- too low
#380849     <- not the right
#354968     <- not the right

o=0
x=0
t=0

for i in range(len(matrix)):
    o=o+matrix[i].count('O')
    x=x+matrix[i].count('X')
    t=t+matrix[i].count('T')

print(o)

print(x)
print(t)
print(o+x)
