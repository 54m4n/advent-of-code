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
print(coord[3])

rect=0


for i in range(len(coord)-1):
    for j in range(len(coord[i])-1):
        bf=coord[i][j]
        jf=coord[i][j+1]
        if jf[1]-bf[1]!=1:
            dst=(jf[1]-bf[1])-1
        else:
            dst=(jf[1]-bf[1])
        ba=[bf[0]+dst,bf[1]]
        ja=[jf[0]+dst,jf[1]]
        
        if ba[0]<=len(coord)-1 and (ja in coord[ba[0]]):
            print(coord[ba[0]])


        print(f'bf: {bf} jf: {jf} -> ba: {ba} ja: {ja}, dst: {dst}, sor: {i}')
    
print(rect)

