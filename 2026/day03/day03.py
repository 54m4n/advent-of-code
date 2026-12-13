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

print("------------")

#lehet bazmeg ezt pl. rekurzivan kellene megoldani valahogy
def cornerfinder(i,j):

    return

    


for i in range(len(trees)-1): 
    for j in range(len(trees[i])-1):
        if trees[i][j]=="#":
            cornerfinder(i,j)
    print()

