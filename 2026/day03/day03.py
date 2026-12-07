import os
import subprocess
import platform

if platform.system()=="Windows":
    subprocess.run("", shell=True)
    print("\033c", end="")

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day03-input.txt')

trees=[]
maxrow=0
for i in f:
    trees.append(i.strip())
f.close()

maxrow=140
maxcol=140

print("------------")

def cornerfinder(i,j):
    sx=i
    sy=j
    aktchar=""
    while aktchar=="#":
        if trees[sx][sy]=="#":
            sy=sy+1
        if aktchar=="#":
            aktchar=""    
            while aktchar=="#":
                if trees[sx][sy]=="#":
                    sx=sx+1


    return i,j


for i in range(len(trees)-138):
    for j in range(len(trees[i])):
        if trees[i][j]=="#":
            print(cornerfinder(i,j))
