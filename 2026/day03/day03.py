import os
import subprocess
import platform

if platform.system()=="Windows":
    subprocess.run("", shell=True)
    print("\033c", end="")

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day03-input2.txt')

trees=[]
<<<<<<< HEAD

for i in f:
    trees.append(i.strip())

f.close()

print(trees)

=======
for i in f:
    trees.append(i.strip())
f.close()

print("------------")

#lehet bazmeg ezt pl. rekurzivan kellene megoldani valahogy, ez igy egy szanalmas kurva szar!
def cornerfinder(i,j):    
    bf=[i,j]    
    jf=[]
    ba=[]
    ja=[]
    dst=0
    row=i
    col=j+1    
    actchar=trees[row][col]
    # jobb felso (jobbra)
    while actchar!="#" and col<len(trees[row])-1:
        actchar=trees[row][col]
        col=col+1
        dst=dst+1
        if actchar=="#":        
            jf=[row,col-1]
            row=row+1
            col=col-1
            actchar=trees[row-1][col]
    actchar=trees[row][col]
    # jobb also (jobbra)
    while actchar!="#" and row<len(trees)-1:
        actchar=trees[row][col]
        row=row+1
        if actchar=="#":        
            ja=[row-1,col]
            row=row+1
            col=col-1
            actchar=trees[row-1][col]
        # bal also szamitas                
    if (len(ja)>0):
        ba=[ja[0],ja[1]-dst]

    return bf,jf,ba,ja

fres=0

    
for i in range(len(trees)-1): 
    for j in range(len(trees[i])-1):
        if trees[i][j]=="#":
            #print(f'-> {cornerfinder(i,j)}')
            if len(cornerfinder(i,j))==4:
                fres=fres+1

    print()

print(fres)
>>>>>>> 6dbd84981c555740d66474d41ff21b24c7a1483c

print("ok")