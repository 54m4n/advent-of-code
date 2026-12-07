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
    maxrow=maxrow+1
f.close()

maxrow=maxrow-1
maxcol=len(trees[0])-1
print(maxrow,maxcol)


def cornerfinder(i,j):
    
    actchar=""
    dst=j+1

    while actchar!="#" and j+dst<len(trees[i]))
        actchar=trees[i][dst]
        dst=dst+1


    return dst,i,j


if trees[0][22]=="#":
    cornerfinder(i,j)
