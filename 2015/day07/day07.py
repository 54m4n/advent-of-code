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

for l  in f:
    if (l.split())[0]=='NOT':
        print('not')
    else:
        print(l.split()[1])

f.close()