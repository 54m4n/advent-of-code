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


'''
NOT: ['dr', '~', 'dq']  
OR/AND: ['dr', '|&', 'dq'] 
0
'''

equations2=[]
i=0
c=0
while len(equations)>1:
    actresult=equations[i][0]
    print(c,len(equations))
    c=c+1
    acteq=equations[i][1:]
    acteq.insert(0,'(')
    acteq.insert(len(acteq),')')
    for j in range(len(equations)):
        if j!=i:
            if actresult in equations[j]:
                actindex=equations[j].index(actresult)
                equations[j].pop(actindex)            
                for k in range(len(acteq)):
                    equations[j].insert(actindex,acteq[k])
                    actindex=actindex+1
                #print(actresult,equations[j])
    equations.pop(i)
    
'''
TODO: nem lesz ez rossz, csak kezdeni kell valamit a szajbabaszott actresult valtozoval, hogy ne fassagot helyeettesitsen be a masodik korben
vaaaaaaagy ugy kell majd megkurni, hogy az elso pl dr valtozot mindenhol lecserelni aztan kitorolni a faszba es igy tovabb
'''

print('---------------')

'''
f2=open(f'{path}{os.sep}test.txt','w')
f2.write(str(equations))
f2.close()
'''
'''
print(equations2[0],len(equations2))
'''
