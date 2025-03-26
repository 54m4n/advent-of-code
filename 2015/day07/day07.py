import os
import platform

if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')
<<<<<<< HEAD
    
    
'''     
Operator	Description	    Syntax
&	        Bitwise AND	    x & y
|	        Bitwise OR	    x | y
~	        Bitwise NOT	    ~x
^	        Bitwise XOR	    x ^ y
>>	        Bitwise Rshift	x>>
<<	        Bitwise Lshift	x<<
=======
'''
x=123
y=456
d=x&y
e=x|y
f=x<<2
g=y>>2
h=~x&0xFFFF
i=~y&0xFFFF

print(d, e, f, g, h, i)
>>>>>>> ea92146 (00)
'''        

path=os.path.dirname(__file__)
f=open(f'{path}{os.sep}day07-input.txt')

wire=[]
equations=[]
values=[]

for l  in f:
<<<<<<< HEAD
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
NOT: ['dr', '~', 'dq']  
OR/AND: ['dr', '|&', 'dq'] 
0

'''

e=[]

for k in range(2):
    print('################################################')
    for i in range(len(equations)):
        actresult=equations[i][0]
        acteq='('+''.join(equations[i][1:])+')'
        for j in range(len(equations)):
            if j!=i:
                if actresult in equations[j]:
                    actindex=equations[j].index(actresult)
                    equations[j].pop(actindex)            
                    equations[j].insert(actindex,acteq)
                    print(actresult,equations[j])

'''
TODO: nem lesz ez rossz, csak kezdeni kell valamit a szajbabaszott actresult valtozoval, hogy ne fassagot helyeettesitsen be a masodik korben
vaaaaaaagy ugy kell majd megkurni, hogy az elso pl dr valtozot mindenhol lecserelni aztan kitorolni a faszba es igy tovabb
'''
=======
    print(l.split())
    #wire.append(l.split())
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
>>>>>>> ea92146 (00)
