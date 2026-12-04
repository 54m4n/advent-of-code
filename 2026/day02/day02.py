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
print('--- Part Two ---')

ex=["v","r","v","b","v","g"]
ujsorrend=["r","v","b","g","y","o"]

dbszam=[]

for i in range(len(ujsorrend)):
    dbszam.append(ex.count(ujsorrend[i]))
print(dbszam)


#   1   3   1   1   0   0
#   6   17  5   5   

sum=0

for i in range(len(dbszam)):
    if i==1 or i==len(dbszam)-1:
        sum=sum+dbszam[i]*6
    elif i!=1:
        sum=sum+(dbszam[i]*6)-1
    
print(sum)