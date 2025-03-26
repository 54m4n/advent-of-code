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

print(equations[0])

'''
NOT: ['dr', '~', 'dq']  
OR/AND: ['dr', '|&', 'dq'] 
0

'''

'''
for i in range(len(equations)):
    if True in map(lambda x: equations[i][0] in x, values):
        print(equations[i])
'''


egy=['aa', 'x', '>>', '5']
ketto=['ac', 'aa', '&', 'z']

print(egy)
print(ketto)

ketto.pop(1)

print(ketto)
ketto.insert(1,')')
print(ketto)

'''
aktindex=ketto.index('aa')
for i in range(1,(len(ketto),1)):
'''    
