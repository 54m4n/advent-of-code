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
    

print(abs(coords[0])+abs(coords[1]))

# [4,0], [4,-4], [5,-4], [5,-7]

def coorddiff(a,b,c,d):
    print(a,b,c,d)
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
        print(j,end=' ')
    return diff, start, stop, step


print(coorddiff(4,-4,4,-1))

""" 
for i in range(0,len(allcoords),2):
    try:
        x1=allcoords[i][0]
        y1=allcoords[i][1]
        x2=allcoords[i+1][0]
        y2=allcoords[i+1][1]
        print(coorddiff(x1,y1,x2,y2))
    except:
        pass """