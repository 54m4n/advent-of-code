import os
import platform


if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day03-input.txt')

route=""

for l in f:
    route=l

f.close()

#--1--
print('--1--')

x=0
y=0
vltmr=[]
actcoord=str(x)+str(y)
vltmr.append(actcoord)

for i in range(len(route)):
    if route[i]=='^':
        y=y+1
    if route[i]=='v':
        y=y-1
    if route[i]=='>':
        x=x+1
    if route[i]=='<':
        x=x-1
    actcoord=str(x)+str(y)
    if actcoord not in vltmr:
        vltmr.append(actcoord)

print(len(vltmr))


#--2--
print('--2--')
sx=0
sy=0
rx=0
ry=0
santa=[]
rsanta=[]

for i in range(0,len(route)):
    if i%2==0: #santa    
        if route[i]=='^':
            sy=sy+1
        elif route[i]=='v':
            sy=sy-1
        elif route[i]=='>':
            sx=sx+1
        elif route[i]=='<':
            sx=sx-1
        actcoord=str(sx)+","+str(sy)        
    if i%2!=0: #rsanta    
        if route[i]=='^':
            ry=ry+1
        elif route[i]=='v':
            ry=ry-1
        elif route[i]=='>':
            rx=rx+1
        elif route[i]=='<':
            rx=rx-1
        actcoord=str(rx)+","+str(ry)            

    if actcoord not in santa and actcoord not in rsanta:
        if i%2==0:
            santa.append(actcoord)
        else:
            rsanta.append(actcoord)

print(len(santa)+len(rsanta))
