import os
import platform


if platform.system()=="Windows":
    os.system('cls')
else:
    os.system('clear')

path=os.path.dirname(__file__)

f=open(f'{path}{os.sep}day01-input.txt')

for l in f:
    route=l.split(', ')
f.close()

coords=[0,0]
#   R4, R4, L1, R3, L5, R2, R5,
actvect='n'


#allcoords.append(str(coords[0])+','+str(coords[1]))

allcoords=[]

for i in range(len(route)):
    dir=route[i][0]
    actqty=int(route[i][1:])
    if (actvect=='n' and dir=='R') or (actvect=='s' and dir=='L'):
        # x+
        coords[0]=coords[0]+actqty
        changeto='e'

    if (actvect=='n' and dir=='L') or (actvect=='s' and dir=='R'):
        # x-
        coords[0]=coords[0]+(actqty*-1)        
        changeto='w'

    if (actvect=='e' and dir=='R') or (actvect=='w' and dir=='L'):
        # y-
        coords[1]=coords[1]+(actqty*-1)        
        changeto='s'

    if (actvect=='e' and dir=='L') or (actvect=='w' and dir=='R'):
        # y+
        coords[1]=coords[1]+actqty
        changeto='n'

    actvect=changeto
    allcoords.append(coords.copy())
    

# print(abs(coords[0])+abs(coords[1]))

# [4,0], [4,-4], [5,-4], [5,-7]

def coorddiff(a,b,c,d):
    interm=[]
    #print(a,b,c,d)
    if a==c:
        diff=abs(b-d)
        #ha mindketto negativ: akkor kisebb negativtol a nagyobb negativig -1esevel
        if b<0 and d<0:
            if abs(b)<abs(d):
                start=b
                stop=d
            else:
                start=d
                stop=b
            step=-1
        elif (b<0 and d>=0) or (d<0 and b>=0):
            if b>=0:
                start=b
                stop=d
            else:
                start=d
                stop=b
        else:
            if b<d:
                start=b
                stop=d
            else:
                start=d
                stop=b
            step=-1
    else:
        diff=abs(a-c)
        if a<0 and c<0:
            if a<c:
                start=a
                stop=c
            else:
                start=c
                stop=a
            step=-1
        elif (a<0 and c>=0) or (a<0 and c>=0):
            if a>=0:
                start=a
                stop=c
            else:
                start=c
                stop=a
            step=-1
        if a<c:
            start=a
            stop=c
        else:
            start=a
            stop=c
        
    for j in range(start,stop,step):
        interm.append(j)        
    
    return interm

#print(coorddiff(4,-4,4,-1))


#ha mindketto negativ: a kisebbik negativ+1-tol a nagyobbig negativig megyunk, a step: +1
a=-1
b=-4
print(a,b)
if a<0 and b<0:
    if a<b:
        start=a+1
        stop=b
        step=1
    if b<a:
        start=b
        stop=a
        step=1
for i in range(start,stop,step):
    print(i,end=' ')
print()



#ha az egyik negativ, a masik pozitiv, akkor a negativ+1-tol megyunk a pozitiv fele, step: +1
a=5
b=-1

if ((a<0 and b>=0) or (a>=0 and b<0)):
    if a<0:
        start=a
        stop=b
        step=1
    else:
        start=b
        stop=a
        step=1

print('---')
for i in range(start+1,stop,step):
    print(i)

#ha mindketto pozitiv, a kisebbik pozitivtol megyunk a nagyobbikhoz, step: +1
a=5
b=2
if ((a<0 and b>=0) or (a>=0 and b<0)):
    if a<0:
        start=a
        stop=b
        step=1
    else:
        start=b
        stop=a
        step=1

print('---')
for i in range(start+1,stop,step):
    print(i)