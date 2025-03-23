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
            mathops.append(i)

print(equation[0])


print(mathops)