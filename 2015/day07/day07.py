import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')
    
    
'''     
Operator	Description	    Syntax
&	        Bitwise AND	    x & y
|	        Bitwise OR	    x | y
~	        Bitwise NOT	    ~x
^	        Bitwise XOR	    x ^ y
>>	        Bitwise Rshift	x>>
<<	        Bitwise Lshift	x<<

x=123
y=456
d=x&y
e=x|y
f=x<<2
g=y>>2
h=~x&0xFFFF
i=~y&0xFFFF

print(d, e, f, g, h, i)
'''        

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day07-input.txt')

wire=[]

for l  in f:
    wire.append(l.split())
f.close()
'''
NOT dq -> dr
kg OR kf -> kh
ep OR eo -> eq
44430 -> b
NOT gs -> gt
dd OR do -> dp
eg AND ei -> ej
y AND ae -> ag
jx AND jz -> ka
lf RSHIFT 2 -> lg
'''
equation=[]
mathops=[]


for i in range(len(wire)):
    if 'AND' in wire[i]:
        equation.append(f'{str(wire[i][len(wire[i])-1])}={str(wire[i][0])}&{str(wire[i][2])}')
    elif 'OR' in wire[i]:
        equation.append(f'{str(wire[i][len(wire[i])-1])}={str(wire[i][0])}|{str(wire[i][2])}')
    elif 'NOT' in wire[i]:
        equation.append(f'{str(wire[i][len(wire[i])-1])}=~{str(wire[i][1])}&0xFFFF')
    elif 'RSHIFT' in wire[i]:
        equation.append(f'{str(wire[i][len(wire[i])-1])}={str(wire[i][0])}>>{str(wire[i][2])}')
    elif 'LSHIFT' in wire[i]:
        equation.append(f'{str(wire[i][len(wire[i])-1])}={str(wire[i][0])}>>{str(wire[i][2])}')
    elif 'AND' or 'OR' or 'NOT' or 'RSHIFT' or 'LSHIFT' not in wire[i]:
        equation.append(f'{wire[i][len(wire[i])-1]}={wire[i][0]}')
        if wire[i][0].isnumeric():
            mathops.append(f'{wire[i][len(wire[i])-1]}={wire[i][0]}')

print('--------')

print(mathops)

actvar=str(mathops[0]).split('=')[0]
actval=str(mathops[0]).split('=')[1]
sum=0

vars=[[actvar,actval]]

'''    
y = 44
matrix = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
if True in map(lambda x: y in x, matrix):
    print("Found")
else:
    print("There is no {} in the given matrix".format(y))
'''

i=0
ok=0
for j in range(10):    
    while actvar not in wire[i][:-2] and i<len(wire)-1:
        i=i+1    
    
    if 'AND' or 'OR' in wire[i]:
        first=wire[i][0]
        second=wire[i][2]
        if True in map(lambda x: first in x, vars):
            ok=ok+1
        elif True in map(lambda x: second in x, vars):
            ok=ok+1
        else:
            ok=0
    if 'NOT' in wire[i]:
        first=wire[i][1]
        if True in map(lambda x: first in x, vars):
            ok=2
    elif 'RSHIFT' in wire[i]:
        first=wire[i][0]
        if True in map(lambda x: first in x, vars):
            ok=2
    elif 'LSHIFT' in wire[i]:
        first=wire[i][0]
        if True in map(lambda x: first in x, vars):
            ok=2
    else:
        ok=0
        
    if ok==2:
        print(f'evalthis---- {equation[i]}')
        if False in map(lambda x: wire[i][len(wire[i])-1] in x, vars):
            vars.append([wire[i][len(wire[i])-1],i])

    actvar=wire[i][len(wire[i])-1]
        
    print(f'equation: {equation[i]}')
    i=0
    
print(vars)