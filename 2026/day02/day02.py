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

#ex=["r","o","y","g","b","v","r","o","y","g","b","v","r","o","y","g","b","v"]

ujsorrend=["r","v","b","g","y","o"]

dbszam=[]
dbszam.append(["r",ex.count("r")])
dbszam.append(["v",ex.count("v")])
dbszam.append(["b",ex.count("b")])
dbszam.append(["g",ex.count("g")])
dbszam.append(["y",ex.count("y")])
dbszam.append(["o",ex.count("o")])



print(dbszam)


