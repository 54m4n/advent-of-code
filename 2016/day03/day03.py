import os
import platform

if platform.system=='Windows':
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)

triangles=[]

f=open(f'{path}{os.sep}day03-input.txt')
for l in f:
    triangles.append(l.strip().split('\t'))
f.close()

count=0
t1=[]
t2=[]
t3=[]
j=0
for i in range(len(triangles)):    
    a=int(triangles[i][0])
    b=int(triangles[i][1])
    c=int(triangles[i][2])
    t1.append(a)
    t2.append(b)
    t3.append(c)
    if ((a+b>c) and (a+c>b)) and b+c>a:
        count=count+1
print(count)

#287 too low

count=0

for i in range(0,len(t1),3):
    a=t1[i]
    b=t1[i+1]
    c=t1[i+2]
    if ((a+b>c) and (a+c>b)) and b+c>a:
        count=count+1
    a=t2[i]
    b=t2[i+1]
    c=t2[i+2]
    if ((a+b>c) and (a+c>b)) and b+c>a:
        count=count+1
    a=t3[i]
    b=t3[i+1]
    c=t3[i+2]
    if ((a+b>c) and (a+c>b)) and b+c>a:
        count=count+1

print(count)