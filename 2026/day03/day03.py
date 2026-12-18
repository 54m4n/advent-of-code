import os
import subprocess
import platform

if platform.system()=="Windows":
    subprocess.run("", shell=True)
    print("\033c", end="")

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day03-input2.txt')

trees=[]

for i in f:
    trees.append(i.strip())

f.close()

coord=[]
tmpcoord=[]


for i in range(len(trees)):
    for j in range(len(trees[i])):
        if trees[i][j]=="#":
            tmpcoord.append([i,j])
    coord.insert(i,tmpcoord)
    tmpcoord=[]


print(coord[0])
print(coord[1])
print(coord[2])


for i in range(len(coord)):
    for j in range(len(coord[i])):
