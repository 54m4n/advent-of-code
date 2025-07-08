import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day01-input.txt')

for l in f:
    route=l.split(', ')
f.close()

coords=[0,0]
actvect='n'

for i in range(len(route)):
    dir=route[i][0]
    actqty=int(route[i][1:])
    print(dir,actqty)