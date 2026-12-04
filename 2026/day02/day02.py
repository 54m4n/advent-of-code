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

#ex=["v","r","v","b","v","g"]
# 33

#ex=["g","r","o","o","v","y","y","o","y","o"]
# 55




ujsorrend=["r","v","b","g","y","o"]

dbszam=[]
c=0
for i in range(len(ujsorrend)):
     dbszam.append(ex.count(ujsorrend[i]))
print(dbszam)

const=6
dist=0
defaultdist=0
dif=0
actindex=0
sum=0

for i in range(len(dbszam)):
    actindex=i
    count=(dbszam[i])
    dist=count*const-(i+1-actindex)
    defaultdist=count*const
    kul=abs(defaultdist)-abs(dist)
    print(defaultdist,dist,kul)
    sum=((defaultdist+sum)-kul)

sum=sum-1

print(sum)