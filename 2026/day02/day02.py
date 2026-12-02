import os
import sys

os.system('cls')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day02-input.txt')
ex=f.read()
f.close()

# repeating pattern of six colors: red (r), orange (o), yellow (y), green (g), blue (b), and violet (v)
# roygbv
# e.g.:

sorrend=["r","o","y","g","b","v"]

tmpindex=0
step=0
stepsum=0

for i in range(len(ex)):
    keres=ex[i]
    actindex=sorrend.index(keres)
    if actindex>tmpindex:
        step=actindex-tmpindex
        tmpindex=actindex
    elif actindex<tmpindex:
        step=abs(len(sorrend)-(tmpindex-actindex))
        tmpindex=actindex
    else: 
        step=6
    stepsum=stepsum+step

print(stepsum)    

#--- Part Two ---
print('--- Part Two --- ')

ex=["r","v","v","v","b","g"]

dbszam=[]
dbszam.append(ex.count("r"))

for i in range(len(sorrend)-1,0,-1):
    dbszam.append(ex.count(sorrend[i]))
   
print(ex)
print(dbszam)

dist=0
inc=0

#   1       3       0       1       3       2
#       5       5       4       5       5

for i in range(len(dbszam)):
    if dbszam[i]!=0 and i!=0 and i!=len(dbszam)-1:
        dist=dist+5
    else:
        inc=inc+1
        dist=dist+(dist-inc)
    
print(dist)