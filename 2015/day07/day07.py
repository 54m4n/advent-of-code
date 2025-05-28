import os
import platform
import pprint

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')
    
    
'''     
Operator	Description	    Syntax
&           Bitwise AND	    x & y
|	        Bitwise OR	    x | y
~	        Bitwise NOT	    ~x
^	        Bitwise XOR	    x ^ y
>>	        Bitwise Rshift	x>>
<<	        Bitwise Lshift	x<<
'''        

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day07-input.txt')



equations =	{}
print('-----------')

for l  in f:
    if 'NOT' in l:
        equations[l.split()[3]]=['~',l.split()[1]]
    elif 'OR' in l:        
        equations[l.split()[4]]=[l.split()[0],'|',l.split()[2]]
    elif 'AND' in l:
        equations[l.split()[4]]=[l.split()[0],'&',l.split()[2]]
    elif 'RSHIFT' in l:
        equations[l.split()[4]]=[l.split()[0],'>>',l.split()[2]]
    elif 'LSHIFT' in l:
        equations[l.split()[4]]=[l.split()[0],'<<',l.split()[2]]
    else:
        equations[l.split()[2]]=[l.split()[0]]
          
f.close()

#pprint.pprint(equations.keys())
#pprint.pprint(equations.values())
#pprint.pprint(equations.items())

print(type(filter(lambda i: 'b' in i[0], equations.items())))