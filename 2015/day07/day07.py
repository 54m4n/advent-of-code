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

print('-----------------')
equations2=[]

f2=open(f'{path}{os.sep}test2.txt','w')
i=0
while i<len(equations)-330:
    print(len(equations))
    keres=equations[i][0]
    csere=" ".join(equations[i][1:len(equations[i])])    
    for j in range(len(equations)):
        if keres in equations[j][1:len(equations[j])]:
            aktindex=equations[j].index(keres)
            del(equations[j][aktindex])
            if isinstance(csere, str):
                csere=csere.split()
            for k in range(len(csere) - 1, -1, -1):
                equations[j].insert(aktindex,csere[k])
            equations[j].insert(aktindex,'(')    
            equations[j].insert(aktindex+len(csere)+1,')')    
            #print(keres,csere,equations[j],aktindex)        
            #equations2.append(equations[j])
            f2.write(f'{"".join(equations[j][1:len(equations[j])])} -> {equations[j][0]}\n')
    del(equations[i])

f2.close()