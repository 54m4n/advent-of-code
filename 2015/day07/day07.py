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



while len(res) < 339:
    i = 0
    while i<len(equations):
        csere=equations[i][1:]        
        valtozo=equations[i][0]
        talalat=False

        for j in range(len(res)):
            keres = res[j][0]
            if keres in csere:
                aktindex = csere.index(keres)
                csere[aktindex] = str(res[j][1])  # számként menjen be!
                express = ''.join(csere)
                if express.startswith('~'):
                    express = f"(~{express[1:]}) & 0xFFFF"
                try:
                    ex = eval(express)
                except:
                    ex = None

                if ex is not None:
                    res.append([valtozo, ex])
                    del equations[i]
                    talalat = True
                    break  # kilépünk a belső for-ból, mert már feldolgoztuk ezt az egyenletet

        if not talalat:
            i += 1  # csak akkor lépünk tovább, ha nem töröltünk sort
c=0

for i in range(len(res)):
    print(res[i])
    c=c+res[i][1]
print(c)

print(res.sort())
#try:
#signal a: 35966 (too hight)