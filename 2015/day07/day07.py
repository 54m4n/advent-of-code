import os
import platform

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

wire=[]
equations=[]
values=[]

for l  in f:
    if 'NOT' in l:
        equations.append([l.split()[3],'~',l.split()[1]])
    elif 'OR' in l:
        equations.append([l.split()[4],l.split()[0],'|',l.split()[2]])
    elif 'AND' in l:
        equations.append([l.split()[4],l.split()[0],'&',l.split()[2]])
    elif 'RSHIFT' in l:
        equations.append([l.split()[4],l.split()[0],'>>',l.split()[2]])
    elif 'LSHIFT' in l:
        equations.append([l.split()[4],l.split()[0],'<<',l.split()[2]])
    else:
        if l.split()[0].isnumeric():
            values.append([l.split()[2],l.split()[0]])
            equations.append([l.split()[2],l.split()[0]])
        else:
            equations.append([l.split()[2],l.split()[0]])

f.close()

'''
['dr', '~', 'dq']      
['kh', 'kg', '|', 'kf']
['eq', 'ep', '|', 'eo']
['b', '44430']
'''

#megnezzuk, hogy hany kezdeti gecis ertek van
res=[]
for i in range(len(equations)):
    val=equations[i][0]
    equ="".join(equations[i][1:len(equations[i])])
    if equ.isnumeric():
        res.append([val,int(equ)])

#print(res)
#[['b', 44430], ['c', 0]]

for i in range(len(equations)):
    for j in range(len(res)):
        keres=res[j][0]
        csere=equations[i][1:len(equations[i])]
        if keres in csere:
            aktindex=csere.index(keres)            
            print(keres,csere,aktindex,res[j][1])
