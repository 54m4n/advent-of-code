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
x=0
for keres, csere in equations.items():
    print(x)
    x=x+1
    for key in list(equations.keys()):
        value = equations[key]
        for idx, item in enumerate(value):
            if item == keres:
                equations[key][idx:idx+1] = ['('] + csere + [')']

f2=open(f'{path}{os.sep}teszt3.txt','w')    
f2.write("".join(str(equations)))
f2.close()

#gecilassu, nemjo... fos. TODO: megprobalom majd, hogy amit lehet azt megoldok es kikurom a dict-bol, hatha ugy rovidebb lesz, faszomse tudja..
'''
NOT dq -> dr
kg OR kf -> kh
ep OR eo -> eq
44430 -> b
'''
