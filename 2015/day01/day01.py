import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')
    
#--1--
print('--1--')

path=os.path.dirname(__file__)
elev=""

f=open(f'{path}{os.sep}day01-input.txt')

for l in f:
    elev=l
    
f.close()

floor=0

for i in range(len(elev)):
    if elev[i]==")":
        floor=floor-1
    else:
        floor=floor+1

print(floor)

#--2--
print('--2--')

floor=0
tmp=0
gotit=False

for i in range(len(elev)):
    if floor==-1 and gotit==False:
        print(i)
        gotit=True
    if elev[i]==")":
        floor=floor-1
    else:
        floor=floor+1
